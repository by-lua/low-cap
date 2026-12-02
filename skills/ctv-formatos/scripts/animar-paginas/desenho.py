#!/usr/bin/env python3
"""desenho.py — peças de desenho em 4:5 (1080x1350): selo (pílula de preço), botão CTA com cursor, título, faixa e barra. Biblioteca importada por animar-paginas.py; os textos vêm de quem chama (nada fixo de idioma/oferta aqui)."""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
FONT = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

GREEN = (44, 170, 56)
RED = (214, 24, 24)
YELLOW = (250, 214, 40)
MAROON = (107, 31, 42)
CREAM = (245, 230, 200)


def fit_font(text, max_w, start=80, min_size=18):
    size = start
    while size > min_size:
        f = ImageFont.truetype(FONT, size)
        if f.getbbox(text)[2] <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(FONT, min_size)


def pill(draw, x, y, w, h, fill, text, font, txt_fill=(255, 255, 255),
         border=(255, 255, 255), bw=7):
    r = h // 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill,
                           outline=border, width=bw)
    bb = draw.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    draw.text((x + (w - tw) / 2 - bb[0], y + (h - th) / 2 - bb[1]),
              text, font=font, fill=txt_fill)


def selo(img, text, x=None, y=42, right=False):
    d = ImageDraw.Draw(img)
    f = fit_font(text, 520, start=52)
    bb = d.textbbox((0, 0), text, font=f)
    tw = bb[2] - bb[0]
    w = tw + 76
    h = 78
    if right:
        x = W - 36 - w
    elif x is None:
        x = 44
    pill(d, x, y, w, h, GREEN, text, f)
    return img


def cursor(d, cx, cy, scale=1.0):
    r = int(40 * scale)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=4)
    pts = [(-9, -22), (-9, 14), (-2, 7), (3, 19), (9, 16), (4, 4), (13, 4)]
    poly = [(cx + px * scale, cy + py * scale) for px, py in pts]
    d.polygon(poly, fill=(255, 255, 255), outline=(0, 0, 0))
    d.line(poly + [poly[0]], fill=(0, 0, 0), width=max(2, int(3 * scale)))


def botao(img, text, y=1196, w=870, h=102, arrow=True):
    d = ImageDraw.Draw(img)
    x = (W - w) // 2
    f = fit_font(text, w - (150 if arrow else 60), start=54)
    r = h // 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=RED,
                        outline=(255, 255, 255), width=7)
    bb = d.textbbox((0, 0), text, font=f)
    tw = bb[2] - bb[0]
    tx = x + (w - tw) / 2 - bb[0] - (35 if arrow else 0)
    d.text((tx, y + (h - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f,
           fill=(255, 255, 255))
    if arrow:
        cursor(d, x + w - 78, y + h / 2)
    return img


def titulo(img, text, y=1098, max_w=1020):
    d = ImageDraw.Draw(img)
    f = fit_font(text, max_w, start=84)
    bb = d.textbbox((0, 0), text, font=f)
    tw = bb[2] - bb[0]
    d.text(((W - tw) / 2 - bb[0], y - bb[1]), text, font=f, fill=(255, 255, 255),
           stroke_width=9, stroke_fill=(0, 0, 0))
    return img


def faixa(img, text, y=36, x=30, w=1020, h=88):
    d = ImageDraw.Draw(img)
    f = fit_font(text, w - 50, start=50)
    d.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=YELLOW,
                        outline=(0, 0, 0), width=7)
    bb = d.textbbox((0, 0), text, font=f)
    tw = bb[2] - bb[0]
    d.text((x + (w - tw) / 2 - bb[0], y + (h - (bb[3] - bb[1])) / 2 - bb[1]),
           text, font=f, fill=(0, 0, 0))
    return img


def barra_top(img, linhas, y=90, max_w=930):
    d = ImageDraw.Draw(img)
    fs = [fit_font(t, max_w - 60, start=46) for t in linhas]
    bbs = [d.textbbox((0, 0), t, font=f) for t, f in zip(linhas, fs)]
    hh = sum(b[3] - b[1] for b in bbs) + 46 + 12 * (len(linhas) - 1)
    ww = max(b[2] - b[0] for b in bbs) + 72
    x0 = (W - ww) / 2
    d.rounded_rectangle([x0, y, x0 + ww, y + hh], radius=22, fill=MAROON)
    cy = y + 23
    for t, f, b in zip(linhas, fs, bbs):
        d.text(((W - (b[2] - b[0])) / 2 - b[0], cy - b[1]), t, font=f, fill=CREAM)
        cy += (b[3] - b[1]) + 12
    return img


