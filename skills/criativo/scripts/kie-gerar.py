#!/usr/bin/env python3
"""Gera 1 imagem no KIE (GPT Image 2) com referência. Uso: kie-gerar.py <prompt.txt> <ref[,ref2,...]> <saida.png> <aspecto 3:4|9:16> <1K|2K|4K> <max-creditos>
Chave: variável de ambiente KIE_API_KEY (de <COFRE-DE-CREDENCIAIS>). Tira a linha 'IMAGE SIZE:' do prompt (o tamanho vai pelo parâmetro)."""
import sys,os,json,base64,subprocess,urllib.request
prompt_f,ref,out,asp,res,mx=sys.argv[1:7]
key=os.environ["KIE_API_KEY"]
txt="\n".join(l for l in open(prompt_f,encoding="utf8").read().split("\n") if not l.strip().startswith("IMAGE SIZE:")).strip()
urls=[]
for ref in ref.split(","):
    mime="image/png" if ref.lower().endswith(".png") else "image/jpeg"
    b64="data:%s;base64,%s"%(mime,base64.b64encode(open(ref,"rb").read()).decode())
    req=urllib.request.Request("https://kieai.redpandaai.co/api/file-base64-upload",data=json.dumps({"base64Data":b64,"uploadPath":"images/user-uploads","fileName":os.path.basename(ref)}).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json","User-Agent":"curl/8"})
    urls.append(json.load(urllib.request.urlopen(req,timeout=120))["data"]["downloadUrl"])
inp=json.dumps({"prompt":txt,"input_urls":urls,"aspect_ratio":asp,"resolution":res})
cli=os.path.expanduser("~/.agents/skills/kie-models/scripts/kie-cli.mjs")
p=subprocess.run(["node",cli,"run","gpt-image-2-image-to-image","--input",inp,"--max-credits",mx,"--out",out],capture_output=True,text=True,timeout=900)
print(p.stdout[-600:],p.stderr[-300:]); sys.exit(0 if os.path.exists(out) else 1)
