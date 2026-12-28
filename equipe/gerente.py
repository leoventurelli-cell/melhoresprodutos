"""Gerente: todo dia conta o que cada um fez; toda segunda resume a semana. O aviso do GitHub chega por e-mail."""
import datetime as dt
import json
import os
import sys
from pathlib import Path

import requests

from comum import SITE, chamar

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


from votacao import saiu_no_dia  # noqa: E402

BRT = dt.timezone(dt.timedelta(hours=-3))
RAIZ = Path(__file__).resolve().parent.parent


def ler(caminho, padrao):
    try:
        return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def trabalhos_de_hoje(s, hoje):
    """O que rodou hoje no GitHub: {nome do trabalho: [resultado, ...]}"""
    feitos = {}
    for fluxo in ("equipe.yml", "nexvendas.yml"):
        r = s.get(f"https://api.github.com/repos/{REPO}/actions/workflows/{fluxo}/runs", params={"per_page": 30}, timeout=30)
        r.raise_for_status()
        for run in r.json()["workflow_runs"]:
            if dt.datetime.fromisoformat(run["created_at"].replace("Z", "+00:00")).astimezone(BRT).date() != hoje:
                continue
            for j in s.get(run["jobs_url"], timeout=30).json().get("jobs", []):
                if j["status"] == "completed" and j["conclusion"] != "skipped":
                    feitos.setdefault(j["name"], []).append(j["conclusion"] == "success")
    return feitos


def diario(feitos, ofertas, c, hoje, votou=None):
    h, br = str(hoje), f"{hoje:%d/%m}"
    n = c.get(h, {})
    posts = [o for o in ofertas if dt.datetime.fromtimestamp(o.get("t", 0) / 1000, BRT).date() == hoje]
    videos = [v for v in ler("shorts/achados.json", []) if str(v.get("data", "")).startswith(h)]
    estado = ler("equipe/estado.json", {})
    novos = [k for k, v in estado.items() if v.get("criada") == h]
    precos = [k for k, v in estado.items() if v.get("atualizada") == h and v.get("criada") != h]
    falha = lambda nome: " ⚠️ Houve falha em pelo menos uma tentativa." if not all(feitos.get(nome, [True])) else ""
    linhas = [
        ("Tico, vendedor do Telegram", f"Postou {len(posts)} oferta(s) no canal." if posts else "⚠️ Não postou nenhuma oferta hoje."),
        ("Bia, votações", {True: "Fez a votação do dia no canal.", False: "⚠️ Não fez votação neste dia.", None: "Não consegui conferir a votação no canal."}[votou] + falha("votacao")),
        ("Duda, vídeos", (f"Publicou {len(videos)} vídeo(s) no YouTube e no Telegram: " + "; ".join(f"[{v['titulo']}]({v['url']})" for v in videos) + "." if videos else "⚠️ Não publicou vídeo hoje.") + falha("short")),
        ("Vítor, guias", ((f"Criou o guia: " + ", ".join(f"[{k.replace('-', ' ')}]({SITE}/guia/{k}.html)" for k in novos) + ". ") if novos else "Não criou guia novo hoje. ") + f"Conferiu os preços de {len(precos)} guia(s) antigo(s)." + falha("vitrinista")),
        ("Rita, buscadores", "Avisou os buscadores sobre as páginas do dia." if any(feitos.get("vitrinista", [])) else "Não houve página para avisar."),
        ("Gabi, gerente", "Fez este relatório."),
    ]
    tab = "\n".join(f"| {q} | {t.strip()} |" for q, t in linhas)
    num = "\n".join(f"| {t} | {n.get(k, 0)} |" for k, t in NOMES)
    return (f"@{DONO}, aqui é a Gabi, sua gerente robô. Este é o dia {br}.\n\n| Quem | O que fez hoje |\n|---|---|\n{tab}\n\n"
            f"| Movimento de hoje | Total |\n|---|---|\n{num}\n\nVendas e comissões aparecem só nos painéis da Shopee e da Kiwify.")


def abrir_aviso(s, inicio, titulo, corpo):
    """Fecha o aviso anterior do mesmo tipo e abre o novo; o GitHub manda por e-mail."""
    base = f"https://api.github.com/repos/{REPO}/issues"
    antigos = s.get(base, params={"creator": "github-actions[bot]", "state": "open"}, timeout=30)
    antigos.raise_for_status()
    for i in antigos.json():
        if i["title"].startswith(inicio):
            s.patch(f"{base}/{i['number']}", json={"state": "closed"}, timeout=30)
    r = s.post(base, json={"title": titulo, "body": corpo, "assignees": [DONO]}, timeout=30)
    r.raise_for_status()
    print("Aviso criado:", r.json()["html_url"])


def main():
    d = chamar(numeros="1")
    if "contadores" not in d:
        raise SystemExit("Nao consegui ler os numeros.")
    hoje = dt.datetime.now(BRT).date()
    s = requests.Session()
    s.headers.update({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"})
    if "diario" in sys.argv:
        # o GitHub as vezes atrasa: de madrugada ou de manha, o relatorio e do dia anterior
        if dt.datetime.now(BRT).hour < 12:
            hoje -= dt.timedelta(days=1)
        corpo = diario(trabalhos_de_hoje(s, hoje), chamar().get("ofertas", []), d["contadores"], hoje, saiu_no_dia(hoje))
        abrir_aviso(s, "Relatório do dia", f"Relatório do dia {hoje:%d/%m}", corpo)
    else:
        abrir_aviso(s, "Resumo da semana", f"Resumo da semana até {hoje:%d/%m}", relatorio(d["contadores"], hoje))


if __name__ == "__main__":
    main()
