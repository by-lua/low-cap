#!/usr/bin/env python3
"""Acha páginas-imagem com faixa branca na borda (gerador deixou margem/banda). Uso: varrer-faixa-branca.py <pasta> [...]
Saída: arquivos em que alguma borda (1/30 da largura) tem >90% de pixels quase brancos. Vazio = ok."""
import sys,os
from PIL import Image
def branco(im,box):
    px=list(im.crop(box).convert("L").getdata()); return sum(1 for p in px if p>240)/len(px)
ruim=[]
for d in sys.argv[1:]:
    for f in sorted(os.listdir(d)):
        if not f.lower().endswith((".png",".jpg",".webp")): continue
        im=Image.open(os.path.join(d,f)); w,h=im.size; e=max(w//30,20)
        v=[branco(im,(0,0,e,h)),branco(im,(w-e,0,w,h)),branco(im,(0,0,w,e)),branco(im,(0,h-e,w,h))]
        if max(v)>0.9: ruim.append((f,[round(x,2) for x in v]))
print("faixa branca:",ruim if ruim else "nenhuma")
