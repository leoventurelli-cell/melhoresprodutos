"""Pinterest: transforma guias e e-books em imagens verticais e monta o feed.xml, que o Pinterest le sozinho."""
import datetime as dt
import io
import json
import re
from email.utils import format_datetime
from html import escape as e, unescape
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

from comum import SITE

RAIZ = Path(__file__).resolve().parent.parent
PINOS, FONTE = RAIZ / "pinos", str(Path(__file__).with_name("ArchivoBlack-Regular.ttf"))
L, A = 1000, 1500
SUN, INK, HOT = (255, 210, 63), (29, 18, 16), (217, 58, 13)
LIVROS = [  # arquivo da pagina, capa, chamada, descricao, data
    ("dieta.html", "dieta.png", "Chega de dieta maluca", "Chega de dieta maluca: 30 dias para comer melhor e se mexer mais",
     "E-book em PDF com hábitos simples, treino em casa e plano de 30 dias. Conteúdo educativo, sem promessa de perda de peso.", "2026-12-27"),
    ("robo.html", "robo.png", "Seu robô passa no teste?", "Robô de trading: como testar antes de arriscar seu dinheiro",
     "E-book em PDF que ensina a testar um robô de trading no MetaTrader 5, em conta demo. Conteúdo educativo, sem promessa de lucro.", "2026-12-26"),
]


def texto(d, xy, frase, tam, largura, cor, max_linhas=4):
    """Escreve quebrando linhas e diminui a letra ate caber. Devolve o y final."""
    while True:
        f, linhas, atual = ImageFont.truetype(FONTE, tam), [], ""
        for p in frase.replace("R$ ", "R$\u00a0").split(" "):
            t = f"{atual} {p}".strip()
            if d.textlength(t, font=f) <= largura:
                atual = t
            else:
                linhas.append(atual)
                atual = p
        linhas.append(atual)
        if (len(linhas) <= max_linhas and all(d.textlength(x, font=f) <= largura for x in linhas)) or tam <= 34:
            break
        tam -= 4
    x, y = xy
    for ln in linhas:
        d.text((x, y), ln, font=f, fill=cor)
        y += int(tam * 1.12)
    return y


def base(chamada, rodape):
    im = Image.new("RGB", (L, A), SUN)
    d = ImageDraw.Draw(im)
    fim = texto(d, (60, 60), chamada, 92, L - 120, INK)
    d.rectangle((0, A - 130, L, A), fill=INK)
    texto(d, (60, A - 92), rodape, 40, L - 120, (255, 255, 255), 1)
    return im, d, fim


def pino_guia(slug, html):
    titulo = unescape(re.search(r"<h1>(.*?)</h1>", html).group(1))
    fotos = []
    for u in re.findall(r'<img src="(https://cf\.shopee\.com\.br/file/[\w.-]+)"', html)[:6]:
        try:
            r = requests.get(u, timeout=30)
            r.raise_for_status()
            fotos.append(Image.open(io.BytesIO(r.content)).convert("RGB"))
        except (requests.RequestException, OSError):
            continue
        if len(fotos) == 4:
            break
    if len(fotos) < 2:
        return None
    im, d, y = base(titulo.split(":")[0], "Veja nota, vendas e preço no site")
    y0, n = max(y + 40, 380), 4 if len(fotos) == 4 else 2
    lado = min(430, (A - 130 - 40 - y0 - 20) // 2)
    x0 = (L - 2 * lado - 20) // 2
    for k, f in enumerate(fotos[:n]):
        m = min(f.size)
        f = f.crop(((f.width - m) // 2, (f.height - m) // 2, (f.width + m) // 2, (f.height + m) // 2)).resize((lado, lado), Image.LANCZOS)
        im.paste(f, (x0 + (k % 2) * (lado + 20), y0 + (k // 2) * (lado + 20)))
    im.save(PINOS / f"{slug}.jpg", quality=86)
    return titulo


def pino_livro(nome, capa, chamada):
    im, d, y = base(chamada, "E-book em PDF")
    c = Image.open(RAIZ / capa).convert("RGB")
    h = A - 130 - 60 - (y + 40)
    w = h * c.width // c.height
    x = (L - w) // 2
    d.rectangle((x + 18, y + 58, x + w + 18, y + 58 + h), fill=(190, 150, 30))
    im.paste(c.resize((w, h), Image.LANCZOS), (x, y + 40))
    im.save(PINOS / f"{nome}.jpg", quality=88)


def main():
    PINOS.mkdir(exist_ok=True)
    itens = []
    for arq, capa, chamada, titulo, desc, data in LIVROS:
        nome = arq.removesuffix(".html")
        if not (PINOS / f"{nome}.jpg").exists():
            pino_livro(nome, capa, chamada)
        itens.append((data, titulo, f"{SITE}/{arq}", desc, nome))
    estado = json.loads(Path(__file__).with_name("estado.json").read_text())
    for slug, d in estado.items():
        arq = RAIZ / "guia" / f"{slug}.html"
        if not arq.exists():
            continue
        html = arq.read_text(encoding="utf-8")
        titulo = unescape(re.search(r"<h1>(.*?)</h1>", html).group(1))
        if not (PINOS / f"{slug}.jpg").exists() and not pino_guia(slug, html):
            print("Sem fotos suficientes:", slug)
            continue
        itens.append((d["criada"], titulo, f"{SITE}/guia/{slug}.html", "Produtos bem avaliados, com nota, vendas e preço. Os links do site são de afiliado.", slug))
    itens.sort(key=lambda i: i[0], reverse=True)
    livros = [i for i in itens if "/guia/" not in i[2]]
    guias = [i for i in itens if "/guia/" in i[2]]
    for arq, nome, lista in (("feed.xml", "Ofertas Incríveis: guias de compra", guias), ("feed-ebooks.xml", "Ofertas Incríveis: e-books", livros)):
        x = "".join(f"""<item><title>{e(t)}</title><link>{u}</link><guid isPermaLink="true">{u}</guid><description>{e(ds)}</description><pubDate>{format_datetime(dt.datetime.fromisoformat(dia + 'T12:00:00+00:00'))}</pubDate><enclosure url="{SITE}/pinos/{n}.jpg" type="image/jpeg" length="{(PINOS / (n + '.jpg')).stat().st_size}"/></item>\n""" for dia, t, u, ds, n in lista[:60])
        (RAIZ / arq).write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{nome}</title><link>{SITE}/</link><description>{nome}</description><language>pt-br</language>\n{x}</channel></rss>\n', encoding="utf-8")
    print(len(itens), "itens no feed")


if __name__ == "__main__":
    main()
