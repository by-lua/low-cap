#!/usr/bin/env python3
"""Casa cada clipe 1080p baixado (<pasta>/1080/<id-da-mídia>.mp4, de flow-dl-1080.cjs) com o clipe local de 720p (<pasta>/<nome>-flow-vN.mp4) pela imagem (quadros em 3 instantes)
e grava <nome>-flow-vN-1080.mp4 (cópia) ao lado. Uso: flow-casar-1080.py <pasta-dos-clipes>"""
import glob, os, subprocess, shutil
import numpy as np
import sys
D = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
def frames(f, ts=(0.5, 2.0, 3.5)):
    out = []
    for t in ts:
        r = subprocess.run(['ffmpeg', '-v', 'quiet', '-ss', str(t), '-i', f, '-frames:v', '1', '-vf', 'scale=48:86', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True)
        if len(r.stdout) == 48 * 86: out.append(np.frombuffer(r.stdout, dtype=np.uint8).astype(float))
    return np.concatenate(out) if out else None
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
loc = {f: (frames(f), dur(f)) for f in sorted(glob.glob(f'{D}/*-flow-v[0-9].mp4'))}
cand = {}  # clipe local -> (score, arquivo 1080)
for g in sorted(glob.glob(f'{D}/1080*/*.mp4')):
    fg, dg = frames(g), dur(g)
    if fg is None: continue
    best = sorted(((np.mean(np.abs(fg - fl)) + 6 * abs(dg - dl), f) for f, (fl, dl) in loc.items() if fl is not None and len(fl) == len(fg)))[:2]
    if not best: continue
    s, f = best[0]; s2 = best[1][0] if len(best) > 1 else 999
    ok = s < 20 or (s < 35 and s2 > 2.2 * s)
    print(('OK  ' if ok else '??  ') + os.path.basename(g)[:8], '→', os.path.basename(f), f'(score {s:.1f}; 2º {s2:.1f})')
    if ok and (f not in cand or s < cand[f][0]): cand[f] = (s, g)
def nivel(f):
    import re
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', f, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True)
    m = re.findall(r'mean_volume: (-?[\d.]+)', r.stderr)
    return float(m[-1]) if m else None
for f, (s, g) in cand.items():
    a, b = nivel(f), nivel(g)  # o 1080p tem de ter o MESMO áudio do rascunho (já baixou-se clipe errado de outra aba)
    if a is not None and b is not None and abs(a - b) > 1.5:
        print('RECUSADO (áudio difere)', os.path.basename(f), f'{a} dB × {b} dB'); continue
    shutil.copy(g, f.replace('.mp4', '-1080.mp4')); print('gravado', os.path.basename(f).replace('.mp4', '-1080.mp4'))
