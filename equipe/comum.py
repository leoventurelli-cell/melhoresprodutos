import base64
import json
import re
import time
import unicodedata

import requests

SITE = "https://thebestprodutos10.com.br"
API = "https://script.google.com/macros/s/AKfycbwTTnXCRu8VaoSuJxq6G-Ifa3bgDXGcH6FZKzJbVlKfN_vyoXl6cxQwI0p6nPKIMD_KjQ/exec"


def norm(t):
    return unicodedata.normalize("NFD", str(t)).encode("ascii", "ignore").decode().lower()


def chamar(**parametros):
    erro = None
    for t in range(4):
        try:
            r = requests.get(API, params=parametros, timeout=60)
            r.raise_for_status()
            d = r.json()
            if not d.get("erro"):
                return d
            erro = d["erro"]
        except (requests.RequestException, ValueError) as e:
            erro = type(e).__name__
        time.sleep(4 * (t + 1))
    print(f"API sem resposta util: {erro}")
    return {}


def produtos(tema):
    """Busca na Shopee e fica só com o que é mesmo do assunto."""
    bons, nomes = [], set()
    for o in chamar(q=tema["busca"], max=tema["max"]).get("ofertas", []):
        n = norm(o.get("nome"))
        if not re.fullmatch(r"https://s\.shopee\.com\.br/[\w-]+", o.get("link") or ""):
            continue
        if not re.fullmatch(r"https://cf\.shopee\.com\.br/file/[\w.-]+", o.get("img") or ""):
            continue
        # o assunto precisa estar no comeco do nome: "Canudo para garrafa" nao e garrafa
        if not any(norm(x) in n[:38] for x in tema["exige"]) or "nao inclu" in n or any(norm(x) in n for x in tema["tira"] if x):
            continue
        # pacote de miudezas ("1000 pecas bolsa elastico") nao e o produto procurado
        if re.match(r"\W*\d{2,}(\s*[/a-]\s*\d+)?\s*(pecas|pcs|pc|unidades|un)\b", n) or "scrunch" in n or "elastico de cabelo" in n:
            continue
        if n[:28] in nomes:
            continue
        nomes.add(n[:28])
        bons.append(o)
    # preco muito abaixo dos outros costuma ser acessorio, e nao o produto
    if len(bons) >= 5:
        meio = sorted(float(o["preco"]) for o in bons)[len(bons) // 2]
        bons = [o for o in bons if float(o["preco"]) >= meio * 0.25]
    return sorted(bons, key=lambda o: -float(o.get("vendas") or 0))


def brl(v):
    return "R$ " + f"{float(v):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def curto(nome, n=60):
    nome = " ".join(str(nome).split())
    return nome if len(nome) <= n else nome[:n - 1].rsplit(" ", 1)[0] + "…"


def link_votacao(pergunta, itens, modo="m"):
    """modo m = abre pronta para editar e mandar; modo v = abre direto para votar."""
    d = [pergunta[:70], [[curto(o["nome"]), o["preco"], o["nota"], o["link"].split("/")[-1], o["img"].split("/")[-1]] for o in itens[:3]]]
    b = base64.urlsafe_b64encode(json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()).decode().rstrip("=")
    return f"{SITE}/ajuda.html?{modo}={b}"
