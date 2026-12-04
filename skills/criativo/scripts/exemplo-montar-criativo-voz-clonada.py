#!/usr/bin/env python3
"""Monta o CTV 4 ES (parte 1: audio, video-base sem legenda, card CTA). Caminhos relativos a esta pasta; funciona com espaco no caminho.
Legenda (Remotion KaraokeV2) e junção final: ver montar-final.sh / passo 2 do plano."""
import subprocess, json, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); I = HERE + "/intermediarios/"
ES = os.path.realpath(HERE + "/../..")  # oferta-exemplo-e
TK = ES + "/produto/takes-es/clipes/"
TEMPO = 1.1; GAP = 0.15
def R(*a): subprocess.run(list(a), check=True, capture_output=True)
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
# 1) abertura falada (audio original do Grok), corta da 1a palavra -0,15 s ate 0,5 s depois da ultima
A0, A1 = 0.35, 7.70
R("ffmpeg","-y","-ss",str(A0),"-to",str(A1),"-i",I+"clipe-A-fala.mp4","-vf","scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1","-af","aresample=44100,loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","1","-c:v","libx264","-crf","16","-c:a","aac",I+"seg0.mp4")
# 2) voz off: linhas 2-5 a 1,1x, cada uma + GAP de silencio
vo = []
for k in range(2, 6):
    o = I + "vo/l%d.wav" % k
    R("ffmpeg","-y","-i",I+"vo/l%d.mp3" % k,"-af","atempo=%s,aresample=44100,loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=%s" % (TEMPO, GAP),"-ac","1","-ar","44100",o)
    vo.append(dur(o))
print("duracoes das linhas (com gap):", [round(x,2) for x in vo])
# 3) cenas de cada linha (sempre em movimento): lista (arquivo, inicio, usa_s)
def cena(f, ss, t, out):
    R("ffmpeg","-y","-ss",str(ss),"-t",str(t),"-i",f,"-vf","scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1","-an","-c:v","libx264","-crf","16",out)
n = 1; partes = []
def cobrir(total, fontes):
    global n
    each = total / len(fontes); fs = []
    for f, ss in fontes:
        o = I + "c%d.mp4" % n; n += 1; cena(f, ss, each, o); fs.append(o)
    return fs
vids = [I + "seg0.mp4"]
vids += cobrir(vo[0], [(TK+"take1.mp4", 0), (TK+"take9.mp4", 0)])
o = I + "c%d.mp4" % n; n += 1; cena(I+"tela-agenda.mp4", 0, vo[1], o); vids.append(o)
vids += cobrir(vo[2], [(TK+"take5.mp4", 0), (TK+"take14.mp4", 0)])
vids += cobrir(vo[3], [(TK+"take2.mp4", 0.3)])
open(I+"lista.txt","w").write("".join("file '%s'\n" % v for v in vids))
R("ffmpeg","-y","-f","concat","-safe","0","-i",I+"lista.txt","-c","copy",I+"corpo-v.mp4")
# audio do corpo = abertura + vo
R("ffmpeg","-y","-i",I+"seg0.mp4","-vn","-ar","44100","-ac","1",I+"a0.wav")
open(I+"lista-a.txt","w").write("file '%sa0.wav'\n" % I + "".join("file '%svo/l%d.wav'\n" % (I,k) for k in range(2,6)))
R("ffmpeg","-y","-f","concat","-safe","0","-i",I+"lista-a.txt","-c","copy",I+"corpo-a.wav")
R("ffmpeg","-y","-i",I+"corpo-v.mp4","-i",I+"corpo-a.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest",I+"base.mp4")
print("base.mp4", round(dur(I+"base.mp4"),2), "s")
