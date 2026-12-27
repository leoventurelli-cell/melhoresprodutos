"""Vitrinista + Mensageiro: cria 1 guia novo por dia, atualiza preços dos antigos e avisa os buscadores."""
import datetime as dt
import json
from html import escape as e
from pathlib import Path

import requests

from comum import SITE, API, brl, link_votacao, produtos
from temas import temas

RAIZ = Path(__file__).resolve().parent.parent
GUIA, ESTADO = RAIZ / "guia", Path(__file__).with_name("estado.json")
CHAVE = "b7e2f4a96c1d4d0f8a35c9e07d6b1f42"  # chave publica do IndexNow (nao e senha)
HOJE = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date()
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff7f2,#1a0d08);--ink:light-dark(#1d1210,#fff1ea);--card:light-dark(#fff,#2a1811);--soft:light-dark(#ffe0d2,#43261b);--mut:light-dark(#6b4a40,#d9b8aa);--hot:#d93a0d;--sun:#ffd23f}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 Archivo,system-ui,sans-serif}
h1,h2,b.p{font-family:"Archivo Black",Archivo,sans-serif;font-weight:400;line-height:1.08}h1{font-size:clamp(32px,5vw,50px);margin:0;max-width:18em}h2{font-size:clamp(25px,3.4vw,34px);margin:44px 0 14px}
.w{max-width:1100px;margin:0 auto;padding:0 20px}header{background:var(--hot);color:#fff;padding:22px 0 34px}header a{color:#fff}header p{max-width:40em;margin:14px 0 0;font-size:18px}
nav{display:flex;justify-content:space-between;gap:12px;font-weight:700;margin-bottom:26px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin-top:30px}
.c{background:var(--card);border:2px solid var(--soft);border-radius:18px;overflow:hidden;color:inherit;text-decoration:none;display:flex;flex-direction:column}.c img{width:100%;aspect-ratio:1;object-fit:cover;background:#fff;display:block}
.c div{padding:12px 14px 16px;display:flex;flex-direction:column;gap:6px;flex:1}.c b.p{font-size:22px}.c small{color:var(--mut);font-size:14px}.c u{margin-top:auto;text-decoration:none;background:var(--hot);color:#fff;border-radius:12px;text-align:center;padding:11px;font-weight:700}
.v{background:var(--sun);color:#1d1210;border-radius:22px;padding:26px;margin:44px 0 0}.v h2{margin:0 0 8px}.v p{margin:0 0 16px}.v a,.b{display:inline-block;background:#1d1210;color:#fff;border-radius:999px;padding:14px 26px;font-weight:700;text-decoration:none}
li{margin:8px 0;max-width:62ch}ul.l{columns:2 300px;padding-left:20px}footer{background:#1d1210;color:#fff;padding:26px 0;margin-top:52px;font-size:14px}footer p{max-width:75ch;margin:0}a{color:inherit}:focus-visible{outline:3px solid var(--sun);outline-offset:3px}"""
FONTE = '<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700&display=swap" rel="stylesheet">'
AVISO = ("Os links são de afiliado: comprando por eles, o site pode receber uma comissão da loja, sem custo extra para você. "
         "Preços, fretes e estoque mudam a qualquer momento: vale o que estiver na loja. Não testamos os produtos; a seleção usa a nota e as vendas informadas pela Shopee.")


def data_br(d):
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def pagina(titulo, desc, url, corpo, ld=None, imagem=f"{SITE}/ajuda.png"):
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script>' if ld else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{e(imagem)}">
{FONTE}<style>{CSS}</style>{extra}</head><body>
{corpo}
<footer><div class="w"><p>{AVISO}</p></div></footer>
<script>{{const ev=n=>{{try{{if(!sessionStorage['ev_'+n]){{sessionStorage['ev_'+n]=1;fetch('{API}?ev='+n,{{mode:'no-cors',keepalive:true}}).catch(()=>{{}})}}}}catch(e){{}}}};ev('guia');document.addEventListener('click',x=>{{if(x.target.closest('a.c[rel]'))ev('comprou')}})}}</script>
</body></html>
"""


def guia(tema, itens, outros):
    itens = itens[:8]
    barato, vendido = min(itens, key=lambda o: o["preco"]), itens[0]
    nota = lambda o: f"{float(o['nota']):.1f}".replace(".", ",")
    mil = lambda v: (f"{v / 1000:.1f}".replace(".", ",").replace(",0", "") + " mil") if v >= 1000 else str(int(v))
    url = f"{SITE}/guia/{tema['slug']}.html"
    nome = tema["titulo"]
    titulo = f"{nome} até R$ {tema['max']}: {len(itens)} opções bem avaliadas"
    desc = f"{len(itens)} opções de {nome.lower()} de {brl(barato['preco'])} a {brl(max(o['preco'] for o in itens))}, com nota e vendas. Preços vistos em {data_br(HOJE)}."
    cards = "".join(f"""<a class="c" href="{e(o['link'])}" target="_blank" rel="sponsored nofollow noopener"><img src="{e(o['img'])}" alt="{e(o['nome'])}" loading="lazy" width="300" height="300"><div><b class="p">{brl(o['preco'])}</b><span>{e(' '.join(o['nome'].split()))}</span><small>Nota {nota(o)}, {mil(o['vendas'])} vendidos</small><u>Ver na Shopee</u></div></a>""" for o in itens)
    corpo = f"""<header><div class="w"><nav><a href="/">Ofertas Incríveis</a><a href="/guia/">Todos os guias</a></nav>
<h1>{e(titulo)}</h1><p>A mais barata sai por {brl(barato['preco'])}. A mais vendida custa {brl(vendido['preco'])}, tem nota {nota(vendido)} e {mil(vendido['vendas'])} vendas. Preços vistos em {data_br(HOJE)}.</p></div></header>
<main class="w"><div class="g">{cards}</div>
<section class="v"><h2>Em dúvida entre duas?</h2><p>Mande as três primeiras no WhatsApp e deixe a família votar.</p><a href="{e(link_votacao('Qual vale mais a pena?', itens))}">Pedir opinião agora</a></section>
<h2>O que olhar antes de comprar</h2><ul>{''.join(f'<li>{e(d)}</li>' for d in tema['dicas'])}</ul>
{'<h2>Outros guias</h2><ul class="l">' + ''.join(f'<li><a href="/guia/{o["slug"]}.html">{e(o["titulo"])} até R$ {o["max"]}</a></li>' for o in outros[:8]) + '</ul>' if outros else ''}</main>"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": titulo, "url": url, "numberOfItems": len(itens),
          "itemListElement": [{"@type": "ListItem", "position": i, "name": o["nome"]} for i, o in enumerate(itens, 1)]}
    (GUIA / f"{tema['slug']}.html").write_text(pagina(titulo, desc, url, corpo, ld, itens[0]["img"]), encoding="utf-8")
    return url


def indice(feitos):
    itens = "".join(f'<li><a href="/guia/{t["slug"]}.html">{e(t["titulo"])} até R$ {t["max"]}</a></li>' for t in sorted(feitos, key=lambda t: t["titulo"]))
    corpo = f"""<header><div class="w"><nav><a href="/">Ofertas Incríveis</a><a href="/ajuda.html">Me ajuda a escolher</a></nav><h1>Guias de compra por preço</h1><p>Produtos com boa nota e muitas vendas, separados por assunto e por quanto você quer gastar.</p></div></header><main class="w"><ul class="l" style="margin-top:34px">{itens}</ul></main>"""
    (GUIA / "index.html").write_text(pagina("Guias de compra por preço", "Guias de produtos bem avaliados, separados por assunto e faixa de preço.", f"{SITE}/guia/", corpo), encoding="utf-8")


def sitemap(estado, por_slug):
    urls = [(f"{SITE}/", None), (f"{SITE}/ajuda.html", None), (f"{SITE}/robo.html", None), (f"{SITE}/dieta.html", None), (f"{SITE}/guia/", str(HOJE))] + \
           [(f"{SITE}/guia/{s}.html", d["atualizada"]) for s, d in estado.items() if s in por_slug]
    (RAIZ / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{u}</loc>{f'<lastmod>{d}</lastmod>' if d else ''}</url>\n" for u, d in urls) + "</urlset>\n", encoding="utf-8")


def main():
    GUIA.mkdir(exist_ok=True)
    (RAIZ / f"{CHAVE}.txt").write_text(CHAVE)
    todos = temas()
    por_slug = {t["slug"]: t for t in todos}
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {}
    feitos = lambda menos=None: [por_slug[s] for s in reversed(list(estado)) if s in por_slug and s != menos]
    mudou = []
    if not any(d["criada"] == str(HOJE) for d in estado.values()):
        for t in [t for t in todos if t["slug"] not in estado][:5]:
            itens = produtos(t)
            print(f"{t['titulo']}: {len(itens)} produtos")
            if len(itens) >= 5:
                mudou.append(guia(t, itens, feitos()))
                estado[t["slug"]] = {"criada": str(HOJE), "atualizada": str(HOJE)}
                print(f"Guia novo: {mudou[-1]}")
                break
    velhos = sorted((s for s, d in estado.items() if s in por_slug and d["atualizada"] < str(HOJE)), key=lambda s: estado[s]["atualizada"])[:10]
    for s in velhos:
        itens = produtos(por_slug[s])
        if len(itens) >= 5:
            mudou.append(guia(por_slug[s], itens, feitos(s)))
            estado[s]["atualizada"] = str(HOJE)
    if not mudou:
        print("::warning::Nenhum guia criado ou atualizado hoje.")
        return
    indice(feitos())
    sitemap(estado, por_slug)
    ESTADO.write_text(json.dumps(estado, indent=1))
    Path("/tmp/avisar.json").write_text(json.dumps(mudou + [f"{SITE}/guia/"]))


def avisar():
    """Mensageiro: conta ao Bing e outros buscadores do IndexNow quais paginas mudaram."""
    arq = Path("/tmp/avisar.json")
    if not arq.exists():
        return print("Nada para avisar.")
    r = requests.post("https://api.indexnow.org/indexnow", timeout=30, json={"host": SITE.split("//")[1], "key": CHAVE,
                      "keyLocation": f"{SITE}/{CHAVE}.txt", "urlList": json.loads(arq.read_text())})
    print("IndexNow respondeu", r.status_code)


if __name__ == "__main__":
    import sys
    avisar() if "avisar" in sys.argv else main()
