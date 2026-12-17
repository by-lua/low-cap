#!/usr/bin/env python3
"""Troca o fundo PRETO (ou transparente achatado em preto) da capa de bump/bônus por creme.
Uso: fundo-creme-bump.py <entrada> <saida.webp> [R,G,B]   (padrão creme 251,244,232; saída 800x800 WebP)
Só PIL (sem numpy). O preto é achado por preenchimento a partir das bordas, então o livro escuro não é tocado."""
import sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
bg = tuple(int(v) for v in sys.argv[3].split(",")) if len(sys.argv) > 3 else (251, 244, 232)
im = Image.open(src).convert("RGB"); r, g, b = im.split()
mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
m = mx.point(lambda v: 255 if v < 48 else 0); W, H = m.size
for x in range(0, W, 20):
    for y in (0, H - 1):
        if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
for y in range(0, H, 20):
    for x in (0, W - 1):
        if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
bgm = m.point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
Image.composite(Image.new("RGB", im.size, bg), im, bgm).resize((800, 800), Image.LANCZOS).save(dst, "WEBP", quality=84, method=6)
print("ok", dst)
