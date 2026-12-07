#!/usr/bin/env python3
"""Card CTA mudo 5 s (fundo preto, kit Completo ES, 'Haz clic abajo', seta vermelha). Uso: card-cta.py <kit.webp> <saida.mp4> [texto do CTA, padrão «Haz clic abajo»; PT: «Clica em baixo»]. Em movimento: zoom lento no kit + seta que pulsa."""
import sys, subprocess, math, glob
from PIL import Image, ImageDraw, ImageFont
kit, out = sys.argv[1], sys.argv[2]
W, H, FPS, SEG = 1080, 1920, 30, 5
fn = (glob.glob("/usr/share/fonts/**/DejaVuSerif-Bold.ttf", recursive=True) or glob.glob("/usr/share/fonts/**/*Serif*Bold*.ttf", recursive=True))[0]
f = ImageFont.truetype(fn, 74); k0 = Image.open(kit).convert("RGBA")
p = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","%dx%d" % (W, H),"-r",str(FPS),"-i","-","-pix_fmt","yuv420p","-c:v","libx264","-crf","16",out], stdin=subprocess.PIPE)
for i in range(FPS * SEG):
    t = i / FPS; z = 1 + 0.045 * t / SEG
    w = int(900 * z); k = k0.resize((w, int(w * k0.height / k0.width)), Image.LANCZOS)
    im = Image.new("RGB", (W, H), "black"); im.paste(k, ((W - w) // 2, 300 - (k.height - int(900 * k0.height / k0.width)) // 2), k)
    d = ImageDraw.Draw(im); txt = sys.argv[3] if len(sys.argv) > 3 else "Haz clic abajo"; tw = d.textlength(txt, font=f)
    d.text(((W - tw) / 2, 1480), txt, font=f, fill="white")
    by = 1640 + 14 * math.sin(2 * math.pi * t / 0.9)  # seta pulsa
    d.polygon([(W/2-70, by), (W/2+70, by), (W/2+70, by+60), (W/2+120, by+60), (W/2, by+170), (W/2-120, by+60), (W/2-70, by+60)], fill=(225, 30, 30))
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print(out)
