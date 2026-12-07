#!/usr/bin/env python3
"""Corta um áudio único (uma frase por linha de texto) em N wavs pelo silêncio, sem ASR. Alternativa ao kiki-cortar.py quando o alinhamento falha
(números por extenso lidos como dígitos, «sabbats» ouvido como «sábados»).
Uso: cortar-por-silencio.py <completo.mp3> <N-frases> <pasta-saida> [prefixo=l]   -> <pasta>/<prefixo>1.wav ... N (mono 24 kHz)
Pega as N-1 maiores pausas (silencedetect) e corta no meio de cada uma. Confira os tempos impressos: pausa de respiração dentro de frase pode enganar."""
import re, subprocess, sys, os
mp3, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]; pre = sys.argv[4] if len(sys.argv) > 4 else "l"
r = subprocess.run(["ffmpeg", "-i", mp3, "-af", "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout)
pausas = [(f - i, i, f) for i, f in zip(ini, fim) if i > 0.3 and f < dur - 0.2]
top = sorted(sorted(pausas, reverse=True)[:n - 1], key=lambda x: x[1])
if len(top) < n - 1: sys.exit("ERRO: achei %d pausas, preciso de %d" % (len(top), n - 1))
cortes = [0.0] + [(i + f) / 2 for _, i, f in top] + [dur]
print("pausas:", [(round(d, 2), round(i, 2)) for d, i, _ in top], "cortes:", [round(c, 2) for c in cortes])
os.makedirs(out, exist_ok=True)
for k in range(n):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % cortes[k], "-to", "%.3f" % cortes[k + 1], "-i", mp3, "-ac", "1", "-ar", "24000", os.path.join(out, "%s%d.wav" % (pre, k + 1))], check=True)
    print("%s%d: %.2f s" % (pre, k + 1, cortes[k + 1] - cortes[k]))
