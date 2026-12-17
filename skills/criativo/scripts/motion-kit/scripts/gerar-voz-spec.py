#!/usr/bin/env python3
"""Gera a narração de cada cena do spec.json com tempo REAL de cada palavra (ElevenLabs with-timestamps).
Uso: gerar-voz-spec.py <pasta-do-projeto>        (lê <pasta>/public/spec.json; grava public/audio/<id>.mp3, <id>.json e dur.json)
spec.json: {"voz_id":"...","modelo":"eleven_v4_turbo","lang":"es","cenas":[{"id","fala",...}]}
ELEVEN_SO=c2,c3 regera só essas cenas (economiza caracteres). Chave: ELEVENLABS_API_KEY em <COFRE-DE-CREDENCIAIS> (nunca imprimir)."""
import base64, json, os, subprocess, sys, urllib.request
proj = os.path.realpath(sys.argv[1]); pub = os.path.join(proj, "public")
spec = json.load(open(os.path.join(pub, "spec.json"), encoding="utf-8"))
key = None
for l in open(os.path.expanduser("<COFRE-DE-CREDENCIAIS>")):
    if l.startswith("ELEVENLABS_API_KEY="): key = l.split("=", 1)[1].strip().strip("\"'")
out = os.path.join(pub, "audio"); os.makedirs(out, exist_ok=True)
dpath = os.path.join(out, "dur.json"); dur = json.load(open(dpath)) if os.path.exists(dpath) else {}
so = [x for x in os.environ.get("ELEVEN_SO", "").split(",") if x]
tot = 0
for c in spec["cenas"]:
    if so and c["id"] not in so: continue
    if not c.get("fala"): continue
    body = json.dumps({"text": c["fala"], "model_id": spec.get("modelo", "eleven_v4_turbo"), "language_code": spec.get("lang", "es"), "voice_settings": {"stability": 0.5, "similarity_boost": 0.85}}).encode()
    r = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_128" % spec["voz_id"], data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=180))
    open(os.path.join(out, c["id"] + ".mp3"), "wb").write(base64.b64decode(d["audio_base64"]))
    al = d["alignment"]; ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, a0, a1 = [], "", None, None
    for i, x in enumerate(ch):
        if x.isspace():
            if cur: words.append({"w": cur, "from": round(a0, 3), "to": round(a1, 3)}); cur, a0 = "", None
        else:
            if a0 is None: a0 = st[i]
            cur += x; a1 = en[i]
    if cur: words.append({"w": cur, "from": round(a0, 3), "to": round(a1, 3)})
    json.dump(words, open(os.path.join(out, c["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    dd = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(out, c["id"] + ".mp3")], capture_output=True, text=True).stdout.strip()
    dur[c["id"]] = round(float(dd), 3); tot += len(c["fala"]); print(c["id"], dur[c["id"]], "s", len(c["fala"]), "car")
json.dump(dur, open(dpath, "w")); print("caracteres:", tot)
