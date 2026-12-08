#!/usr/bin/env python3
"""Cena FINAL em motion preto com CTA (fecho do padrão preto): fundo preto liso, 3 páginas do material entram empilhadas/em leque com zoom lento,
texto branco «<linha>», botão branco arredondado «<botão>» e setas «⌄» pulsando. 5 s, 1080x1920, mudo.
Uso: card-cta-motion.py <saida.mp4> "<linha>" "<botão>" <pag-fundo-esq.jpg> <pag-fundo-dir.jpg> <pag-frente.jpg>
(ex.: «73 mapas visuales de la nicho» / «Saber más»). Caminhos por argumento; o texto vem da oferta, nada fixo aqui."""
import sys, subprocess, math, glob
from PIL import Image, ImageDraw, ImageFont
out, linha, botao, pe, pd, pf = sys.argv[1:7]
W, H, FPS, SEG = 1080, 1920, 30, 5
def fonte(pad, tam):
    c = [f for p in pad for f in glob.glob(p, recursive=True)]
    return ImageFont.truetype(c[0], tam)
fl = fonte(["/usr/share/fonts/**/LiberationSans-Regular.ttf", "/usr/share/fonts/**/DejaVuSans.ttf"], 44)
fb = fonte(["/usr/share/fonts/**/LiberationSans-Bold.ttf", "/usr/share/fonts/**/DejaVuSans-Bold.ttf"], 46)
def pagina(f, w):
    im = Image.open(f).convert("RGBA"); r = w / im.width
    return im.resize((w, int(im.height * r)), Image.LANCZOS)
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-f", "lavfi", "-t", str(SEG), "-i", "anullsrc=r=44100:cl=mono", "-shortest",
                     "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", out], stdin=subprocess.PIPE)
for i in range(FPS * SEG):
    t = i / FPS; z = 1 + 0.045 * t / SEG
    im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    cy = 830
    # leque: páginas de trás entram deslizando para os lados, a da frente sobe com zoom
    for f, dx, ang, delay in ((pe, -250, 7, 0.1), (pd, 250, -7, 0.25)):
        e = ease((t - delay) / 0.9); pg = pagina(f, int(620 * z)).rotate(ang * e, expand=True, resample=Image.BICUBIC)
        pg.putalpha(pg.getchannel("A").point(lambda v: int(v * 0.75 * e)))
        im.paste(pg, (int(W / 2 + dx * e - pg.width / 2), int(cy - pg.height / 2)), pg)
    e = ease(t / 0.8); pg = pagina(pf, int(780 * z)); pg.putalpha(pg.getchannel("A").point(lambda v: int(v * e)))
    im.paste(pg, (int(W / 2 - pg.width / 2), int(cy + (1 - e) * 120 - pg.height / 2)), pg)
    d = ImageDraw.Draw(im); ea = ease((t - 0.6) / 0.6); c = int(255 * ea)
    d.text((W / 2, 1290), linha, font=fl, fill=(c, c, c), anchor="mm")
    bw, bh = 400, 96; x0, y0 = W / 2 - bw / 2, 1370
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 48, fill=(c, c, c)); d.text((W / 2, y0 + bh / 2), botao, font=fb, fill=(0, 0, 0), anchor="mm")
    bob = 14 * math.sin(t * 5)
    for k in range(3):
        yy = 1560 + k * 38 + bob; a = int(c * (0.45 + 0.55 * (k + 1) / 3))
        d.line([(W / 2 - 34, yy), (W / 2, yy + 26), (W / 2 + 34, yy)], fill=(a, a, a), width=7, joint="curve")
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("card motion ->", out)
