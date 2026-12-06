#!/usr/bin/env python3
"""Varre TEXTO e PROMPTS de uma oferta em busca de marcas do mercado de ORIGEM (hemisfério, voseo, regionalismos, moeda, fuso, bandeira, comida/objeto local).
Uso: varrer-marcas-mercado.py <pasta da oferta> [--origem es|fr|todas]
Roda ANTES de gerar qualquer imagem/vídeo/página e de novo antes de entregar. Texto de imagem NÃO é lido aqui: para imagem use o inventário visual (ADAPTACAO-CULTURAL-MERCADO.md § INVENTÁRIO DE MERCADO).
Sai com código 1 se achar algo. Dado de oferta/marca/conta nunca entra neste arquivo."""
import re, sys
from pathlib import Path
M = {
 "hemisfério/edição": r"hemisf[eé]rio|hemisph[eè]re|hemisferio|edici[oó]n norte|northern.hemisphere|southern.hemisphere|norte y sur|norte e sul|edi[cç][aã]o sul|rueda del sur|roue du sud|[eé]dition sud|\bsur\b(?= ?\()|inverno no sul",
 "voseo/regionalismo ES-AR": r"\b(prendé|elegí|reuní|conectate|probá|llevá|leé tu|escribí|guardá)\b|\bcolectivo\b|\bheladera\b|\bcelular\b|\bmate\b|\bvos\b",
 "regionalismo PT-BR": r"\b(celular|geladeira|ônibus|você|voc[eê]s|café da manhã|trem)\b",
 "marcas ES/FR no texto PT": r"\ben españa\b|\ben méxico\b|\ben espagne\b|\bnorte y sur\b|\bpreguntas\b|\bpr[aá]cticas\b|\bintenciones\b|\bquestions\b|\bintentions\b|\bbono\b",
 "moeda/fuso fora do mercado": r"\bARS\b|\bpesos?\b|\bMXN\b|\bUSD\b|\bR\$|\bBRL\b|hora de buenos aires|hora de méxico|GMT-3|UTC-3",
 "bandeira/objeto local": r"bandeira da argentina|bandera|🇦🇷|🇲🇽|🇧🇷|🇫🇷|\bmate\b|bombilla",
}
ORIG = {"es": ("hemisfério/edição","voseo/regionalismo ES-AR","marcas ES/FR no texto PT","moeda/fuso fora do mercado","bandeira/objeto local"),
        "fr": ("hemisfério/edição","marcas ES/FR no texto PT","moeda/fuso fora do mercado","bandeira/objeto local")}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
origem = (sys.argv[sys.argv.index("--origem")+1] if "--origem" in sys.argv else "todas")
raiz = Path(args[0]); chaves = ORIG.get(origem, tuple(M))
ign = ("_antes-", "_arquivo", "_descartad", "_removid", "node_modules", "/bruto/", "_superada", "_rev")
n = 0
for f in sorted(raiz.rglob("*")):
    if not f.is_file() or f.suffix.lower() not in (".md", ".txt", ".html", ".json", ".py") or any(i in str(f) for i in ign): continue
    if f.name in ("varrer-marcas-mercado.py",) or "ARTE-PENDENTE" in f.name or f.name.startswith(("BRIEFING","FONTES","STATUS","CLAUDE")): continue
    try: linhas = f.read_text(encoding="utf8").split("\n")
    except Exception: continue
    for i, l in enumerate(linhas, 1):
        for k in chaves:
            m = re.search(M[k], l, re.I)
            if m: print(f"{k}: {f.relative_to(raiz)}:{i}: …{l[max(0,m.start()-40):m.end()+40].strip()}…"); n += 1
print(f"\n{n} ocorrência(s)"); sys.exit(1 if n else 0)
