#!/usr/bin/env python3
"""Biblioteca de Anúncios (Meta): cataloga os anúncios de uma página, baixa vídeos e transcreve.
Uso (browser da biblioteca já aberto na página do anunciante, ex.: perfil adslib):
  biblioteca.py catalogo --session adslib --cdp 9232 --scrolls 6 --out <pasta>      # lista id|dias|nº usam|duração|gancho
  biblioteca.py baixar   --session adslib --cdp 9232 --out <pasta> ID [ID...]       # baixa o mp4 de cada id (carregados na tela)
  biblioteca.py transcrever --out <pasta> ID [ID...]                               # Groq whisper, grava <out>/transcricoes/<id>.txt
Mídia de terceiro: <pasta> deve ficar em midia (nunca na pasta sincronizada). Caminhos sempre entre aspas."""
import argparse, json, os, re, subprocess, sys

def ab(session, cdp, js):
    r = subprocess.run(["agent-browser", "--session", session, "--cdp", str(cdp), "eval", js], capture_output=True, text=True)
    return r.stdout.strip()

def scroll(a):
    for _ in range(a.scrolls):
        ab(a.session, a.cdp, "window.scrollTo(0,document.body.scrollHeight)")
        subprocess.run(["sleep", "3"])

def catalogo(a):
    scroll(a)
    txt = json.loads(ab(a.session, a.cdp, "document.body.innerText"))
    rows = []
    for b in re.split(r"\n(?=Ativo\nIdentifica)", txt)[1:]:
        g = lambda p: (re.search(p, b) or [None, None])[1]
        body = b.split("Patrocinado\n", 1)[-1].split("\n")[0:2]
        rows.append([g(r"Identificação da biblioteca: (\d+)"), g(r"(\d+) dias"), g(r"(\d+) anúncios usam"), g(r"0:00 / (\d+:\d+)"), " ".join(body)[:110]])
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "CATALOGO.tsv"), "w") as f:
        for r in rows: f.write("\t".join(str(x) for x in r) + "\n")
    for r in rows: print(*r, sep=" | ")
    print(len(rows), "anúncios (mesmo criativo em várias páginas aparece repetido)")

JS_VIDEOS = """(()=>{const o={};for(const v of document.querySelectorAll('video')){let p=v;for(let i=0;i<20&&p;i++){p=p.parentElement;if(!p)break;const m=(p.innerText||'').match(/Identificação da biblioteca: (\\d+)/g);if(m&&m.length==1){o[m[0].match(/\\d+/)[0]]=v.src;break}}}return JSON.stringify(o)})()"""

def baixar(a):
    srcs = json.loads(json.loads(ab(a.session, a.cdp, JS_VIDEOS)))
    os.makedirs(a.out, exist_ok=True)
    for i in a.ids:
        if i not in srcs: print(i, "não achado na tela (role mais ou procure o id)"); continue
        f = os.path.join(a.out, i + ".mp4")
        subprocess.run(["curl", "-sL", srcs[i], "-o", f])
        print(i, os.path.getsize(f), "bytes")

def transcrever(a):
    key = [l.strip().split("=", 1)[1] for l in open(os.path.expanduser("~/.config/watch/.env")) if l.startswith("GROQ_API_KEY=")][0]
    os.makedirs(os.path.join(a.out, "transcricoes"), exist_ok=True)
    for i in a.ids:
        f = os.path.join(a.out, i + ".mp4"); mp3 = f"/tmp/{i}.mp3"
        subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", mp3, "-y"])
        r = subprocess.run(["curl", "-s", "https://api.groq.com/openai/v1/audio/transcriptions", "-H", "Authorization: Bearer " + key,
                            "-F", "file=@" + mp3, "-F", "model=whisper-large-v3", "-F", f"language={a.lang}", "-F", "response_format=verbose_json"], capture_output=True, text=True)
        L = ["%02d:%02d %s" % (*divmod(int(s["start"]), 60), s["text"].strip()) for s in json.loads(r.stdout).get("segments", [])]
        open(os.path.join(a.out, "transcricoes", i + ".txt"), "w").write("\n".join(L)); print(i, len(L), "linhas")

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("cmd", choices=["catalogo", "baixar", "transcrever"])
    p.add_argument("--session", default="adslib"); p.add_argument("--cdp", default=9232); p.add_argument("--scrolls", type=int, default=6)
    p.add_argument("--out", required=True); p.add_argument("--lang", default="pt"); p.add_argument("ids", nargs="*")
    a = p.parse_args(); {"catalogo": catalogo, "baixar": baixar, "transcrever": transcrever}[a.cmd](a)
