#!/usr/bin/env python3
"""Mede quantos segundos cada take ficou na tela nas montagens existentes de uma oferta (para decidir a duração do clipe no KIE).
Uso: medir-uso-takes.py <pasta-dos-criativos>   (procura CTV-*/intermediarios/spec.json + corpo.mp4)
spec.json = {"linhas":[{"tts":...}], "cenas":[{"a":"takeN","ate":[indice-da-linha, fracao]}]}; o tempo de cada cena e proporcional ao
numero de caracteres das linhas dentro da duracao do corpo.mp4 (aproximacao boa; o exato esta no words-vo.json).
Saida: take | usos | min / media / max de segundos na tela.  Caminho entra por argumento (pasta com espaco ok)."""
import sys, json, glob, os, subprocess, collections
uso = collections.defaultdict(list)
for f in glob.glob(os.path.join(sys.argv[1], "CTV-*", "intermediarios", "spec.json")):
    d = os.path.dirname(f)
    try:
        s = json.load(open(f)); dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(d, "corpo.mp4")], capture_output=True, text=True).stdout)
    except Exception: continue
    ls = [len(l["tts"]) for l in s["linhas"]]; tot = sum(ls); cum = [0]
    for x in ls: cum.append(cum[-1] + x)
    t0 = 0
    for c in s["cenas"]:
        a = c.get("ate")
        if not (isinstance(a, list) and len(a) == 2): continue
        t1 = (cum[int(a[0])] + ls[int(a[0])] * a[1]) / tot * dur
        if str(c["a"]).startswith("take"): uso[c["a"]].append(round(t1 - t0, 1))
        t0 = t1
for k in sorted(uso, key=lambda x: int(x[4:]) if x[4:].isdigit() else 99):
    v = uso[k]; print(k, len(v), min(v), round(sum(v) / len(v), 1), max(v))
