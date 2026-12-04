#!/usr/bin/env python3
"""Gera 1 imagem no KIE com referência, ESCOLHENDO O MODELO PELO TIPO (regra 04/12/2026: evita usar o modelo do entregável em imagem de criativo).
Uso: kie-gerar.py <prompt.txt> <ref[,ref2,...]> <saida.png> <aspecto 3:4|9:16|4:5...> <1K|2K|4K> <max-creditos> [tipo: criativo|entregavel]
  criativo   -> gpt-image-2-image-to-image (GPT Image 2), SOMENTE 1K (6 cr). Anuncio, cena, takes de video, estatico. Padrao da pessoa desde 04/12/2026 (teste CTV 21 ES: texto legivel das paginas a 1K).
  entregavel -> gpt-image-2-image-to-image, SOMENTE 2K ou 4K (10 / 16 cr). Pagina A4, mapa, folha de imprimir. (padrao se omitir, por compatibilidade, com aviso)
Chave: variável de ambiente KIE_API_KEY (de <COFRE-DE-CREDENCIAIS>). Tira a linha 'IMAGE SIZE:' do prompt (o tamanho vai pelo parâmetro)."""
import sys,os,json,base64,subprocess,urllib.request
prompt_f,ref,out,asp,res,mx=sys.argv[1:7]
tipo=sys.argv[7] if len(sys.argv)>7 else "entregavel"
if len(sys.argv)<=7: print("AVISO: tipo nao informado, usando 'entregavel' (GPT Image 2). Imagem de criativo/take de video = passe 'criativo'.",file=sys.stderr)
MODELOS={"criativo":("gpt-image-2-image-to-image",{"1K"}),"entregavel":("gpt-image-2-image-to-image",{"2K","4K"})}
if tipo not in MODELOS: sys.exit("tipo invalido: use criativo ou entregavel")
MODELO,RES_OK=MODELOS[tipo]
if res not in RES_OK: sys.exit("ERRO: tipo '%s' so aceita resolucao %s (recebeu %s). Veja references/GERADOR-KIE.md, tabela de modelos."%(tipo,"/".join(sorted(RES_OK)),res))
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
p=subprocess.run(["node",cli,"run",MODELO,"--input",inp,"--max-credits",mx,"--out",out],capture_output=True,text=True,timeout=900)
print(p.stdout[-600:],p.stderr[-300:]); sys.exit(0 if os.path.exists(out) else 1)
