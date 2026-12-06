#!/usr/bin/env python3
"""Gera 1 clipe no KIE (Grok Imagine Video 1.5, image-to-video). Uso:
  kie-video.py <prompt.txt> <imagem-inicial> <saida.mp4> <duracao-s 1-15> [resolucao 720p] [aspecto 9:16] [audio: sem|com]  (padrao 'sem'; 'com' = clipe FALADO, o Grok fala o que estiver no prompt)
Chave: KIE_API_KEY no ambiente. Custo = duracao x taxa (720p ~5,5 cr/s real; tabela diz 4,5); passa --max-credits com folga. Audio desligado por padrao (criativo e loop mudos); 7o argumento "com" liga o audio (clipe falado).
Caminhos entram por argumento (pasta com espaco ok)."""
import sys, os, json, base64, subprocess, urllib.request, glob
pf, img, out, dur = sys.argv[1:5]; res = sys.argv[5] if len(sys.argv) > 5 else "720p"; asp = sys.argv[6] if len(sys.argv) > 6 else "9:16"; audio = (len(sys.argv) > 7 and sys.argv[7] == "com")
def _aprovado(img):
    d = os.path.dirname(os.path.realpath(img))
    for _ in range(4):
        if os.path.exists(os.path.join(d, "APROVADO-PESSOA.txt")) and glob.glob(os.path.join(d, "GRADE*")): return True
        d = os.path.dirname(d)
    return False
if not _aprovado(img): sys.exit("RECUSADO (TRAVA, pessoa 06/12/2026): imagens antes do video. Mostre as imagens a pessoa e so crie APROVADO-PESSOA.txt (na pasta da imagem ou ate 3 niveis acima) depois do OK dela por escrito, na mesma pasta de uma GRADE*.jpg/png (a grade que ela viu).")
if res != "720p": sys.exit("RECUSADO: video Grok e SEMPRE 720p (regra, 06/12/2026). Outra resolucao so com ordem expressa dela; edite esta trava so se ela mandar.")
key = os.environ["KIE_API_KEY"]; taxa = {"480p": 2.4, "720p": 5.5, "1080p": 8}[res]
mime = "image/png" if img.lower().endswith(".png") else "image/jpeg"
b64 = "data:%s;base64,%s" % (mime, base64.b64encode(open(img, "rb").read()).decode())
req = urllib.request.Request("https://kieai.redpandaai.co/api/file-base64-upload", data=json.dumps({"base64Data": b64, "uploadPath": "images/user-uploads", "fileName": os.path.basename(img)}).encode(), headers={"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "curl/8"})
url = json.load(urllib.request.urlopen(req, timeout=120))["data"]["downloadUrl"]
inp = json.dumps({"prompt": open(pf, encoding="utf8").read().strip().replace("\n", " "), "image_urls": [url], "first_frame_url": url, "aspect_ratio": asp, "resolution": res, "duration": int(dur), "enable_audio": audio})
cli = os.path.expanduser("~/.agents/skills/kie-models/scripts/kie-cli.mjs")
p = subprocess.run(["node", cli, "run", "grok-imagine-video-1-5-preview", "--input", inp, "--max-credits", str(round(int(dur) * taxa + 3)), "--out", out], capture_output=True, text=True, timeout=1500)
print(p.stdout[-500:], p.stderr[-300:]); sys.exit(0 if os.path.exists(out) else 1)
