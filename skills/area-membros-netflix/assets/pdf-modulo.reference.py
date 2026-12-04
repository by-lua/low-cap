#!/usr/bin/env python3
"""PDF de um módulo na hora, a partir do modules.json (mesma lista de páginas do leitor). Uso: pdf-modulo.py <site/painel> <id> <norte|sur> <saida.pdf>"""
import sys,json
from PIL import Image
P,mid,ed,out=sys.argv[1:5]
m=next(x for x in json.load(open(P+"/modules.json")) if x["id"]==mid)
pg=m["pages"][ed] if isinstance(m["pages"],dict) else m["pages"]
ims=[Image.open(P+"/"+p).convert("RGB") for p in pg]
ims[0].save(out,"PDF",resolution=150,save_all=True,append_images=ims[1:])
