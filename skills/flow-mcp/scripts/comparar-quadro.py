#!/usr/bin/env python3
"""Compara o 1º quadro de um clipe com a imagem inicial (diferença média 0-255 em miniatura 24x42, cinza + cor).
Uso: python3 -I comparar-quadro.py <clipe.mp4> <imagem.jpg>  ->  imprime o número; sai 0 se <= LIMITE (padrão 28), 3 se acima.
Serve de trava contra clipe gerado com a referência errada (ex.: pessoa/suéter de outra peça)."""
import subprocess, sys
LIMITE = float(sys.argv[3]) if len(sys.argv) > 3 else 28.0
def mini(args):
    return subprocess.run(['ffmpeg', '-v', 'error', *args, '-frames:v', '1', '-vf', 'scale=24:42:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                          capture_output=True, check=True).stdout
a = mini(['-ss', '0.2', '-i', sys.argv[1]]); b = mini(['-i', sys.argv[2]])
d = sum(abs(x - y) for x, y in zip(a, b)) / len(a)
print(f'{d:.1f}')
sys.exit(0 if d <= LIMITE else 3)
