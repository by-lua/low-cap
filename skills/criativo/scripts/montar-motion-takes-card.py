#!/usr/bin/env python3
"""Monta [gancho opcional] → motion preto → takes do material (legenda amarela karaokê) → cena final em motion com CTA.
Uso: montar-motion-takes-card.py <config.json> <pasta-trabalho> <saida.mp4>
config.json = {"voz_id":"...", "gancho":"caminho.mp4|null", "motion":[{"tipo":"..","titulo":"..","frase":"..","fala":"texto falado","legenda_numero":"..","numero":"73"}, ...],
 "motion_pronto":"motion-final.mp4" (MOTION RICO: render do `motion-kit`/Remotion com voz própria; entra entre o gancho e os takes; usar com "motion": []), "nomes_produto":["Nome do produto"] (trava: nenhuma fala de motion pode nomear o produto; nomeou = o material entra), "takes":[{"arquivo":"caminho.mp4","ss":0}, ...] (cada take dura (soma das falas + gaps)/n: não pode passar da duração do take), "motion":[] = criativo só de takes com narração, "falas_takes":["linha 1","linha 2"], "card":"caminho-card.mp4"}
Precisa de ELEVENLABS_API_KEY no ambiente. Caminhos por argumento/config; nada fixo da oferta aqui."""
import sys, os, json, subprocess, re, urllib.request, uuid
cfg = json.load(open(sys.argv[1], encoding="utf8")); W = os.path.realpath(sys.argv[2]); out = os.path.realpath(sys.argv[3]); os.makedirs(W, exist_ok=True)
# TRAVA DA CASA (09/12/2026): quando a fala NOMEIA o produto, o motion acaba e entra o MATERIAL real (takes). "nomes_produto" no config = nomes que não podem aparecer na fala de uma cena de motion.
for _n in cfg.get("nomes_produto", []):
    for _i, _c in enumerate(cfg["motion"]):
        if _n.lower() in _c["fala"].lower(): sys.exit("ERRO: a cena %d do motion nomeia o produto («%s»). Regra da casa: ao nomear o produto o motion acaba e entra o MATERIAL; mova esta fala para falas_takes." % (_i + 1, _n))
HERE = os.path.dirname(os.path.realpath(__file__)); key = os.environ["ELEVENLABS_API_KEY"]
def R(*a): subprocess.run(list(a), check=True, capture_output=True)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
def tts(txt, o):
    body = json.dumps({"text": txt, "model_id": "eleven_v4_turbo", "language_code": "es", "voice_settings": {"stability": 0.5, "similarity_boost": 0.85}}).encode()
    r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128" % cfg["voz_id"], data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    open(o + ".mp3", "wb").write(urllib.request.urlopen(r, timeout=180).read())
    R("ffmpeg", "-y", "-i", o + ".mp3", "-af", "atempo=1.1,aresample=44100,loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100", o + ".wav"); return dur(o + ".wav")
# 1) vozes
dm = [tts(c["fala"], W + "/m%d" % i) for i, c in enumerate(cfg["motion"])]
dt = [tts(t, W + "/t%d" % i) for i, t in enumerate(cfg["falas_takes"])]
# 2) motion com durações da voz
cenas = []
for c, d in zip(cfg["motion"], dm): x = dict(c); x["dur"] = round(d + 0.6, 2); cenas.append(x)
json.dump({"cenas": cenas}, open(W + "/spec.json", "w"), ensure_ascii=False)
if cenas and not cfg.get("motion_legado"):
    sys.exit("motion em linha (motion-preto.py) está APOSENTADO (regra de 09/12/2026). Use o motion-kit (Remotion): \"motion\": [] + \"motion_pronto\": \"<motion-final.mp4>\". Ver references/MOTION-KIT-REMOTION.md")
if cenas:  # sem motion (criativo só de takes com narração): "motion": [] no config
    subprocess.run(["python3", HERE + "/motion-preto.py", W + "/spec.json", W + "/motion.mp4"], check=True)
dmot = dur(W + "/motion.mp4") if cenas else 0.0
# 3) takes cobrindo as falas do corpo
dtk = sum(dt) + 0.4 * len(dt) + 0.4; n = len(cfg["takes"]); each = dtk / n
for i, t in enumerate(cfg["takes"]):
    R("ffmpeg", "-y", "-ss", str(t.get("ss", 0)), "-t", "%.3f" % each, "-i", t["arquivo"], "-vf", "scale=1080:1920,fps=30,setsar=1", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", W + "/tk%d.mp4" % i)
open(W + "/tk.txt", "w").write("".join("file 'tk%d.mp4'\n" % i for i in range(n)))
R("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", W + "/tk.txt", "-c", "copy", W + "/takes.mp4")
# 4) áudio: falas do motion no começo de cada cena, falas do corpo nos takes
ins, pos, start = [], [], 0.0
for i, c in enumerate(cenas): ins.append(W + "/m%d.wav" % i); pos.append(start + 0.25); start += c["dur"]
tp = dmot + 0.3
for i, d in enumerate(dt): ins.append(W + "/t%d.wav" % i); pos.append(tp); tp += d + 0.4
total = dmot + dtk
fil = "".join("[%d]adelay=%d|%d[a%d];" % (i, int(p * 1000), int(p * 1000), i) for i, p in enumerate(pos))
fil += "".join("[a%d]" % i for i in range(len(ins))) + "amix=inputs=%d:normalize=0,apad=whole_dur=%.2f[o]" % (len(ins), total)
args = ["ffmpeg", "-y"]
for p in ins: args += ["-i", p]
R(*args, "-filter_complex", fil, "-map", "[o]", "-t", "%.2f" % total, "-ar", "44100", W + "/audio.wav")
if cenas: R("ffmpeg", "-y", "-i", W + "/motion.mp4", "-i", W + "/takes.mp4", "-filter_complex", "[0:v]fps=30,setsar=1[a];[1:v]fps=30,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]", "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", W + "/video.mp4")
else: R("ffmpeg", "-y", "-i", W + "/takes.mp4", "-vf", "fps=30,setsar=1", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", W + "/video.mp4")
# 5) legenda amarela karaokê só nos takes (ASS) via scribe
R("ffmpeg", "-y", "-i", W + "/audio.wav", "-ac", "1", "-ar", "44100", W + "/audio.mp3")
bd = uuid.uuid4().hex; corpo = b""
for k, v in {"model_id": "scribe_v1", "language_code": "spa", "timestamps_granularity": "word"}.items(): corpo += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (bd, k, v)).encode()
corpo += ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"audio.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n" % bd).encode() + open(W + "/audio.mp3", "rb").read() + ("\r\n--%s--\r\n" % bd).encode()
r = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=corpo, headers={"xi-api-key": key, "Content-Type": "multipart/form-data; boundary=" + bd})
open(W + "/scribe.json", "wb").write(urllib.request.urlopen(r, timeout=180).read())
subprocess.run(["python3", "-I", HERE + "/legenda-karaoke-ass.py", W + "/scribe.json", W + "/leg.ass", "%.2f" % max(0.0, dmot - 0.1), "%.2f" % (total + 1), "1344"], check=True)
t = open(W + "/leg.ass", encoding="utf8").read().replace("Montserrat Black", "DejaVu Sans"); open(W + "/leg.ass", "w", encoding="utf8").write(t)
R("ffmpeg", "-y", "-i", W + "/video.mp4", "-i", W + "/audio.wav", "-vf", "ass=" + W + "/leg.ass", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-t", "%.2f" % total, W + "/corpo.mp4")
# 6) [gancho] + corpo + card final em motion
partes = ([cfg["gancho"]] if cfg.get("gancho") else []) + ([cfg["motion_pronto"]] if cfg.get("motion_pronto") else []) + [W + "/corpo.mp4", cfg["card"]]
args = ["ffmpeg", "-y"]
for p in partes: args += ["-i", p]
fc = "".join("[%d:v]fps=30,scale=1080:1920,setsar=1[v%d];[%d:a]aresample=44100,aformat=channel_layouts=mono[a%d];" % (i, i, i, i) for i in range(len(partes)))
fc += "".join("[v%d][a%d]" % (i, i) for i in range(len(partes))) + "concat=n=%d:v=1:a=1[v][a]" % len(partes)
R(*args, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", out)
print("pronto", out, round(dur(out), 1), "s")
