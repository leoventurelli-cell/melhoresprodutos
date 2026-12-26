"""Gerente: toda segunda resume os numeros da semana num aviso do GitHub, que chega por e-mail."""
import datetime as dt
import os

import requests

from comum import chamar

REPO, DONO = "leoventurelli-cell/melhoresprodutos", "leoventurelli-cell"
NOMES = [("guia", "Abriram um guia de compra"), ("abriu", "Abriram o Me ajuda a escolher"), ("buscas", "Buscas feitas na Shopee (inclui os robôs)"),
         ("criou", "Criaram uma votação"), ("votou", "Votaram"), ("comprou", "Clicaram para comprar")]


def relatorio(c, hoje):
    soma = lambda ini, fim: {k: sum(c.get(str(hoje - dt.timedelta(days=d)), {}).get(k, 0) for d in range(ini, fim)) for k, _ in NOMES}
    a, b = soma(1, 8), soma(8, 15)
    if a["comprou"] == 0 and a["abriu"] + a["guia"] < 30:
        dica = "Ainda falta gente. O que mais ajuda agora é você mandar uma votação de verdade para os seus grupos."
    elif a["votou"] >= 10 and a["criou"] * 10 < a["votou"]:
        dica = "As pessoas votam, mas quase ninguém cria a própria votação. Vale mudar o convite que aparece depois do voto."
    elif a["comprou"] * 50 < a["abriu"] + a["guia"]:
        dica = "Tem visita, mas pouco clique para comprar. Vale rever os produtos e os preços."
    else:
        dica = "Os números estão andando. Compare os cliques com as vendas no painel de afiliado da Shopee."
    tab = "\n".join(f"| {n} | {a[k]} | {b[k]} |" for k, n in NOMES)
    return (f"@{DONO}, aqui é a Gabi, sua gerente robô. Este é o resumo dos últimos 7 dias.\n\n| O que aconteceu | Esta semana | Semana anterior |\n|---|---|---|\n{tab}\n\n"
            f"**O que eu faria:** {dica}\n\nCada pessoa conta uma vez por visita. As vendas e a comissão aparecem só no painel da Shopee.")


def main():
    d = chamar(numeros="1")
    if "contadores" not in d:
        raise SystemExit("Nao consegui ler os numeros.")
    hoje = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date()
    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"})
    base = f"https://api.github.com/repos/{REPO}/issues"
    for i in s.get(base, params={"creator": "github-actions[bot]", "state": "open"}, timeout=30).json():
        if i["title"].startswith("Resumo da semana"):
            s.patch(f"{base}/{i['number']}", json={"state": "closed"}, timeout=30)
    r = s.post(base, json={"title": f"Resumo da semana até {hoje:%d/%m}", "body": relatorio(d["contadores"], hoje), "assignees": [DONO]}, timeout=30)
    r.raise_for_status()
    print("Resumo criado:", r.json()["html_url"])


if __name__ == "__main__":
    main()
