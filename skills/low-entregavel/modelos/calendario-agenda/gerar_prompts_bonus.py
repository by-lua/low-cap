"""Prompts PT-PT de bónus e abertura (1 por página), a partir de produto/texto/. Uso: python3 -I gerar_prompts_bonus.py <pasta da oferta PT>
Cada prompt leva a página FINAL da ES como referência de layout (ficheiro .ref ao lado) e o texto PT-PT aprovado da secção. Caminhos por argumento (pasta com espaço ok)."""
import re, sys, pathlib

R = pathlib.Path(sys.argv[1]).resolve()
TX = R / "produto/texto"
PR = R / "produto/lote-imagens/paginas-2027/prompts"
ES = (R / "../Oferta Exemplo E/produto/ENTREGA").resolve()
GUIAS = R / "produto/lote-imagens/paginas-2027/refs-guia-pt"


def guia(nome, fallback):
    """Imagem-guia JÁ em português, usada só se a pessoa APROVOU o tipo (refs-guia-pt/APROVADAS.txt).
    Sem aprovação cai na página da origem: serve só para a página-TESTE; o lote se recusa a rodar assim."""
    ap = GUIAS / "APROVADAS.txt"
    ok = ap.exists() and nome in ap.read_text(encoding="utf8").split()
    p = GUIAS / f"guia-{nome}.png"
    return p if ok and p.exists() else fallback


A4 = "IMAGE SIZE: create the image at exact A4 portrait size, 1240x1754 px (210x297 mm, ratio 1:1.414). The artwork fills the whole canvas edge to edge: no white margin, no white strip and no empty band on any side."
FONE = "IMAGE SIZE: create the image at exact 9:16 phone portrait, 1080x1920 px. The artwork fills the whole canvas edge to edge: no white margin, no strip and no band on any side."
LINGUA = ("All text in correct European Portuguese (Portugal, Acordo Ortográfico de 1990) with proper accents and cedilla (á, é, í, ó, ú, â, ê, ô, ã, õ, ç), "
          "second person «tu». Write every word below exactly as given, none omitted, none added.")
CAB = ("Using the attached page as the exact style and layout reference (it is the approved page of the same product family: copy ONLY its layout, ornate plum-wine and gold border, "
       "aged parchment paper, section banners, hand-drawn icons and decorative style; every word on the new page comes from the text below), "
       "generate ONE single portrait A4 page. " + LINGUA)
LAYOUT = ("Labels at the start of a line ('Título', 'Subtítulo', 'Intro', 'Texto', 'Caixa', 'Ritual', 'Bênção', 'elementos do nicho', 'Mantra', 'Passos', 'Segurança') are layout hints: print only the text after the colon, "
          "in the matching design element (title as the large banner, intro as a paragraph, 'Caixa' as a framed box, 'Bênção' as a short line at the foot). "
          "Where the page text says 'oito linhas', 'linhas', 'caixa' or 'quadro', draw printable writing lines or frames. "
          "Never print the words 'Página', 'Título', 'Subtítulo' or any bracketed instruction; bracketed notes are layout instructions only. Do not print page numbers.")


FIXAS = "Calendário (acute accent on the á), Mágico, Ano (ends in -no, never ñ; «Roda do Ano e 8 nicho»), O que é (three words: O, que, é), Como (no accent), Porque (no accent), Cronologia (ends in -logia, no accent), Perguntas, Práticas, Intenções, Confiança, Meditação, Fertilidade"


def grafias(txt):
    ps = sorted({w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ]{4,}", txt) if re.search(r"ss|ç|ão|õe|lh|nh|ê|ô|â|ã|õ|ói|éi", w, re.I)})
    return ("Exact European Portuguese spellings used on this page (copy each letter for letter): " + FIXAS + ", " + ", ".join(ps[:80]) + ". ") if ps else ""


def limpa(t):
    t = re.sub(r"^>.*$", "", t, flags=re.M)
    t = t.replace("**", "").replace("`", "")
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def secoes(arq, padrao):
    t = (TX / arq).read_text(encoding="utf8")
    partes = re.split(rf"^## ({padrao}.*)$", t, flags=re.M)
    return [(partes[i], limpa(partes[i + 1])) for i in range(1, len(partes), 2)]


def grava(nome, prompt, ref, asp="3:4"):
    (PR / f"{nome}.txt").write_text(prompt, encoding="utf8")
    (PR / f"{nome}.ref").write_text(str(ref), encoding="utf8")
    (PR / f"{nome}.asp").write_text(asp, encoding="utf8")


def com_titulo(tit, corpo):
    """Se a secção não tem linha «Título:», o título (nome do signo, datas…) vem do cabeçalho «## Página N — …»."""
    if re.search(r"^Título:", corpo, re.M):
        return corpo
    t = tit.split("—", 1)[1].strip() if "—" in tit else tit
    return f"Título: {t}\n{corpo}"


def pagina(nome, sub, corpo, ref, extra="", fim=A4):
    cab = f"Header of the page: 'Oferta Exemplo E 2027' with subtitle '{sub}'. " if sub else ""
    p = (CAB + " " + cab + extra + "The page content, in order:\n\n" + corpo + "\n\n" + grafias(corpo) + LAYOUT + "\n\n" + fim)
    grava(nome, p, ref)


n = 0
# B1
for i, (tit, corpo) in enumerate(secoes("bonus/B1-ritual-de-passagem-2026-2027.md", r"Página \d+"), 1):
    pagina(f"b1-{i:02d}", "Ritual de Passagem 2026 → 2027", corpo, guia("b1", ES / f"bonus/B1/p{i}.png"),
           "Neutral illustrations only: night table, candle, bowl of water, branches, twelve grapes and a bolo-rei where natural. ")
    n += 1
# B2
b2 = limpa((TX / "bonus/B2-calendario-lunar-2027.md").read_text(encoding="utf8").split("\n", 1)[1])
pagina("b2-lunar", "Luas novas e cheias na hora de Lisboa", b2, guia("b2", ES / "bonus/B2/p1.png")); n += 1
# B3
for i, (tit, corpo) in enumerate(secoes("bonus/B3-atlas-magico-do-zodiaco.md", r"Página \d+"), 1):
    pagina(f"b3-{i:02d}", "Oferta Exemplo I Mágico do Zodíaco", com_titulo(tit, corpo), guia("b3", ES / f"bonus/B3/p{i}.png")); n += 1
# B4 Norte
for i, (tit, corpo) in enumerate(secoes("bonus/B4-roda-do-ano-norte.md", r"Página \d+"), 1):
    nota = ("Season art: Northern Hemisphere (match the northern season of the date). Panel illustration: the nicho's classic scene in its Northern Hemisphere season. "
            + ("At the foot add a writing box titled 'O meu nicho' with 4 dotted lines. Small footer note (very small): 'Usa de preferência uma vela LED.' " if i > 1 else ""))
    pagina(f"b4n-{i:02d}", "Roda do Norte · Roda do Ano e 8 nicho", corpo, guia("b4", ES / f"bonus/B4-norte/p{i}.png"), nota); n += 1
# B5
for i, (tit, corpo) in enumerate(secoes("bonus/B5-guia-da-bruxa-principiante.md", r"Página \d+"), 1):
    pagina(f"b5-{i:02d}", "Guia da Bruxa Principiante", corpo, guia("b5", ES / f"bonus/B5/p{i}.png")); n += 1
# B7
for i, (tit, corpo) in enumerate(secoes("bonus/B7-autocolantes-magicos.md", r"Folha \d+"), 1):
    intro = limpa((TX / "bonus/B7-autocolantes-magicos.md").read_text(encoding="utf8").split("## Folha 1")[0].split("\n", 1)[1])
    pagina(f"b7-{i:02d}", "Autocolantes Mágicos", com_titulo(tit, corpo), guia("b7", ES / f"bonus/B7/p{i}.png"),
           "Printable sticker sheet: plain light background, thick golden border on every sticker, only the short words listed. "); n += 1
# abertura
for nome, arq, esf, sub in (("ab-01", "esta-noite-10-minutos.md", "abertura/01-esta-noche.png", "Esta noite, 10 minutos"),
                            ("ab-02", "guia-de-impressao.md", "abertura/02-guia-impresion.png", "Guia de impressão")):
    corpo = limpa((TX / arq).read_text(encoding="utf8").split("\n", 1)[1])
    pagina(nome, sub, corpo, guia("abertura", ES / esf)); n += 1
# B6: fundos de ecrã com texto (1, 2, 3, 4, 6, 7)
b6 = (TX / "bonus/B6-fundos-de-ecra.md").read_text(encoding="utf8")
linhas = {int(m.group(1)): [c.strip() for c in m.group(0).strip("|").split("|")] for m in re.finditer(r"^\| (\d+) \|.*$", b6, re.M)}
for k in (1, 2, 3, 4, 6, 7):
    c = linhas[k]; texto = c[2].strip("« »").strip()
    if k == 6:
        nomes = [re.match(r"(\w+)", t.split("—", 1)[1].strip()).group(1) for t, _ in secoes("bonus/B4-roda-do-ano-norte.md", r"Página [2-9]")]
        texto = ", ".join(nomes) + " (the eight nicho names around the wheel, in this order, clockwise)"
    refp = guia("b6", ES / ("bonus/B6-norte/p%d.png" % k if k in (3, 6) else "bonus/B6/p%d.png" % k))
    p = ("Using the attached image as the exact style and layout reference (copy ONLY its illustration style, composition, ornate plum-wine and gold look and free zone at the top for the phone clock; "
         "every word on the new image comes from the text below), generate ONE single phone wallpaper, portrait 9:16. " + LINGUA +
         f" Scene: {c[1]}. Text on the image: only «{texto}», nothing else, " + ("in large clear gold lettering. " ) + grafias(texto) +
         "Never print numbers of pages, brackets or any other words.\n\n" + FONE)
    grava(f"b6-{k:02d}", p, refp, "9:16")
    n += 1
print("ok", n, "prompts de bónus/abertura")
