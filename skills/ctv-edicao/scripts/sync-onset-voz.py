#!/usr/bin/env python3
"""sync-onset-voz.py <clipe-original.mp4> <audio-convertido.(mp3|wav|mp4)>  ->  imprime o deslocamento em segundos (positivo = atrasar o convertido).
Por quê (22/11/2026): o «Modificador de Voz» do KikiVoice devolve o áudio SEM o silêncio do começo. No clipe do Flow a pessoa sorri ~0,9–1,2 s antes de falar,
então a voz trocada entrava 0,14–0,48 s cedo (CTV 41: 0,94 s na boca × 0,46 s na voz). Aqui medimos, SEM API, o 1º instante em que a energia (janela de 20 ms)
passa de 25 % do pico, nos dois áudios; o deslocamento = onset_original − onset_convertido. Requer numpy: rode com o python do venv do legenda-karaoke
(~/Developer/legenda-karaoke/.venv/bin/python), o python do sistema não tem numpy."""
import subprocess, sys
import numpy as np
def pcm(f):
    r = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(float)
def onset(f, frac=0.25):
    x = pcm(f); h = 320; n = len(x) // h
    e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(axis=1)); e = np.convolve(e, np.ones(3) / 3, mode='same')
    thr = frac * np.percentile(e, 98)
    for i in range(n - 3):
        if e[i:i + 3].min() > thr: return i * 0.02
    return 0.0
if __name__ == '__main__':
    print(f'{onset(sys.argv[1]) - onset(sys.argv[2]):.3f}')
