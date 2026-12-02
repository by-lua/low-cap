#!/usr/bin/env python3
"""Recria a base 9:16 de uma imagem animada (receita § 9 de criativo/references/IMAGEM-ANIMADA-RECEITA.md).
uso: recolar-9x16.py <arte-4x5-1080x1350.png> <gpt-estendida.png> <saida-1080x1920.png>
O GPT estende a arte 4:5 para 9:16; este script escala a extensão para 1080x1920 e RECOLA a arte original 4:5
no centro (y 285-1635) com borda suave de ~24 px, para texto, páginas e material ficarem idênticos ao aprovado."""
import sys
from PIL import Image, ImageFilter
arte, ext, saida = sys.argv[1:4]
g = Image.open(ext).convert("RGB")
r = g.width / g.height
if abs(r - 9 / 16) > 0.01:
    sys.exit(f"FAIL extensão não é 9:16 ({g.width}x{g.height})")
g = g.resize((1080, 1920), Image.LANCZOS)
o = Image.open(arte).convert("RGB")
if o.size != (1080, 1350):
    sys.exit(f"FAIL arte deve ser 1080x1350, veio {o.size}")
m = Image.new("L", (1080, 1350), 0)
m.paste(255, (0, 24, 1080, 1350 - 24))
m = m.filter(ImageFilter.GaussianBlur(10))
g.paste(o, (0, 285), m)
g.save(saida)
print("OK", saida, g.size)
