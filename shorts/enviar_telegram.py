"""Divulga o MP4 público do NEXVENDAS no canal Ofertas Incríveis."""
import json
import os
import re
import subprocess
import time
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

import requests

VITRINE = "https://ofertas-incriveis-vitrine.leo-venturelli.chatgpt.site"
SITE = "https://thebestprodutos10.com.br"
DESTINO = "@vendasarima"

class FalhaDeConexao(RuntimeError):
    """A conexão caiu: não dá para saber se a mensagem chegou."""

def api(token, metodo, payload, arquivo=None):
    try:
        endpoint = "https://api.telegram.org/bot" + token + "/" + metodo
        if arquivo:
            with arquivo.open("rb") as f:
                resposta = requests.post(endpoint, data=payload, files={"video": (arquivo.name, f, "video/mp4")}, timeout=(15, 180))
        else:
            resposta = requests.post(endpoint, json=payload, timeout=(15, 30))
        if not resposta.ok:
            raise RuntimeError(f"Telegram recusou {metodo} (HTTP {resposta.status_code}).")
        retorno = resposta.json()
    except (requests.RequestException, ValueError):
        # Nunca imprimir traceback/URL com token. Não repetir um envio incerto.
        raise FalhaDeConexao(f"Falha de comunicação com Telegram em {metodo}.") from None
    if not retorno.get("ok"):
        raise RuntimeError(f"Telegram não confirmou {metodo}.")
    return retorno["result"]

def ja_esta_no_canal(url):
    """Procura o link do Short no canal público. Sem certeza, dá erro (melhor faltar do que repetir)."""
    try:
        pagina = requests.get("https://t.me/s/" + DESTINO.lstrip("@"), timeout=30)
        pagina.raise_for_status()
    except requests.RequestException:
        raise RuntimeError("Não deu para conferir o canal; vídeo não reenviado para não repetir.") from None
    if "tgme_widget_message_wrap" not in pagina.text:
        raise RuntimeError("Não deu para conferir o canal; vídeo não reenviado para não repetir.")
    return url.rsplit("/", 1)[-1] in pagina.text

def enviar_video(token, payload, video, url, tentativas=3, espera=60):
    for n in range(1, tentativas + 1):
        try:
            return api(token, "sendVideo", payload, arquivo=video)["message_id"]
        except FalhaDeConexao:
            print(f"A conexão com o Telegram caiu (tentativa {n} de {tentativas}). Conferindo o canal...")
            time.sleep(espera)
            if ja_esta_no_canal(url):
                return "confirmada no canal"
    raise RuntimeError("O Telegram não recebeu o vídeo depois de várias tentativas.")

def conteudo(dados):
    url = dados["url"]
    if not re.fullmatch(r"https://youtube\.com/shorts/[A-Za-z0-9_-]{11}", url):
        raise RuntimeError("Link de YouTube inválido.")
    linhas = ["🔥 " + str(dados["titulo"])[:100], "", "Confira os produtos do vídeo:"]
    botoes = []
    for i, produto in enumerate(dados["itens"][:3], 1):
        link = str(produto["link"])
        parsed = urlsplit(link)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            continue
        nome = " ".join(str(produto["nome"]).split())[:65]
        linhas.append(f"{i}. {nome} — {str(produto['preco'])[:25]}")
        botoes.append([{"text": f"🛒 Produto {i} — {nome[:32]}", "url": link}])
    linhas += ["", "Preços e estoque podem mudar. Links de afiliado; podemos receber comissão sem custo extra para você."]
    botoes += [[{"text": "🛍️ Vitrine de ofertas", "url": VITRINE}, {"text": "🌐 Site", "url": SITE}],
               [{"text": "💬 Em dúvida? Peça opinião da família", "url": SITE + "/ajuda.html"}],
               [{"text": "▶️ Assistir no YouTube", "url": url}]]
    return "\n".join(linhas), {"inline_keyboard": botoes}

def enviar(pasta, token):
    dado = json.loads((pasta / "telegram.json").read_text(encoding="utf-8"))
    legenda, teclado = conteudo(dado)
    video = pasta / "achados_final.mp4"
    if not video.is_file():
        raise RuntimeError("MP4 do Short não encontrado.")
    chat = api(token, "getChat", {"chat_id": DESTINO})
    titulo = unicodedata.normalize("NFKD", chat.get("title", "")).encode("ascii", "ignore").decode().casefold().strip()
    if chat.get("type") != "channel" or chat.get("username", "").casefold() != "vendasarima" or titulo != "ofertas incriveis":
        raise RuntimeError("Destino não confirmado: nenhuma mensagem enviada.")
    me = api(token, "getMe", {})
    membro = api(token, "getChatMember", {"chat_id": chat["id"], "user_id": me["id"]})
    if membro.get("status") != "creator" and not (membro.get("status") == "administrator" and membro.get("can_post_messages")):
        raise RuntimeError("Bot sem permissão de publicar no canal.")
    if video.stat().st_size > 49_000_000:
        reduzido = pasta / "telegram_video.mp4"
        subprocess.run(["ffmpeg", "-y", "-i", str(video), "-vf", "scale=720:-2",
                        "-c:v", "libx264", "-crf", "28", "-maxrate", "1500k", "-bufsize", "3000k",
                        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(reduzido)],
                       check=True, capture_output=True)
        video = reduzido
    if video.stat().st_size > 49_000_000:
        raise RuntimeError("MP4 acima do limite de envio.")
    mensagem = enviar_video(token, {"chat_id": str(chat["id"]), "caption": legenda, "supports_streaming": "true",
                                    "reply_markup": json.dumps(teclado, ensure_ascii=False)}, video, dado["url"])
    print(f"::notice title=Telegram NEXVENDAS::MP4 enviado a Ofertas Incríveis. Mensagem {mensagem}.")

def main():
    manifests = list((Path(__file__).parent / "saida").glob("achados_*/telegram.json"))
    if not manifests:
        print("Nenhum Short público novo para enviar ao Telegram.")
        return
    if len(manifests) != 1:
        raise RuntimeError("Mais de um Short pendente; envio suspenso para evitar duplicata.")
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Secret do bot NEXVENDAS não configurado.")
    enviar(manifests[0].parent, token)

if __name__ == "__main__":
    try:
        main()
    except RuntimeError as erro:
        raise SystemExit(str(erro)) from None
