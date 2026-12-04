#!/usr/bin/env python3
"""Tira o fundo magenta (255,0,255) de uma arte. Uso: recortar-magenta.py <entrada.png> <saida.png|webp>"""
import sys
from PIL import Image
src,dst=sys.argv[1:3]
im=Image.open(src).convert("RGB"); w,h=im.size; px=im.load()
out=Image.new("RGBA",(w,h)); o=out.load()
for y in range(h):
    for x in range(w):
        r,g,b=px[x,y]; m=min(r,b)-g
        a=1.0 if m<=110 else (0.0 if m>=200 else (200-m)/90)
        if a<1.0:
            lim=g+90; r=min(r,lim); b=min(b,lim)
        o[x,y]=(r,g,b,int(round(a*255)))
out.save(dst)
