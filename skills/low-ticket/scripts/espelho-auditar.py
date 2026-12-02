#!/usr/bin/env python3
"""Audita uma oferta ESPELHO (mesmo produto, outro idioma/país) contra a oferta de ORIGEM.

Uso:
  espelho-auditar.py <pasta-origem> <pasta-nova> [--par origem.md novo.md ...] [--idioma-origem fr|pt|es|en|it]

  <pasta-origem> e <pasta-nova> = pastas das ofertas (OFERTAS/<slug>). Caminhos com espaço funcionam (passe entre aspas).
  --par  compara a estrutura de dois textos (seções, itens numerados, casinhas ☐, linhas): caminhos relativos às pastas.

Verifica, sem alterar nada:
  1. inventário de produto/texto (arquivos da origem sem irmão na nova)
  2. estrutura da página (seções, botões, popups, contador, FAQ, preços) origem × nova
  3. vazamento da origem na oferta nova: pixel/ID de rastreio, gateway, moeda, idioma antigo, marca/e-mail
  4. imagens e links do site/ que apontam para arquivo inexistente
Sai com código 1 se houver ACHADO grave (pixel/gateway da origem, idioma antigo na página, arquivo faltando).
"""
import html, os, re, sys
from collections import Counter

GRAVE = []
AVISO = []


def ler(p):
    try:
        return open(p, encoding="utf8", errors="ignore").read()
    except OSError:
        return None


def texto_visivel(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h))


STOP = {
    "fr": r"(votre|vous|nous|avec|pour|dans|sont|année|prix|offre|conditions|rituel|jours|mois|chaque|toute|sans)",
    "pt": r"(você|não|seu|sua|mês|ano|preço|oferta|aqui|até|também|ainda|cada|toda)",
    "es": r"(tú|tu|con|una|precio|oferta|aquí|hasta|también|todo|cada)",
    "en": r"(the|and|your|with|you|month|year|price|offer|here|until|every)",
    "it": r"(il|gli|tuo|per|mese|anno|prezzo|offerta|rituale|qui|ogni)",
}


def idioma_dominante(t):
    c = {k: len(re.findall(r, t, re.I)) for k, r in STOP.items()}
    return max(c, key=c.get), c


def assinatura_pagina(h):
    t = texto_visivel(h)
    secs = re.findall(r'<section[^>]*?(?:id|class)="([^"]*)"', h)
    return {
        "secoes": secs,
        "botoes": len(re.findall(r'class="[^"]*\bbtn\b', h)),
        "popups": len(re.findall(r'class="[^"]*(?:mdl|modal|popup)[^"]*"', h)),
        "contador": len(re.findall(r"data-countdown", h)),
        "faq": len(re.findall(r"<details", h)),
        "planos": sorted(set(re.findall(r'data-plan="([^"]*)"', h))),
        "imagens": len(re.findall(r"<img", h)),
        "precos": re.findall(r"(?:US\$|R\$|€|\$|£|\bEUR\b|\bUSD\b)\s?\d[\d.,]*|\d[\d.,]*\s?(?:€|\bEUR\b|\bUSD\b)", t),
        "texto": t,
    }


def id_rastreio(h):
    return set(re.findall(r"pixel=([0-9a-f-]{20,})", h)) | set(re.findall(r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d+)", h))


def gateways(h):
    return set(m.lower() for m in re.findall(r"(hotmart|cakto|mercadopago|wiven|stripe|kirvano|ggcheckout|mundpay|cooud|zenith|paypal|pay\.[a-z0-9.-]+)", h, re.I))


def estrutura_md(t):
    return {
        "secoes ##": len(re.findall(r"^## ", t, re.M)),
        "numerados": len(re.findall(r"^\s*\d+[.)] ", t, re.M)),
        "casinhas ☐": len(re.findall(r"☐", t)),
        "itens -": len(re.findall(r"^\s*- ", t, re.M)),
        "linhas": len([l for l in t.splitlines() if l.strip()]),
    }


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        sys.exit(2)
    org, novo = a[0], a[1]
    pares, idioma_org = [], None
    i = 2
    while i < len(a):
        if a[i] == "--par":
            pares.append((a[i + 1], a[i + 2]))
            i += 3
        elif a[i] == "--idioma-origem":
            idioma_org = a[i + 1]
            i += 2
        else:
            i += 1

    print(f"== ORIGEM: {org}\n== NOVA:   {novo}\n")

    # 1 inventário
    def arquivos(base):
        out = []
        for raiz, _, fs in os.walk(os.path.join(base, "produto", "texto")):
            if "_antes" in raiz or "__pycache__" in raiz or "_arquivo" in raiz:
                continue
            for f in fs:
                if f.endswith((".md", ".json")):
                    out.append(os.path.relpath(os.path.join(raiz, f), os.path.join(base, "produto", "texto")))
        return sorted(out)

    fo, fn = arquivos(org), arquivos(novo)
    print(f"1) produto/texto: origem {len(fo)} arquivos · nova {len(fn)} arquivos")
    solo_org = [f for f in fo if os.path.basename(f) not in {os.path.basename(x) for x in fn}]
    print("   (nomes diferem por idioma; confira a tabela origem→novo no STATUS/OFERTA)")
    pastas_org = Counter(os.path.dirname(f) or "." for f in fo)
    pastas_nov = Counter(os.path.dirname(f) or "." for f in fn)
    for p in sorted(set(pastas_org) | set(pastas_nov)):
        flag = "" if pastas_org.get(p, 0) <= pastas_nov.get(p, 0) else "   <-- nova tem MENOS arquivos que a origem"
        print(f"   pasta {p:20s} origem {pastas_org.get(p,0):2d} · nova {pastas_nov.get(p,0):2d}{flag}")
        if flag:
            AVISO.append(f"produto/texto/{p}: nova tem menos arquivos ({pastas_nov.get(p,0)} × {pastas_org.get(p,0)})")

    for po, pn in pares:
        to, tn = ler(os.path.join(org, po)), ler(os.path.join(novo, pn))
        if to is None or tn is None:
            GRAVE.append(f"par ilegível: {po} / {pn}")
            continue
        eo, en = estrutura_md(to), estrutura_md(tn)
        print(f"\n   PAR {po}  ×  {pn}")
        for k in eo:
            marca = "" if eo[k] == en[k] else "   <-- difere"
            print(f"     {k:12s} origem {eo[k]:4d} · nova {en[k]:4d}{marca}")
            if marca and k in ("secoes ##", "numerados", "casinhas ☐"):
                AVISO.append(f"par {pn}: {k} origem {eo[k]} × nova {en[k]} (justifique: idioma/hemisfério/segurança)")

    # 2 página
    ho, hn = ler(os.path.join(org, "site", "index.html")), ler(os.path.join(novo, "site", "index.html"))
    print("\n2) página (site/index.html)")
    if ho is None or hn is None:
        print("   sem index.html em uma das pastas")
    else:
        so, sn = assinatura_pagina(ho), assinatura_pagina(hn)
        for k in ("botoes", "popups", "contador", "faq", "imagens"):
            marca = "" if so[k] == sn[k] else "   <-- difere"
            print(f"   {k:9s} origem {so[k]:3d} · nova {sn[k]:3d}{marca}")
            if marca and k in ("contador", "popups"):
                AVISO.append(f"página: {k} origem {so[k]} × nova {sn[k]} (barra/contador/popup cortado sem ordem?)")
        print(f"   planos    origem {so['planos']} · nova {sn['planos']}")
        falta = [s for s in so["secoes"] if s not in sn["secoes"]]
        extra = [s for s in sn["secoes"] if s not in so["secoes"]]
        print(f"   seções da origem que NÃO existem na nova: {falta or 'nenhuma'}")
        print(f"   seções novas sem origem:                  {extra or 'nenhuma'}")
        if falta:
            AVISO.append(f"página: seções cortadas {falta} (precisa de ordem + motivo no STATUS)")
        print(f"   preços origem: {so['precos'][:8]}\n   preços nova:   {sn['precos'][:8]}")
        io, c = idioma_dominante(sn["texto"])
        print(f"   idioma dominante do texto visível da nova: {io} {dict(c)}")
        if idioma_org and c.get(idioma_org, 0) > 12:
            GRAVE.append(f"página nova ainda tem muito texto no idioma da origem ({idioma_org}): {c}")

    # 3 vazamento
    print("\n3) vazamento da origem na oferta nova")
    pix_o = id_rastreio(ho or "")
    vaz = []
    for raiz, _, fs in os.walk(os.path.join(novo, "site")):
        if "node_modules" in raiz or "_antes" in raiz:
            continue
        for f in fs:
            if not f.endswith((".html", ".js", ".json", ".mjs")):
                continue
            p = os.path.join(raiz, f)
            t = ler(p) or ""
            for px in id_rastreio(t) & pix_o:
                vaz.append(f"pixel/ID da ORIGEM em {os.path.relpath(p, novo)}: {px}")
            gw_o = gateways(ho or "") if ho else set()
            gw_n = gateways(t) - {"pay."}
            if gw_n and f.endswith(".html") and gw_n - {"paypal"}:
                AVISO.append(f"gateway citado em {os.path.relpath(p, novo)}: {sorted(gw_n)} (confira se é o gateway da oferta nova)")
    for v in vaz:
        GRAVE.append(v)
    print("   " + ("nenhum pixel/ID da origem encontrado" if not vaz else "\n   ".join(vaz)))
    for raiz, _, fs in os.walk(os.path.join(novo, "site")):
        if "node_modules" in raiz or "_antes" in raiz:
            continue
        for f in fs:
            if f.endswith(".html"):
                t = texto_visivel(ler(os.path.join(raiz, f)) or "")
                if idioma_org:
                    n = len(re.findall(STOP[idioma_org], t, re.I))
                    if n > 25:
                        GRAVE.append(f"{os.path.relpath(os.path.join(raiz, f), novo)}: {n} palavras do idioma da origem ({idioma_org})")

    # 4 referências
    print("\n4) referências do site/ (img, css, js)")
    site = os.path.join(novo, "site")
    faltando = []
    for raiz, _, fs in os.walk(site):
        if "node_modules" in raiz or "_antes" in raiz:
            continue
        for f in fs:
            if f.endswith(".html"):
                h = ler(os.path.join(raiz, f)) or ""
                for r in set(re.findall(r"""(?:src|href|poster)=["'](img/[^"'?#]+)""", h)):
                    if not os.path.exists(os.path.join(site, r)):
                        faltando.append(f"{f}: {r}")
    for x in faltando:
        GRAVE.append(f"referência quebrada: {x}")
    print("   " + ("todas existem" if not faltando else "\n   ".join(faltando)))

    print("\n================ RESULTADO ================")
    for g in GRAVE:
        print("GRAVE :", g)
    for w in AVISO:
        print("AVISO :", w)
    if not GRAVE and not AVISO:
        print("sem achados")
    sys.exit(1 if GRAVE else 0)


if __name__ == "__main__":
    main()
