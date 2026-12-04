#!/usr/bin/env python3
"""Prancha de storyboard de UM criativo de vídeo (regra de 04/12/2026, references/PLANO-E-PRANCHA-KIE.md).
Uso: storyboard-kie.py <spec.json> <saida.jpg> [--nao-abrir]   (abre a prancha sozinho na tela da pessoa; nao pergunta antes)
spec.json = {"titulo": "...", "cenas": [{"img": "caminho.png|jpg|mp4", "tipo": "novo|existente|motion|tela",
  "dur": 8, "fala": "texto/legenda da cena", "nota": "movimento em 1 linha ou arquivo do take existente", "dur": 8 (segundos do clipe; credito = dur x taxa)}]}
- Cada cena = 1 coluna, na ordem de montagem: IMAGEM da cena em cima; embaixo a faixa colorida com o que acontece:
  novo      -> VAI GERAR (vídeo KIE)      amarelo
  existente -> JA EXISTE, NAO REGENERA    verde   (img = quadro do take existente; nota = arquivo/criativo onde ja foi usado)
  motion    -> MOTION (codigo/edicao), 0 cr   azul    (img = a cena do motion certinha)
  tela      -> GRAVACAO DE TELA, 0 cr     cinza
- Se img for .mp4, usa o quadro do segundo 0,5. Rodape: total de cenas novas x creditos, existentes, motion.
Caminhos entram por argumento (pasta com espaco ok). Sem dado de oferta no script.
"""
import sys, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1], encoding="utf8")); out = sys.argv[2]
def fonte(sz, bold=False):
    for p in ("/usr/share/fonts/TTF/DejaVuSans%s.ttf" % ("-Bold" if bold else ""), "/usr/share/fonts/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/liberation/LiberationSans-%s.ttf" % ("Bold" if bold else "Regular"), "/usr/share/fonts/noto/NotoSans-%s.ttf" % ("Bold" if bold else "Regular")):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
COR = {"novo": ((255, 214, 64), "VAI GERAR - video KIE"), "existente": ((120, 200, 120), "JA EXISTE - NAO REGENERA"),
       "motion": ((120, 170, 235), "MOTION (codigo/edicao) - 0 cr"), "tela": ((190, 190, 190), "GRAVACAO DE TELA - 0 cr")}
def quadro(p):
    if p.lower().endswith(".mp4"):
        t = os.path.join(tempfile.mkdtemp(), "q.png"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", p, "-frames:v", "1", t], check=True); p = t
    return Image.open(p).convert("RGB")
def quebra(d, txt, f, w):
    ls, cur = [], ""
    for pal in txt.split():
        if d.textlength((cur + " " + pal).strip(), font=f) <= w: cur = (cur + " " + pal).strip()
        else: ls.append(cur); cur = pal
    return ls + ([cur] if cur else [])
TAXA = spec.get("taxa", 5.5)  # creditos por segundo (Grok 720p, taxa REAL medida em 04/12/2026; a tabela diz 4,5)
cenas = spec["cenas"]
for c in cenas:
    if c["tipo"] == "novo" and "dur" in c: c["creditos"] = round(c["dur"] * TAXA, 1); c["tempo"] = "%g s" % c["dur"]
W, H = 360, 640; M = 10; FT = 150
f1, f2, f3 = fonte(17, True), fonte(15), fonte(22, True)
folha = Image.new("RGB", (M + len(cenas) * (W + M), 60 + H + FT + 50), "white"); d = ImageDraw.Draw(folha)
d.text((M, 14), spec.get("titulo", ""), fill="black", font=f3)
for k, c in enumerate(cenas):
    x = M + k * (W + M); im = quadro(c["img"]); im = im.resize((W, int(im.height * W / im.width))); im = im.crop((0, 0, W, min(im.height, H)))
    folha.paste(im, (x, 60)); cor, rot = COR[c["tipo"]]; y = 60 + H
    d.rectangle([x, y, x + W, y + FT], fill=cor); d.text((x + 6, y + 4), "%d. %s  %s" % (k + 1, c.get("tempo", ""), rot), fill="black", font=f1)
    linhas = quebra(d, c.get("nota", ""), f2, W - 12) + [""] + quebra(d, ("Fala: " + c["fala"]) if c.get("fala") else "", f2, W - 12)
    for j, l in enumerate(linhas[:6]): d.text((x + 6, y + 30 + j * 19), l, fill="black", font=f2)
n = [c for c in cenas if c["tipo"] == "novo"]; cr = sum(c.get("creditos", 0) for c in n)
tot = "TOTAL: %d cena(s) nova(s) = %g creditos (US$ %.2f) | %g s de video | %d ja existente(s) | %d motion | %d tela" % (len(n), cr, cr * 0.005, sum(c.get("dur", 0) for c in n), sum(c["tipo"] == "existente" for c in cenas), sum(c["tipo"] == "motion" for c in cenas), sum(c["tipo"] == "tela" for c in cenas))
d.text((M, 60 + H + FT + 14), tot, fill="black", font=f1); folha.save(out, quality=90); print(out)
# Abre SEMPRE na tela da pessoa, sem perguntar (regra 04/12/2026). Nao abrir so com --nao-abrir.
if "--nao-abrir" not in sys.argv:
    try: subprocess.Popen(["xdg-open", out], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e: print("xdg-open falhou:", e)
