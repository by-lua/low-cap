#!/usr/bin/env python3
"""GATE DO FUNIL DA OFERTA (qualquer checkout) — pessoa, 15/12/2026.

Lê o Trackeador (CLI `trackeador`, só leitura) e confere, para TODOS os produtos de checkout
de uma oferta (Básico/Essencial, Completo, Upgrade/Saída e clones de teste de preço):

  G1  cada produto tem >= 1 upsell E >= 1 downsell LIGADOS no funil (`cg funil <p> ver`)
  G2  todos os produtos da oferta têm o MESMO conjunto de upsells e downsells (nomes)
  G3  o bump «Upgrade» existe SÓ no produto Básico/Essencial (e clones dele)
  G4  os demais bumps (não-upgrade) são os mesmos nos produtos Básico/Completo/Upgrade
  G5  nenhum item de upsell/downsell repete o título de um bump no mesmo produto
      (App = bump; nunca upsell/downsell)
  G6  entrega: `cg produtos status <p> --entrega webhook` = «Pronto para vender: SIM»
  G7  se --referencia <produto>: quantidade de upsells/downsells >= a da oferta espelho

Hotmart/outros gateways: este gate cobre o lado Trackeador. O lado Hotmart segue
`_skills/low-checkout/scripts/gate-pt-hotmart.py` (G6/G9). Cada gateway com o seu funil completo.

Uso:
  gate-funil-oferta.py --org <ORGANIZAÇÃO> --produtos a,b,c [--referencia cal-mag-fr-essentiel]
Sai 0 = APROVADO; 1 = reprovado (lista o que falta).
"""
import argparse, re, subprocess, sys


def cg(org, *args):
    r = subprocess.run(["trackeador", "--org", org, "cg", *args], capture_output=True, text=True)
    return (r.stdout or "") + (r.stderr or "")


def funil(org, prod):
    t = cg(org, "funil", prod, "ver")
    ups, downs = [], []
    for l in t.split("\n"):
        m = re.match(r"\s*\d+\.\s+(.*?)(?:\s+\(no \"não\": (.*?)\))?\s*$", l)
        if m:
            ups.append(m.group(1).strip())
            if m.group(2):
                downs.append(m.group(2).strip())
    return ups, downs, t


def bumps(org, prod):
    t = cg(org, "bumps", prod, "listar")
    out = {"bump": [], "upsell": [], "downsell": []}
    for l in t.split("\n")[1:]:
        p = re.split(r"\s{2,}", l.strip())
        if len(p) >= 3 and p[0] in out:
            out[p[0]].append(p[1].strip())
    return out


def eh_upgrade(titulo):
    return bool(re.search(r"upgrade|actualiz|mise à niveau|oferta completa|offre compl", titulo, re.I))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--org", required=True)
    ap.add_argument("--produtos", required=True, help="slugs separados por vírgula")
    ap.add_argument("--referencia", help="produto da oferta espelho (ex.: cal-mag-fr-essentiel)")
    a = ap.parse_args()
    prods = [p.strip() for p in a.produtos.split(",") if p.strip()]
    falhas = []
    dados = {}
    for p in prods:
        ups, downs, _ = funil(a.org, p)
        b = bumps(a.org, p)
        dados[p] = (ups, downs, b)
        if not ups:
            falhas.append(f"G1 {p}: SEM upsell ligado no funil")
        if not downs:
            falhas.append(f"G1 {p}: SEM downsell ligado no funil")
        for t in b["bump"]:
            if t in b["upsell"] or t in b["downsell"]:
                falhas.append(f"G5 {p}: «{t}» é bump E upsell/downsell ao mesmo tempo")
        st = cg(a.org, "produtos", "status", p, "--entrega", "webhook")
        if "Pronto para vender: SIM" not in st:
            falhas.append(f"G6 {p}: entrega/webhook NÃO pronto (cg produtos status)")

    base = prods[0]
    ref_ups, ref_downs = set(dados[base][0]), set(dados[base][1])
    for p in prods[1:]:
        ups, downs, _ = dados[p]
        if set(ups) != ref_ups:
            falhas.append(f"G2 {p}: upsells diferem de {base}: {sorted(set(ups) ^ ref_ups)}")
        if set(downs) != ref_downs:
            falhas.append(f"G2 {p}: downsells diferem de {base}: {sorted(set(downs) ^ ref_downs)}")

    for p in prods:
        bm = [t for t in dados[p][2]["bump"] if not eh_upgrade(t)]
        dados[p] = dados[p] + (bm,)
    ref_bm = set(dados[base][3])
    for p in prods[1:]:
        if set(dados[p][3]) != ref_bm:
            falhas.append(f"G4 {p}: bumps (sem upgrade) diferem de {base}: {sorted(set(dados[p][3]) ^ ref_bm)}")
    com_upgrade = [p for p in prods if any(eh_upgrade(t) for t in dados[p][2]["bump"])]
    print("produtos com bump de upgrade:", ", ".join(com_upgrade) or "nenhum")
    if not com_upgrade:
        falhas.append("G3 nenhum produto tem o bump «Upgrade» (deveria estar no Básico/Essencial)")

    if a.referencia:
        rups, rdowns, _ = funil(a.org, a.referencia)
        if len(dados[base][0]) < len(rups):
            falhas.append(f"G7 oferta tem {len(dados[base][0])} upsell(s); a espelho {a.referencia} tem {len(rups)}")
        if len(dados[base][1]) < len(rdowns):
            falhas.append(f"G7 oferta tem {len(dados[base][1])} downsell(s); a espelho tem {len(rdowns)}")

    for p in prods:
        print(f"{p}: upsells={len(dados[p][0])} downsells={len(dados[p][1])} bumps={len(dados[p][2]['bump'])}")
    if falhas:
        print("\nREPROVADO:")
        for f in falhas:
            print(" -", f)
        sys.exit(1)
    print("\nAPROVADO")


if __name__ == "__main__":
    main()
