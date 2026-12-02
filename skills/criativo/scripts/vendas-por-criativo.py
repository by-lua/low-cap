#!/usr/bin/env python3
"""Vendas por CRIATIVO direto do Trackeador (somente leitura), com ou sem anúncio ativo.

Uso:
  python3 -I vendas-por-criativo.py --org <alias> --dashboard <nome|id> [--filtro <trecho do nome da campanha>]
                                     [--period last_30_days] [--json]

Para a skill `criativo`: lição de casa antes de qualquer leva de vencedores (formato que vende, estilo, lacunas).
Os valores de org/dashboard/filtro moram no arquivo da oferta (`OFERTAS/<slug>/criativos-validados.md`), nunca aqui.

Cuidados que o script já trata:
- período: use `last_30_days` (ou today/yesterday/last_7_days/this-month/last-month). `30d`, `90d` e `max` NÃO são
  reconhecidos pelo comando e caem em silêncio nos últimos 7 dias; o script recusa esses valores.
- o mesmo criativo roda em vários anúncios/campanhas (cópias, escala, remarketing): soma por nome normalizado;
  remarketing (campanha com RMK) fica separado; «— Cópia» é o mesmo criativo.
- anúncio removido do Meta que ainda tem venda aparece só com o ID: sai numa lista à parte.
- o dashboard pode misturar ofertas: `--filtro` mantém só as campanhas da oferta.
"""
import argparse
import collections
import json
import re
import subprocess
import sys

BAD_PERIODS = {"30d", "90d", "max", "7d", "14d"}


def formato(nome: str) -> str:
    n = nome.upper()
    if "ANIMD" in n or "ANIM" in n.split():
        return "animada"
    if "IMG" in n or "ESTAT" in n:
        return "estatica"
    return "video"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--org", required=True)
    ap.add_argument("--dashboard", required=True)
    ap.add_argument("--filtro", default="", help="trecho do nome da campanha que pertence à oferta")
    ap.add_argument("--period", default="last_30_days")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.period in BAD_PERIODS:
        print(f"período '{a.period}' cai em silêncio nos últimos 7 dias; use last_30_days", file=sys.stderr)
        return 2
    cmd = ["trackeador", "--org", a.org, "campanhas", "--level", "ad", "--period", a.period,
           "--dashboard", a.dashboard, "--json"]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except Exception as e:  # noqa: BLE001
        print(f"falha ao rodar trackeador: {e}", file=sys.stderr)
        return 1
    try:
        d = json.loads(out.stdout)
    except Exception:  # noqa: BLE001
        print("resposta sem JSON do trackeador:\n" + (out.stdout or out.stderr)[:500], file=sys.stderr)
        return 1

    agg = collections.OrderedDict()
    sem_nome = []
    for r in d.get("rows", []):
        camp = r.get("parent_campaign_name") or ""
        nome = r.get("name") or ""
        vendas = int(float(r.get("sales_count") or 0))
        gasto = float(r.get("spend_converted") or 0)
        lucro = float(r.get("profit") or 0)
        if re.fullmatch(r"\d{10,}", nome):
            if vendas:
                sem_nome.append({"id": nome, "vendas": vendas, "lucro": round(lucro, 2), "status": r.get("status")})
            continue
        if a.filtro and a.filtro.lower() not in camp.lower():
            continue
        base = re.sub(r"\s+", " ", nome.replace("— Cópia", "").strip())
        chave = base + (" [RMK]" if "RMK" in camp.upper() else "")
        x = agg.setdefault(chave, {"criativo": chave, "formato": formato(base), "vendas": 0, "gasto": 0.0,
                                   "lucro": 0.0, "anuncios": 0})
        x["vendas"] += vendas
        x["gasto"] += gasto
        x["lucro"] += lucro
        x["anuncios"] += 1

    linhas = sorted(agg.values(), key=lambda x: (-x["vendas"], -x["gasto"]))
    for x in linhas:
        x["roi_pct"] = round(x["lucro"] / x["gasto"] * 100) if x["gasto"] else 0
        x["gasto"] = round(x["gasto"], 2)
        x["lucro"] = round(x["lucro"], 2)
    por_formato = collections.Counter()
    for x in linhas:
        if "[RMK]" not in x["criativo"]:
            por_formato[x["formato"]] += x["vendas"]
    resumo = {
        "periodo": d.get("period"), "de": d.get("from"), "ate": d.get("to"), "moeda": d.get("display_currency"),
        "vendas_por_formato": dict(por_formato), "total_vendas": sum(por_formato.values()),
        "criativos": linhas, "sem_nome_com_venda": sem_nome,
    }
    if a.json:
        print(json.dumps(resumo, ensure_ascii=False, indent=2))
        return 0
    print(f"Período {resumo['periodo']} ({resumo['de'][:10]} a {resumo['ate'][:10]}) · moeda {resumo['moeda']}")
    print(f"{'criativo':28} {'formato':9} {'vendas':>6} {'gasto':>8} {'lucro':>8} {'ROI':>6} {'anúncios':>8}")
    for x in linhas:
        if x["vendas"] or x["gasto"] >= 25:
            print(f"{x['criativo'][:28]:28} {x['formato']:9} {x['vendas']:>6} {x['gasto']:>8.0f} {x['lucro']:>8.0f} "
                  f"{x['roi_pct']:>5}% {x['anuncios']:>8}")
    print("Vendas por formato (sem remarketing):", dict(por_formato), "· total", resumo["total_vendas"])
    if sem_nome:
        print("Anúncios removidos (só ID) com venda:", sem_nome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
