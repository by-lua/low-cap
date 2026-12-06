"""Gera os prompts das páginas 2027 (calendário e agenda), edição Norte, em PT-PT, a partir de ../../texto/.

Adaptado de oferta-exemplo-e/produto/lote-imagens/paginas-2027/gerar_prompts.py (06/12/2026).
Uso: python3 gerar_prompts.py   (lê ../../texto, grava ./prompts/norte-cal-MM.txt e norte-agenda-MM.txt)
Caminhos relativos a este arquivo (pasta com espaço: não usar cd/aspas soltas).
"""
import calendar
import pathlib
import re

AQUI = pathlib.Path(__file__).resolve().parent
TX = AQUI.parents[1] / "texto"
OUT = AQUI / "prompts"
OUT.mkdir(exist_ok=True)
MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
DIAS = ["SEG", "TER", "QUA", "QUI", "SEX", "SÁB", "DOM"]
A4 = ("Create the image at exact A4 portrait size, 1240×1754 px (210×297 mm, ratio 1:1.414). "
      "The artwork fills the whole canvas edge to edge: no white margin, no white strip, no border outside the design. ")
LINGUA = ("All text in correct European Portuguese (Portugal) with proper accents and cedillas (á, é, í, ó, ú, â, ê, ô, ã, õ, ç), second person singular tu. ")

ESCENA = {
    1: "deep winter night: a snowy pine forest under a crescent moon with a single lit candle",
    2: "end of winter: white candles, snowdrops pushing through the last snow and a small flame",
    3: "spring equinox: yellow daffodils, a small pot with sprouting seeds and a painted egg",
    4: "mid spring: violets, dandelions, lilac branches and a rose quartz on a mirror",
    5: "late spring: hawthorn blossom, lily of the valley, red and green ribbons braided on a branch",
    6: "summer solstice: radiant sun over a lavender field, a citrine in the light",
    7: "midsummer: a calm moonlit sea, a bowl of water with mint leaves and a moonstone",
    8: "first harvest: golden wheat sheaves, sunflowers and a loaf of bread under a warm sun",
    9: "autumn equinox: apples, grapes, falling leaves and a balanced pair of scales",
    10: "Samhain: pumpkins, a candle beside old family photos and a drifting mist",
    11: "early winter: a dark misty forest at dusk, black tourmaline at a doorway and a blue candle",
    12: "winter solstice: a Yule log with three candles (red, green, gold), holly and mistletoe",
}
ICON = {"🌑": "a black new moon icon", "🌓": "a half moon icon", "🌕": "a full moon icon", "🌗": "a half moon icon",
        "☀": "a tiny sun icon", "☿": "the Mercury symbol", "✦": "a small star", "🔥": "a tiny flame icon", "◐": "a small eclipse icon", "🇵🇹": "a tiny flag of Portugal icon"}


def corto(sym, txt):
    if sym in ("🌑", "🌓", "🌕", "🌗"):
        return re.sub(r"\s*·.*$", "", txt).strip()
    if sym == "☀":
        return re.sub(r"\s*\(.*\)", "", txt)
    if sym == "☿":
        return re.sub(r"\s*·.*$", "", txt).replace(" (início)", "").replace(" (fim)", "").strip()
    if sym == "✦":
        return re.split(r"\s*·", txt)[0].strip()
    if sym == "🔥":
        return re.sub(r",.*$", "", txt.replace("Sabbat — ", "")).strip()
    if sym == "◐":
        if "Sol" in txt:
            return "Eclipse anular do Sol" if "anular" in txt else "Eclipse total do Sol"
        return "Eclipse penumbral da Lua"
    return txt


def grafias(texto):
    """Palavras da página com grafia que o modelo costuma trocar pela espanhola (ss, ç, ão/õe, lh, nh, ê, acentos): lista afirmativa de grafias exatas."""
    fixas = ["Perguntas", "Práticas", "Correspondências", "Intenções", "Confiança", "Meditação", "Fertilidade", "Como saber que terminaste", "Erro comum", "Segurança", "Roda do Norte", "Equilíbrio", "Balanço"]
    ps = sorted({w.lower() for w in re.findall(r"(?<![A-Za-zÀ-ÿ-])[A-Za-zÀ-ÿ]{4,}(?![A-Za-zÀ-ÿ-])", texto) if re.search(r"ç|ão|õe|lh|nh|ê|ô|â|ã|õ|á|é|í|ó|ú|ss(?=[eoa])", w, re.I) and w.lower() not in {"blessing","large","margin","message","across","process"}})
    fixas = [x for x in fixas if x.lower() in texto.lower() or x in ("Correspondências", "Práticas", "Intenções", "Perguntas")]
    ps = [w for w in ps if w.lower() not in {x.lower() for x in fixas}]
    return ("Exact European Portuguese spellings used on this page (copy each letter for letter): " + ", ".join(fixas) + ", " + ", ".join(ps[:80]) + ". ") if ps else ""


def blocos(p):
    """Organiza o prompt em blocos (um por elemento da página), como na receita do GPT Play: referência, idioma, depois cada texto exato."""
    p = p.replace('"', "'").replace("\n", " ")
    marcas = ["Title:", "Grid header", "Small marks", "Under the grid", "Right column title", "Bottom scroll ribbon", "Bottom blessing:", "Banner titles",
              "Exact European Portuguese spellings", "Section 1 ", "Section 2 ", "Section 3 ", "Section 4 ", "Section 5 ", "Section 6 ", "Section 7 ", "Section 8 ",
              "All text in correct European Portuguese", "Create the image at exact A4", "ONE single image"]
    for m in marcas:
        p = p.replace(" " + m, "\n\n" + m, 1) if (" " + m) in p else p
    return p


def secao(doc, titulo):
    i = doc.index(titulo)
    j = doc.find("\n## ", i + 3)
    return doc[i: j if j > 0 else None]


def utc_nota(s):
    """Linha pequena sob a grelha: fases e Mercúrio em hora de Lisboa (WET no inverno, WEST no verão)."""
    partes = []
    for d, resto in re.findall(r"^- (\d+): (.+)$", s, re.M):
        m = re.search(r"(Lua nova|Quarto crescente|Lua cheia|Quarto minguante|Mercúrio retrógrado|Mercúrio direto)[^\n]*?(\d\d:\d\d)()", resto)
        if m:
            nome = m.group(1).replace("Mercúrio retrógrado", "Mercúrio retr.").replace("Mercúrio direto", "Mercúrio dir.")
            partes.append(f"{d} {nome} {m.group(2)}{m.group(3) or ''}")
    return " · ".join(partes)


cal = (TX / "calendario-2027-norte.md").read_text(encoding="utf8")
ag = (TX / "agenda-magica-2027-norte.md").read_text(encoding="utf8")
for m in range(1, 13):
    mes = MESES[m - 1]
    s = secao(cal, f"## {mes} 2027\n")
    marcas = {}
    for d, resto in re.findall(r"^- (\d+): (.+)$", s, re.M):
        sym = next((k for k in ICON if resto.startswith(k)), None)
        if sym:
            marcas.setdefault(int(d), []).append((sym, corto(sym, resto[len(sym):].strip())))
    for d in marcas:
        if len(marcas[d]) > 3:
            marcas[d] = [x for x in marcas[d] if x[0] != "☀"][:3]
    col = [c[2:] for c in re.search(r"Coluna « Energias e rituais do mês »:\n((?:- .+\n)+)", s).group(1).strip().split("\n")]
    cinta = re.search(r"\(bênção\): « (.+?) »", s).group(1)
    semanas = calendar.Calendar(firstweekday=0).monthdayscalendar(2027, m)
    ndias = calendar.monthrange(2027, m)[1]
    d1 = DIAS[calendar.weekday(2027, m, 1)]
    filas = "; ".join(f"row {i+1} = " + ", ".join(str(x) if x else "blank" for x in w) for i, w in enumerate(semanas))
    ult_col = DIAS[semanas[-1].index(ndias)]
    mk = "; ".join(f"day {d} " + " and ".join(f"{ICON[sy]} labeled '{t}'" for sy, t in v) for d, v in sorted(marcas.items()))
    nota = utc_nota(s)
    p = (f"The attached image is the APPROVED design of this calendar page with all of its text removed. Reproduce it exactly as it is: the same illustrations, the same colors, the same ornaments, the same frame, the same banners and boxes, the same layout. Do not redraw, restyle or reinvent anything; only write the text given below into the empty areas. "
         f"generate ONE single portrait page with the SAME frame, same ornate plum-wine and gold border, same BRIGHT light-cream aged parchment paper (the grid and the right column stay light cream with dark plum text, in every month, autumn months included), same muse with the moon at the top right, same black cat and lilies at the bottom, "
         f"same layout, same fonts and same proportions. {A4}{LINGUA}"
         f"Title: {mes} 2027. Subtitle: Calendário das Bruxas · Roda do Norte. "
         f"The illustration at the top left shows this scene: {ESCENA[m]}. "
         f"Grid header, starting on MONDAY: SEG TER QUA QUI SEX SÁB DOM. {mes} 2027 has {ndias} days and day 1 falls on column {d1}: {filas}. "
         f"The last day {ndias} is under column {ult_col}. Small marks inside the cells, short text only: {mk}. "
         f"Under the grid, in very small clear text: Horas de Lisboa. {nota}. "
         f"Right column title written exactly: Energias e rituais do mês (the word is rituais, ending in -ais). Right column items, each with a small hand-drawn icon: " + "; ".join(col) + ". The last column item (Em Portugal) is long: write it in smaller text so every word stays fully inside the column box, clear of the cat and the flowers. "
         f"Bottom scroll ribbon text, in European Portuguese, written exactly as: {cinta} Every number and word exactly as written, no other text. @@GRAF@@ONE single image, not a grid, not a collage, no watermark.")
    p = p.replace("@@GRAF@@", grafias(p.replace("@@GRAF@@", "")))
    (OUT / f"norte-cal-{m:02d}.txt").write_text(blocos(p), encoding="utf8")

    a = secao(ag, f"## {mes} 2027 — Agenda Mágica")
    sub = re.search(r"Subtítulo: (.+)", a).group(1)
    energia = " ".join(re.split(r"(?<=\.)\s", re.search(r"1\. Energia do mês\n+(.+)", a).group(1))[:3])
    corr = dict(re.findall(r"- (Deusas e arquétipos|Cristais|Plantas e flores|Cores|Elemento): (.+)", a))
    rit = re.search(r"3\. (.+?) — em 10 minutos\n((?:   .+\n)+)", a)
    pasos = [x.strip() for x in rit.group(2).rstrip().split("\n")]
    seg = next((x for x in pasos if x.startswith("Segurança")), None)
    pasos = [x for x in pasos if not x.startswith("Segurança")]
    cierre = re.search(r"(Como saber que terminaste:.+)", a)
    pract = re.findall(r"- ☐ (.+)", a)
    preg = re.findall(r"- (.+?\?)  \(linhas", a)
    bend = re.search(r"Bênção do mês: « (.+?) »", a).group(1)
    pa = (f"The attached image is the APPROVED design of this agenda page with all of its text removed. Reproduce it exactly as it is: the same illustrations, the same colors, the same ornaments, the same frame, the same banners and boxes, the same layout. Do not redraw, restyle or reinvent anything; only write the text given below into the empty areas. "
          f"generate ONE single portrait page with the SAME frame, same ornate plum-wine and gold border, same aged parchment paper, same numbered section boxes in the same positions, same small hand-drawn icons and decorative style. "
          f"{A4}{LINGUA}"
          f"The page has EXACTLY EIGHT numbered section boxes, in this order and none omitted: 1 Energia do mês, 2 Correspondências do mês, 3 the ritual, 4 Práticas, 5 Perguntas, 6 Intenções, 7 O meu desejo, 8 Notas do meu ciclo; sections 5, 6 and 7 sit side by side in one row. "
          f"Title: «{mes} 2027» as the large heading, with «Agenda Mágica» as a separate line below it (no dash between them). Subtitle: {sub}. "
          f"Section 1 Energia do mês: {energia} Section 2 Correspondências do mês: Deusas: {corr['Deusas e arquétipos']} · Cristais: {corr['Cristais']} · "
          f"Plantas: {corr['Plantas e flores']} · Cores: {corr['Cores']} · Elemento: {corr['Elemento']}. Section 3 {rit.group(1)} — em 10 minutos: " + " ".join(pasos) +
          (f" Small note under the ritual: {seg}" if seg else "") +
          (f" Small italic line: {cierre.group(1)}" if cierre else "") +
          " Section 4 Práticas (checkboxes): " + " · ".join(pract) + ". Section 5 Perguntas: " + " · ".join(preg) + " each followed by writing lines. "
          f"Section 6 Intenções (a box with three short lines, must be visible): Quero começar… / Quero fortalecer… / Quero deixar para trás… Section 7 O meu desejo para {mes.lower()} (empty box). Section 8 Notas do meu ciclo (lines). Banner titles written letter for letter in European Portuguese: «Correspondências do mês» spelled C-o-r-r-e-s-p-o-n-d-ê-n-c-i-a-s (the ê carries a circumflex), «Práticas» spelled P-r-á-t-i-c-a-s, «Intenções» spelled I-n-t-e-n-ç-õ-e-s, «Perguntas» spelled P-e-r-g-u-n-t-a-s, «Notas do meu ciclo». "
          f"Bottom blessing: {bend} Seasonal illustrations: {ESCENA[m]}. Every word exactly as written. "
          f"@@GRAF@@ONE single image, not a grid, not a collage, no watermark.")
    pa = pa.replace("@@GRAF@@", grafias(pa.replace("@@GRAF@@", "")))
    (OUT / f"norte-agenda-{m:02d}.txt").write_text(blocos(pa), encoding="utf8")
print("ok", len(list(OUT.glob("*.txt"))))

# ---- ETAPA 1: base SEM TEXTO (visual aprovado da origem, zero palavras) ----
BASE = ("Edit the attached page: remove every letter, word, number and symbol written on it (titles, banner labels, section texts, dates, "
        "the ribbon text, the numbers inside the boxes) and leave all of those places EMPTY and clean: empty section boxes, empty banner ribbons, "
        "empty checkboxes, empty writing lines. Keep every illustration, color, ornament, icon, frame, box, banner shape and the whole layout exactly "
        "identical to the attached page, at the same positions. Do not add any new text, letters or numerals. The result is the same page as a blank template. ")
for tipo in ("agenda", "cal"):
    for m in range(1, 13):
        (OUT / f"base-{tipo}-{m:02d}.txt").write_text(BASE + A4 + "ONE single image, no watermark.", encoding="utf8")

# ---- MÉTODO A (direto): a ref é a página aprovada da origem COM texto de outro idioma; pede-se a mesma página no idioma novo ----
DIRETO = ("The attached image is my approved product page, currently written in Spanish. Recreate this exact same page, identical in every visual aspect: the same "
          "illustrations, the same colors, the same ornaments, the same frame, the same banners and boxes, the same layout. Change only the language: every text on the "
          "page must be in European Portuguese (Portugal), using exactly the text given below. ")
for p in sorted(OUT.glob("norte-*.txt")):
    t = p.read_text(encoding="utf8")
    i = t.index("\n\n")
    (OUT / p.name.replace("norte-", "direto-")).write_text(DIRETO + t[i+2:].lstrip(), encoding="utf8")
