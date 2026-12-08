#!/usr/bin/env python3
"""Motion PRETO por especificação (linha branca fina, título pequeno no topo, legenda serifada palavra a palavra embaixo).
Cada criativo escolhe as cenas que acompanham a copy dele; NÃO reutilizar o mesmo motion em vários criativos.
Uso: motion-preto.py <spec.json> <saida.mp4>
spec.json = {"cenas":[{"tipo":"desordem|pagina|grade|lombadas|linha|checklist","titulo":"...","frase":"...","dur":4.5,"numero":"73","legenda_numero":"libros"}, ...]}
Tipos: desordem (páginas soltas), pagina (uma página do material desenhada em linha), grade (contador + grade de quadradinhos),
lombadas (prateleira de livros + «?»), linha (linha do tempo que se conecta), checklist (lista com marcas que aparecem). Caminhos por argumento."""
import sys, os, math, json, subprocess, tempfile, glob
from PIL import Image, ImageDraw, ImageFont
spec = json.load(open(sys.argv[1], encoding="utf8")); saida = sys.argv[2]
W, H, FPS = 1080, 1920, 24
def f(pad, n):
    c = [x for p in pad for x in glob.glob(p, recursive=True)]; return ImageFont.truetype(c[0], n)
SER = ["/usr/share/fonts/**/LiberationSerif-Regular.ttf", "/usr/share/fonts/**/DejaVuSerif.ttf"]
SANS = ["/usr/share/fonts/**/LiberationSans-Bold.ttf", "/usr/share/fonts/**/DejaVuSans-Bold.ttf"]
fs, ft, fb, fsm = f(SER, 64), f(SANS, 40), f(SANS, 200), f(SER, 34)
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
BR = lambda a=255: (255, 255, 255, int(a))
def card(d, x, y, w, h, a=255, play=True):
    d.rounded_rectangle([x, y, x + w, y + h], 8, outline=BR(a), width=2)
    if play:
        cx, cy = x + w / 2, y + h / 2; d.polygon([(cx - 9, cy - 12), (cx - 9, cy + 12), (cx + 13, cy)], outline=BR(a))
def desordem(t, d, c):
    for k in range(7):
        p = ease((t - 0.15 * k) / 0.6); x = 140 + k * 110; y = 700 + (k % 3 - 1) * 120 + (1 - p) * -300
        card(d, x, y, 100, 140, 255 * p, False)
        for l in range(5): d.line([x + 14, y + 30 + l * 18, x + 86, y + 30 + l * 18], fill=BR(200 * p), width=2)
    d.text((W / 2, 1180), c.get("legenda_numero", "sin orden"), font=fsm, fill=BR(255 * ease(t - 1)), anchor="mm")
def pagina(t, d, c):  # uma página do material desenhada em linha, entrando
    p = ease(t / 0.9); x0, y0, w, h = 140, 560 + (1 - p) * 120, 800, 560; a = 255 * p
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 14, outline=BR(a), width=3)
    for i in range(7):  # linha do tempo (7 cartões)
        q = ease((t - 0.4 - i * 0.12) / 0.4); cx = x0 + 30 + i * 108
        d.rounded_rectangle([cx, y0 + 30, cx + 92, y0 + 130], 8, outline=BR(255 * q), width=2)
    for r in range(4):  # blocos de texto
        q = ease((t - 1.2 - r * 0.15) / 0.4); yy = y0 + 170 + r * 90
        d.rounded_rectangle([x0 + 30, yy, x0 + 360, yy + 70], 8, outline=BR(255 * q), width=2)
        for l in range(2): d.line([x0 + 48, yy + 24 + l * 22, x0 + 340, yy + 24 + l * 22], fill=BR(180 * q), width=2)
    q = ease((t - 1.6) / 0.5); d.ellipse([x0 + 520, y0 + 190, x0 + 740, y0 + 410], outline=BR(255 * q), width=3)
    d.text((x0 + 630, y0 + 300), c.get("legenda_numero", ""), font=fsm, fill=BR(255 * q), anchor="mm")
def grade(t, d, c):
    d.text((W / 2, 700), str(int(int(c.get("numero", "73")) * ease(t / 1.2))), font=fb, fill=BR(), anchor="mm")
    d.text((W / 2, 860), c.get("legenda_numero", ""), font=fsm, fill=BR(200), anchor="mm")
    for n in range(73):
        r, cc = divmod(n, 13); p = ease((t - 0.8 - n * 0.02) / 0.3); x, y = 165 + cc * 60, 960 + r * 60
        d.rectangle([x, y, x + 44, y + 44], outline=BR(), width=2)
        if p > 0 and n % 9 == 0: d.rectangle([x + 4, y + 4, x + 40, y + 40], fill=BR(255 * p))
def lombadas(t, d, c):  # prateleira de livros sem guia + «?»
    for r in range(3):
        y = 640 + r * 250; d.line([120, y + 190, 960, y + 190], fill=BR(), width=2)
        for k in range(14):
            n = r * 14 + k; p = ease((t - 0.05 * n) / 0.4); hh = 110 + (n * 37) % 70; x = 130 + k * 59
            d.rectangle([x, y + 190 - hh * p, x + 44, y + 190], outline=BR(255 * p), width=2)
            d.line([x + 10, y + 190 - hh * p + 14, x + 34, y + 190 - hh * p + 14], fill=BR(160 * p), width=2)
    q = ease((t - 1.6) / 0.5) * (0.6 + 0.4 * math.sin(t * 6)); d.text((W / 2, 520), "?", font=fb, fill=BR(255 * q), anchor="mm")
def linha(t, d, c):  # linha do tempo que se conecta
    pts = [(120 + i * 168, 960 + (80 if i % 2 else -80)) for i in range(6)]
    prog = ease(t / 3.0) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        seg = max(0, min(1, prog - i)); a, b = pts[i], pts[i + 1]
        d.line([a, (a[0] + (b[0] - a[0]) * seg, a[1] + (b[1] - a[1]) * seg)], fill=BR(), width=3)
    for i, (x, y) in enumerate(pts):
        q = ease(prog - i + 1); d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=BR(255 * q), width=3)
        card(d, x - 38, y - 170 if i % 2 == 0 else y + 60, 76, 100, 255 * q, False)
        for l in range(3): d.line([x - 26, (y - 150 if i % 2 == 0 else y + 80) + l * 20, x + 26, (y - 150 if i % 2 == 0 else y + 80) + l * 20], fill=BR(170 * q), width=2)
def checklist(t, d, c):
    for r in range(9):
        q = ease((t - 0.12 * r) / 0.4); y = 600 + r * 105; d.rounded_rectangle([200, y, 280, y + 70], 10, outline=BR(255 * q), width=3)
        d.line([310, y + 35, 840, y + 35], fill=BR(150 * q), width=3)
        k = ease((t - 0.9 - r * 0.28) / 0.3)
        if k > 0: d.line([212, y + 36, 236, y + 58, 270, y + 14], fill=BR(255 * k), width=6)
        if k > 0: d.line([310, y + 35, 310 + 530 * k, y + 35], fill=BR(255), width=4)
CEN = dict(desordem=desordem, pagina=pagina, grade=grade, lombadas=lombadas, linha=linha, checklist=checklist)
tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.realpath(saida))); n = 0
for c in spec["cenas"]:
    pal = c["frase"].split(); dur = c["dur"]
    for fr in range(int(dur * FPS)):
        t = fr / FPS; im = Image.new("RGB", (W, H), (0, 0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.text((W / 2, 200), c["titulo"], font=ft, fill=BR(), anchor="mm")
        CEN[c["tipo"]](t, d, c)
        k = min(len(pal), int(t / max(0.1, dur - 0.5) * len(pal)) + 1)
        d.text((W / 2, 1640), pal[k - 1], font=fs, fill=BR(), anchor="mm")
        im.paste(ov, (0, 0), ov); im.save("%s/f%05d.png" % (tmp, n)); n += 1
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", tmp + "/f%05d.png", "-vf", "fps=30", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", saida], check=True)
for x in glob.glob(tmp + "/*.png"): os.remove(x)
os.rmdir(tmp); print(n, "frames ->", saida)
