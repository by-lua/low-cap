#!/usr/bin/env python3
"""Legenda karaokê da casa em ASS (para quando não dá render Remotion): frase inteira branca PARADA, só a palavra ativa muda para AMARELO (#FFD400),
contorno preto grosso, caixa alta, Montserrat Black (cai para DejaVu Sans Bold). Posição padrão = 70% da altura (y=1344 em 1080x1920); tela dividida = y=960.
Uso: legenda-karaoke-ass.py <scribe.json> <saida.ass> <inicio_s> <fim_s> <y> [<inicio2> <fim2> <y2> ...]   (trechos com y diferente)
scribe.json = resposta do ElevenLabs scribe_v1 com timestamps_granularity=word. Caminhos por argumento."""
import json, re, sys
sc, out = sys.argv[1], sys.argv[2]
trechos = [(float(sys.argv[i]), float(sys.argv[i + 1]), int(sys.argv[i + 2])) for i in range(3, len(sys.argv) - 2, 3)]
W = [x for x in json.load(open(sc, encoding="utf8"))["words"] if x["type"] == "word"]
def ts(t): return "%d:%02d:%05.2f" % (t // 3600, t % 3600 // 60, t % 60)
ev = []  # (inicio, fim, y, texto)
for t0, t1, y in trechos:
    ws = [x for x in W if t0 <= x["start"] < t1]
    frases, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= 4 or re.search(r"[.,;:!?]$", w["text"]): frases.append(cur); cur = []
    if cur: frases.append(cur)
    for f in frases:
        txt = [re.sub(r"[,.¡!¿?\"«»]", "", w["text"]).upper() for w in f]
        for i, w in enumerate(f):
            st = w["start"]; en = f[i + 1]["start"] if i + 1 < len(f) else w["end"] + 0.2
            linha = " ".join(("{\\c&H00D4FF&}%s{\\c&HFFFFFF&}" % x) if j == i else x for j, x in enumerate(txt))
            ev.append([st, en, y, linha])
ev.sort(key=lambda e: e[0])
for i in range(len(ev) - 1): ev[i][1] = min(ev[i][1], ev[i + 1][0])  # nunca duas legendas ao mesmo tempo
ev = ["Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\an5\\pos(540,%d)}%s" % (ts(s), ts(e), y, l) for s, e, y, l in ev]
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Montserrat Black,60,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0.5,0,1,5,3,5,50,50,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
open(out, "w", encoding="utf8").write(hdr + "\n".join(ev) + "\n"); print(len(ev), "eventos")
