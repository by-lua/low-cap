#!/usr/bin/env python3
"""Escreve por código o texto de uma AGENDA sobre a página-base SEM TEXTO (teste de 06/12/2026).
Uso: escrever-sobre-base.py <base.png> <prompt.txt da página> <saida.png> [fontes_dir]
O texto vem do próprio prompt da página (única fonte: o texto aprovado). Geometria medida na base de abril (1536x2048).
Fontes: pack OFL em _skills/low-entregavel/fontes/."""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

base, prompt_f, saida = sys.argv[1:4]
FD = Path(sys.argv[4]) if len(sys.argv) > 4 else Path(__file__).resolve().parents[3] / "_skills/low-entregavel/fontes"
im = Image.open(base).convert("RGB")
d = ImageDraw.Draw(im)
P = Path(prompt_f).read_text(encoding="utf8")

def fonte(nome, tam, peso=500):
    f = ImageFont.truetype(str(FD / nome), tam)
    try: f.set_variation_by_axes([peso])
    except Exception: pass
    return f

PLAY_I = "PlayfairDisplay-Italic[wght].ttf"; EBG = "EBGaramond[wght].ttf"; EBG_I = "EBGaramond-Italic[wght].ttf"
CORM_I = "CormorantGaramond-Italic[wght].ttf"; CINZEL = "Cinzel[wght].ttf"
VINHO = (92, 22, 50); TINTA = (48, 28, 26); OURO = (247, 228, 176)

def centrado(txt, cx, cy, f, cor):
    w = d.textlength(txt, font=f); asc, desc = f.getmetrics()
    d.text((cx - w / 2, cy - (asc + desc) / 2), txt, font=f, fill=cor)

def faixa(txt, cx, cy, larg_max, tam=38):
    """Texto da faixa vinho: reduz a fonte até caber na largura da faixa."""
    while tam > 18:
        f = fonte(CORM_I, tam, 700)
        if d.textlength(txt, font=f) <= larg_max: break
        tam -= 1
    centrado(txt, cx, cy, f, OURO)

def quebra(txt, f, larg_fn, y0, linha):
    """Quebra gulosa; larg_fn(y) devolve (x_esq, x_dir) da linha em y. Devolve linhas [(x,y,texto)]."""
    palavras, out, y = txt.split(), [], y0
    atual = ""
    xl, xr = larg_fn(y)
    for p in palavras:
        t = (atual + " " + p).strip()
        if d.textlength(t, font=f) <= xr - xl: atual = t
        else:
            out.append((xl, y, atual)); y += linha; atual = p; xl, xr = larg_fn(y)
    if atual: out.append((xl, y, atual))
    return out

def bloco(txt, f_nome, peso, tam_max, y0, y_max, larg_fn, cor=TINTA, folga=1.22, tam_min=17):
    """Reduz a fonte até o bloco caber em y_max. Escreve e devolve o y final."""
    tam = tam_max
    while True:
        f = fonte(f_nome, tam, peso); linha = int(tam * folga)
        ls = quebra(txt, f, larg_fn, y0, linha)
        fim = ls[-1][1] + linha if ls else y0
        if fim <= y_max or tam <= tam_min: break
        tam -= 1
    for x, y, t in ls: d.text((x, y), t, font=f, fill=cor)
    return fim

def sec(n):
    m = re.search(r"Section %d [^:]*?:\s*(.*?)(?=\n\nSection %d|\n\nBanner titles|\n\nBottom blessing|$)" % (n, n + 1), P, re.S)
    return (m.group(1) if m else "").strip()

# ---------- cabeçalho ----------
titulo = re.search(r"Title: «([^»]+)»", P).group(1); sub = re.search(r"Subtitle: (.+?)\.?\n", P).group(1).strip().rstrip(".")
centrado(titulo, 768, 300, fonte(PLAY_I, 118, 700), VINHO)
centrado("Agenda Mágica", 768, 392, fonte(EBG_I, 54, 700), (72, 22, 42))
centrado(sub, 768, 448, fonte(EBG_I, 38, 500), (62, 32, 36))

# ---------- faixas ----------
faixa("1. Energia do mês", 297, 531, 350)
faixa("2. Correspondências do mês", 988, 531, 540)
m3 = re.search(r"Section 3 (.+?) — em 10 minutos:", P).group(1)
faixa(f"3. {m3} — em 10 minutos", 458, 1014, 500)
faixa("4. Práticas", 1152, 1014, 340)
faixa("5. Perguntas", 317, 1481, 360)
faixa("6. Intenções", 772, 1481, 250)
mes = re.search(r"Title: «(\w+) 2027»", P).group(1).lower()
faixa(f"7. O meu desejo para {mes}", 1220, 1481, 390)
faixa("8. Notas do meu ciclo", 753, 1771, 420)

# ---------- 1. energia ----------
bloco(sec(1), EBG, 500, 31, 585, 800, lambda y: (118, 492))

# ---------- 2. correspondências ----------
c = sec(2)
partes = dict(re.findall(r"(Deusas|Cristais|Plantas|Cores|Elemento): ([^·]+?)(?: ·|\.?$)", c))
rot = fonte(CINZEL, 25, 700)
for nome, x, y in [("DEUSAS", 772, 575), ("CRISTAIS", 1238, 575), ("PLANTAS", 750, 800), ("CORES", 1088, 800), ("ELEMENTO", 1357, 800)]:
    centrado(nome, x, y, rot, (74, 24, 44))
def itens(txt): return [s.strip() for s in txt.split(",")]
def legenda(txt, cx, y, larg=150, tam=26):
    t0 = tam
    while tam > 17 and d.textlength(txt, font=fonte(EBG, tam, 500)) > larg and " " not in txt: tam -= 1
    f = fonte(EBG, tam, 500); ls = quebra(txt, f, lambda yy: (cx - larg / 2, cx + larg / 2), y, int(tam * 1.15))
    for x, yy, t in ls: centrado(t, cx, yy + tam / 2, f, TINTA)
deusas = re.findall(r"([^,(]+?)\s*\(([^)]+)\)", partes.get("Deusas", ""))
for (nome, sig), cx in zip(deusas, (622, 772, 927)):
    legenda(nome.strip(), cx, 736, 160, 25); legenda("(" + sig + ")", cx, 763, 160, 18)
for t, cx in zip(itens(partes.get("Cristais", "")), (1102, 1237, 1372)): legenda(t, cx, 724, 140, 27)
for t, cx in zip(itens(partes.get("Plantas", "")), (600, 745, 878)): legenda(t, cx, 926, 122, 25)
for t, cx in zip(itens(partes.get("Cores", "")), (1002, 1088, 1185)): legenda(t, cx, 926, 105, 25)
legenda(partes.get("Elemento", "").strip(" ."), 1357, 926, 110, 27)

# ---------- 3. ritual ----------
r = sec(3); r = re.sub(r"^.*?— em 10 minutos:\s*", "", r)
seg = re.search(r"Small note under the ritual: (.+?)(?= Small italic line:|$)", r, re.S)
r_pass = r.split(" Small note under")[0]
extra_it = re.search(r"Small italic line: (.+)", r)
def larg_ritual(y): return (112, 610) if y < 1095 else ((112, 530) if y < 1325 else (112, 765))
passos = re.split(r"\s(?=\d\.\s)", r_pass)
partes_r = [(p, EBG, 500) for p in passos]
if seg: partes_r.append((seg.group(1).strip(), EBG, 450))
if extra_it: partes_r.append((extra_it.group(1).strip(), EBG_I, 450))
def monta(tam, desenha):
    y = 1062; linha = int(tam * 1.2)
    for txt, fn, pe in partes_r:
        f = fonte(fn, tam if not txt.startswith(("Segurança", "Como saber")) else tam - 3, pe)
        ls = quebra(txt, f, larg_ritual, y, linha)
        if desenha:
            for x, yy, t in ls: d.text((x, yy), t, font=f, fill=TINTA)
        y = (ls[-1][1] + linha if ls else y) + 6
    return y
for tam in range(27, 15, -1):
    if monta(tam, False) <= 1432: break
monta(tam, True)

# ---------- 4. práticas ----------
pr = [s.strip(" .") for s in sec(4).split("·") if s.strip()]
pr[0] = re.sub(r"^.*?checkboxes\)?:\s*", "", pr[0])
cy = [1072, 1122, 1169, 1217, 1265, 1313]
# 6º quadradinho: clona o 5º da base
box = im.crop((866, 1250, 904, 1282)); im.paste(box, (866, 1298))
for t, yc in zip(pr, cy):
    larg = (1440 if yc < 1085 else 1272) - 918
    f = fonte(EBG, 24, 500); ls = quebra(t, f, lambda yy: (918, 918 + larg), 0, 26)
    top = yc - (len(ls) * 26) / 2
    for i, (x, _, tx) in enumerate(ls): d.text((918, top + i * 26), tx, font=f, fill=TINTA)

# ---------- 5, 6. perguntas e intenções ----------
perg = [s.strip(" .") for s in re.sub(r" each followed by writing lines\.?", "", sec(5)).split("·")]
for t, yb in zip(perg, (1546, 1626, 1696)):
    f = fonte(EBG, 26, 500); ls = quebra(t, f, lambda yy: (135, 520), 0, 28)
    topo = yb - len(ls) * 28 - 2
    for i, (x, _, tx) in enumerate(ls): d.text((135, topo + i * 28), tx, font=f, fill=TINTA)
inten = [s.strip() for s in re.search(r"must be visible\):\s*(.+?)\s*\n", P).group(1).split("/")]
for t, yb in zip(inten, (1547, 1619, 1695)):
    d.text((612, yb - 34), t.strip(), font=fonte(EBG, 28, 500), fill=TINTA)

# ---------- bênção ----------
ben = re.search(r"Bottom blessing: (.+?)(?= Seasonal illustrations|\n)", P).group(1).strip()
centrado(ben, 806, 1963, fonte(CORM_I, 35, 700), OURO)

im.save(saida)
print("ok", saida)
