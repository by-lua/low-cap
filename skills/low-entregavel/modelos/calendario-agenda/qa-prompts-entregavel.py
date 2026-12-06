"""QA dos 24 prompts do entregável PT contra o texto aprovado. Uso: python3 -I qa-prompts-entregavel.py <pasta oferta-exemplo-e-pt>"""
import sys, re, pathlib, calendar

R = pathlib.Path(sys.argv[1])
TX = R / "produto/texto"
PR = R / "produto/lote-imagens/paginas-2027/prompts"
cal = (TX / "calendario-2027-norte.md").read_text(encoding="utf8")
ag = (TX / "agenda-magica-2027-norte.md").read_text(encoding="utf8")
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
ICONS = "🌑🌓🌕🌗☀☿✦🔥◐"
PT = "🇵🇹"
ES = re.compile(r"\b(el|los|las|del|una|con|tus|año|pasos?|mes de|luna|cuarto|rueda|energ[ií]as|aquí|más|también|hacer|noche|días?)\b", re.I)
PTBR = re.compile(r"\b(você|vocês|tela|arquivo|celular|fazendo|usuário|equipe|ônibus|gente)\b", re.I)
erros = []
avisos = []


def sec(doc, titulo):
    i = doc.index(titulo)
    j = doc.find("\n## ", i + 3)
    return doc[i:j if j > 0 else None]


def err(m, msg):
    erros.append(f"{MESES[m-1]}: {msg}")


for m in range(1, 13):
    mes = MESES[m - 1]
    s = sec(cal, f"## {mes} 2027\n")
    p = (PR / f"norte-cal-{m:02d}.txt").read_text(encoding="utf8")
    # grelha: tabela do texto x grelha calculada
    tab = [[c.strip() for c in l.strip().strip("|").split("|")] for l in s.split("\n") if l.startswith("|")]
    calc = calendar.Calendar(firstweekday=0).monthdayscalendar(2027, m)
    if [[c for c in r] for r in tab] != [[str(x) if x else "" for x in w] for w in calc]:
        err(m, "tabela de dias do texto difere do calendário real de 2027")
    ndias = calendar.monthrange(2027, m)[1]
    if f"has {ndias} days" not in p:
        err(m, "nº de dias errado no prompt")
    # marcas: cada linha «- d: <ícone>» deve aparecer (dia + rótulo)
    linhas = re.findall(r"^- (\d+): (.+)$", s, re.M)
    marcas_txt = [(int(d), r) for d, r in linhas if r[0] in ICONS or r.startswith("🇵🇹")]
    n_prompt = len(re.findall(r"labeled '", p))
    if n_prompt < len(marcas_txt) - 3:
        err(m, f"marcas no prompt ({n_prompt}) bem menos que no texto ({len(marcas_txt)})")
    dias_cheios = {}
    for d, r in marcas_txt:
        dias_cheios[d] = dias_cheios.get(d, 0) + 1
    for d, n in dias_cheios.items():
        if n > 3:
            avisos.append(f"{mes}: dia {d} tem {n} marcas (o gerador corta para 3, tira o sol)")
        if f"day {d} " not in p:
            err(m, f"dia {d} com marca no texto não aparece no prompt")
    # fita e coluna
    fita = re.search(r"\(bênção\): « (.+?) »", s).group(1)
    if fita not in p:
        err(m, "fita (bênção) não está literal")
    col = re.search(r"Coluna « Energias e rituais do mês »:\n((?:- .+\n)+)", s).group(1).strip().split("\n")
    for c in col:
        if c[2:] not in p:
            err(m, f"item da coluna ausente: {c[2:]}")
    # nota UTC: horas e (em Lisboa)
    for h in re.findall(r"(\d\d:\d\d)", " ".join(r for _, r in marcas_txt if r[0] in "🌑🌓🌕🌗")):
        if h not in p:
            err(m, f"hora {h} ausente na nota UTC")
    if "UTC" in p or "UTC" in s:
        err(m, "ainda há UTC no texto ou no prompt do calendário")
    if "Horas de Lisboa" not in p:
        err(m, "nota «Horas de Lisboa» ausente no prompt")
    n_pt_txt = len([1 for _, r in marcas_txt if r.startswith(PT)])
    if n_pt_txt != len(re.findall(r"Portugal icon labeled", p)):
        avisos.append(f"{mes}: marcas 🇵🇹 no texto={n_pt_txt}, no prompt={len(re.findall(r'Portugal icon labeled', p))}")
    if ES.search(re.sub(r"'[^']*'", "", p.split("same proportions.")[1])):
        avisos.append(f"{mes} cal: possível palavra ES no prompt: {ES.search(p.split('same proportions.')[1]).group(0)}")
    if PTBR.search(p):
        err(m, f"brasileirismo no prompt cal: {PTBR.search(p).group(0)}")
    if len(p.split()) > 520:
        avisos.append(f"{mes} cal: prompt longo ({len(p.split())} palavras)")

    # agenda
    a = sec(ag, f"## {mes} 2027 — Agenda Mágica")
    pa = (PR / f"norte-agenda-{m:02d}.txt").read_text(encoding="utf8")
    pas = re.search(r"3\. (.+?) — em 10 minutos\n((?:   .+\n)+)", a)
    passos = [x.strip() for x in pas.group(2).rstrip().split("\n") if not x.strip().startswith("Segurança")]
    if len(passos) != 4:
        avisos.append(f"{mes} agenda: ritual tem {len(passos)} passos (esperado 4)")
    for x in passos:
        if x not in pa:
            err(m, f"passo do ritual ausente: {x[:40]}")
    seg = [x for x in pas.group(2).split("\n") if x.strip().startswith("Segurança")]
    if not seg and re.search(r"vela|fogo|incenso|chama", pas.group(2), re.I):
        err(m, "ritual com fogo e sem nota de Segurança no texto")
    elif not seg:
        pass
    elif seg and seg[0].strip() not in pa:
        err(m, "nota de Segurança ausente")
    for k in ("Deusas e arquétipos", "Cristais", "Plantas e flores", "Cores", "Elemento"):
        v = re.search(rf"- {k}: (.+)", a)
        if not v or v.group(1) not in pa:
            err(m, f"correspondência «{k}» ausente")
    pract = re.findall(r"- ☐ (.+)", a)
    for x in pract:
        if x not in pa:
            err(m, f"prática ausente: {x}")
    preg = re.findall(r"- (.+?\?)  \(linhas", a)
    if len(preg) != 3:
        err(m, f"perguntas = {len(preg)} (esperado 3)")
    for x in preg:
        if x not in pa:
            err(m, f"pergunta ausente: {x}")
    en = re.search(r"1\. Energia do mês\n+(.+)", a).group(1)
    frases = re.split(r"(?<=\.)\s", en)
    if len(frases) > 3:
        err(m, f"texto «Energia do mês» tem {len(frases)} frases e o gerador só leva 3 (corta {frases[3:]})")
    if re.search(r"Bênção do mês: « (.+?) »", a).group(1) not in pa:
        err(m, "bênção da agenda ausente")
    if "Como saber que terminaste" in a and "Como saber que terminaste" not in pa:
        err(m, "linha «Como saber que terminaste» ausente")
    if ES.search(re.sub(r"'[^']*'", "", pa.split("decorative style.")[1])):
        avisos.append(f"{mes} agenda: possível palavra ES: {ES.search(pa.split('decorative style.')[1]).group(0)}")
    if PTBR.search(pa):
        err(m, f"brasileirismo no prompt agenda: {PTBR.search(pa).group(0)}")
    if re.search(r"\(linhas|\(caixa|\(lista", pa):
        err(m, "marcador de layout vazou para o prompt agenda")
    n = len(pa.split())
    if n > 600:
        avisos.append(f"{mes} agenda: prompt com {n} palavras (risco de omissão de seção)")
print("ERROS:", len(erros))
for e in erros:
    print(" -", e)
print("AVISOS:", len(avisos))
for e in avisos:
    print(" -", e)
