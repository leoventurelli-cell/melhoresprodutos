"""Vendedor do Telegram: uma votacao por dia no canal Ofertas Incriveis, com 3 produtos reais."""
import datetime as dt
import os
import sys
from pathlib import Path

from comum import brl, curto, link_votacao, produtos
from temas import temas

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shorts"))
from enviar_telegram import DESTINO, api  # noqa: E402


def montar(tema, itens):
    pergunta = f"{tema['titulo']} até R$ {tema['max']}: qual vale mais a pena?"
    opcoes = [f"{i}. {curto(o['nome'], 70)}: {brl(o['preco'])}" for i, o in enumerate(itens, 1)]
    legenda = "🗳️ Oi, aqui é a Bia, o robô das votações!\n\n" + pergunta + "\n\n" + "\n".join(opcoes) + "\n\nVote na enquete logo abaixo 👇\nLinks de afiliado: podemos receber comissão, sem custo extra para você. Preços podem mudar."
    teclado = {"inline_keyboard": [[{"text": f"🛒 {i}", "url": o["link"]} for i, o in enumerate(itens, 1)],
                                   [{"text": "💬 Pedir opinião da família", "url": link_votacao("Qual vale mais a pena?", itens)}]]}
    return pergunta, opcoes, legenda, teclado


def main():
    lista = temas()
    dia = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date().toordinal()
    for k in range(4):
        tema = lista[(dia * 7 + k) % len(lista)]
        itens = produtos(tema)[:3]
        if len(itens) == 3:
            break
    else:
        raise SystemExit("Sem 3 produtos bons hoje; nada foi enviado.")
    pergunta, opcoes, legenda, teclado = montar(tema, itens)
    if "--teste" in sys.argv:
        return print(legenda, teclado, sep="\n")
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("Falta o segredo do robo do Telegram.")
    api(token, "sendMediaGroup", {"chat_id": DESTINO, "media": [dict({"type": "photo", "media": o["img"]}, **({"caption": legenda} if i == 0 else {})) for i, o in enumerate(itens)]})
    r = api(token, "sendPoll", {"chat_id": DESTINO, "question": pergunta[:300], "options": [{"text": t[:100]} for t in opcoes],
                                "is_anonymous": True, "disable_notification": True, "reply_markup": teclado})
    print(f"Votacao enviada: {tema['titulo']}, mensagem {r['message_id']}.")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as erro:
        raise SystemExit(str(erro)) from None
