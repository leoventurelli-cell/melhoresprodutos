"""Vendedor do Telegram: uma votacao por dia no canal Ofertas Incriveis, com 3 produtos reais."""
import datetime as dt
import os
import re
import sys
from pathlib import Path

import requests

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


BRT = dt.timezone(dt.timedelta(hours=-3))


def saiu_no_dia(dia):
    """Olha o proprio canal: True se a Bia postou naquele dia, False se nao, None se nao der para saber."""
    try:
        r = requests.get(f"https://t.me/s/{DESTINO.lstrip('@')}", timeout=30)
        r.raise_for_status()
    except requests.RequestException:
        return None
    dias = []
    for b in r.text.split("tgme_widget_message_wrap")[1:]:
        quando = re.search(r'<time[^>]*datetime="([^"]+)"', b)
        if not quando:
            continue
        dias.append(dt.datetime.fromisoformat(quando.group(1)).astimezone(BRT).date())
        if "a Bia, o rob" in b and dias[-1] == dia:
            return True
    # so da para dizer "nao" se a pagina mostra o canal desde antes daquele dia terminar
    return False if dias and min(dias) <= dia else None


def ja_saiu_hoje():
    """Se a Bia ja postou hoje, os horarios reserva nao repetem."""
    saiu = saiu_no_dia(dt.datetime.now(BRT).date())
    if saiu is None:
        raise SystemExit("Nao consegui conferir o canal; nada foi enviado para nao repetir.")
    return saiu


def main():
    if "--teste" not in sys.argv:
        if not 12 <= dt.datetime.now(BRT).hour < 23:
            return print("Fora do horario de votacao.")
        if ja_saiu_hoje():
            return print("A votacao de hoje ja saiu.")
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
