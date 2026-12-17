#!/usr/bin/env python3
"""Monta na HOTMART (API da própria tela, sessão do agent-browser) o funil de upsell/downsell de cada oferta de entrada de um produto.
Funil por oferta de entrada: Início -> Upsell (aceitar -> Obrigado | recusar -> Downsell) ; Downsell (aceitar/recusar -> Obrigado).
Cria INATIVO por padrão (ativar é decisão da pessoa, depois do gate). Com `--ativar`, ativa no fim cada funil montado
(`PUT /funnel/rest/v1/funnel/activate/<id>` — endpoint que a própria tela usa). Idempotente: funil de mesmo nome é completado, não duplicado.

Uso:
  hotmart-funil-upsell.py --sessao hotmart-<SÓCIO> --produto 9171734 --combos <COMBOS.json> \
     --upsell-key <código> --upsell-nome "Upsell App 5,90" --upsell-url <url> --upsell-aceitar "..." --upsell-recusar "..." \
     --down-key <código> --down-nome "Downsell App 3,90" --down-url <url> --down-aceitar "..." --down-recusar "..." \
     --obrigado-url <url> --prefixo "PT App" [--pular-bump App] [--so <código>,<código>] [--dry-run]
Entradas = ofertas do JSON de combos (campo `off`, `bumps`); `--pular-bump App` não cria funil para quem já levou o App no bump.
Cada chamada de `eval` morre em ~30 s no CDP: rode em blocos pequenos (`--so a,b,c`, 3 por vez); o script é idempotente (funil de mesmo nome é completado, não duplicado).
Saída: uma linha por oferta (ok/pulado/erro) e, no fim, os ids dos funis."""
import argparse, json, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--sessao", default="hotmart-<SÓCIO>")
ap.add_argument("--produto", required=True, type=int)
ap.add_argument("--combos", required=True)
for k in ("upsell", "down"):
    ap.add_argument("--%s-key" % k, required=True)
    ap.add_argument("--%s-nome" % k, required=True)
    ap.add_argument("--%s-url" % k, required=True)
    ap.add_argument("--%s-aceitar" % k, required=True)
    ap.add_argument("--%s-recusar" % k, required=True)
ap.add_argument("--obrigado-url", required=True)
ap.add_argument("--prefixo", required=True)
ap.add_argument("--pular-bump", default="")
ap.add_argument("--so", default="")
ap.add_argument("--dry-run", action="store_true")
ap.add_argument("--ativar", action="store_true", help="ativa o funil montado (PUT .../funnel/activate/<id>); só com OK da pessoa")
A = ap.parse_args()

entradas = json.load(open(A.combos, encoding="utf8"))
pular = [x for x in A.pular_bump.split(",") if x]
so = [x for x in A.so.split(",") if x]
alvo = []
for e in entradas:
    if not e.get("off") or (so and e["off"] not in so):
        continue
    if any(b in (e.get("bumps") or []) for b in pular):
        continue
    alvo.append({"key": e["off"], "nome": e["name"]})
if not alvo:
    sys.exit("nenhuma oferta de entrada selecionada")

def _sig(n):  # regra 12/12/2026: nome de upsell/downsell termina em " - HOT" (Hotmart)
    return n if n.rstrip().upper().endswith(" - HOT") else n.rstrip() + " - HOT"
A.upsell_nome = _sig(A.upsell_nome); A.down_nome = _sig(A.down_nome)
cfg = {"produto": A.produto, "alvo": alvo, "prefixo": A.prefixo, "dry": A.dry_run, "ativar": A.ativar,
       "up": {"key": A.upsell_key, "nome": A.upsell_nome, "url": A.upsell_url, "ok": A.upsell_aceitar, "no": A.upsell_recusar},
       "dn": {"key": A.down_key, "nome": A.down_nome, "url": A.down_url, "ok": A.down_aceitar, "no": A.down_recusar},
       "ty": A.obrigado_url}

JS = r"""
(async()=>{
 const CFG=__CFG__;
 const cands=[];const scan=(st)=>{for(const k of Object.keys(st)){let v=st.getItem(k);if(!v)continue;const push=(t)=>{if(/^eyJ[\w-]+\.[\w-]+\.[\w-]+$/.test(t)){try{const e=JSON.parse(atob(t.split('.')[1].replace(/-/g,'+').replace(/_/g,'/'))).exp||0;cands.push({t,e});}catch(_){}}};push(v);try{const j=JSON.parse(v);const w=(o)=>{if(!o||typeof o!=='object')return;for(const x of Object.values(o)){if(typeof x==='string')push(x);else w(x);}};w(j);}catch(_){}}};scan(localStorage);scan(sessionStorage);
 const now=Date.now()/1000;const ok=cands.filter(c=>c.e>now).sort((x,y)=>y.e-x.e);const tok=ok.length?ok[0].t:null;
 if(!tok) return JSON.stringify({erro:'sem token (abrir app.hotmart.com logado)'});
 const H={Authorization:'Bearer '+tok,'Content-Type':'application/json'};
 const V='https://api-vlc.hotmart.com/funnel/rest/v1/';
 const call=async(m,u,b)=>{const r=await fetch(u,{method:m,headers:H,body:b?JSON.stringify(b):undefined});let j=null;try{j=await r.json();}catch(_){}return {http:r.status,j};};
 const log=[];
 const ofs=await call('GET','https://api-vlc.hotmart.com/marketplace/rest/v1/product/'+CFG.produto+'/offer?summary=true');
 const idDe={};(ofs.j||[]).forEach(o=>{idDe[o.key]=o.id;});
 if(!idDe[CFG.up.key]||!idDe[CFG.dn.key]) return JSON.stringify({erro:'oferta de upsell/downsell não achada no produto',up:idDe[CFG.up.key],dn:idDe[CFG.dn.key]});
 // funis existentes (lista paginada)
 const ex={};for(let p=0;p<30;p++){const l=await call('GET',V+'funnel?page='+p+'&size=100');const it=(l.j&&(l.j.items||l.j.content||l.j.data))||[];if(!it.length)break;let novo=0;it.forEach(f=>{if(!(f.name in ex))novo++;if(!(f.name in ex)||f.id<ex[f.name])ex[f.name]=f.id;});if(!novo)break;}
 for(const e of CFG.alvo){
   const nome=(CFG.prefixo+' - '+e.key).slice(0,30);
   const r={oferta:e.key,nome};
   try{
     if(!idDe[e.key]){r.erro='oferta sem id na Hotmart';log.push(r);continue;}
     let fid=ex[nome];
     if(CFG.dry){r.dry=true;r.existente=fid||null;log.push(r);continue;}
     if(!fid){
       const c=await call('POST',V+'funnel',{name:nome,productId:CFG.produto,offerId:idDe[e.key],offerCreditCard:true,offerPaypal:true,offerApplePay:true,offerPix:false,offerBillet:false});
       if(c.http>=300||!c.j||!c.j.id){r.erro='criar funil '+c.http+' '+JSON.stringify(c.j).slice(0,300);log.push(r);break;}
       fid=c.j.id;r.criado=true;
     }
     r.funil=fid;
     let st=(await call('GET',V+'funnel/'+fid+'/step')).j||[];
     const ini=st.find(s=>!s.parentId&&!s.thankYouPage);
     const por=(f)=>st.find(f);
     const reler=async()=>{st=(await call('GET',V+'funnel/'+fid+'/step')).j||[];};
     const widget=async(sid)=>{await fetch('https://api-sales-funnel.hotmart.com/v2/widget-customization/set',{method:'PUT',headers:H,body:JSON.stringify({funnelId:fid,stepId:sid,buyButton:{buttonType:'default'},refuseButton:{buttonType:'default'}})});};
     let up=por(s=>s.parentId===ini.id&&s.parentLinkType==='ACCEPT');
     if(!up){const c=await call('POST',V+'funnel/'+fid+'/step',{name:CFG.up.nome,thankYouPage:false,parentId:ini.id,parentLinkType:'ACCEPT',funnelId:fid,productId:CFG.produto,offerId:idDe[CFG.up.key],offerUrl:CFG.up.url,acceptLabel:CFG.up.ok,denyLabel:CFG.up.no});
       if(c.http>=300){r.erro='upsell '+c.http+' '+JSON.stringify(c.j).slice(0,200);log.push(r);continue;}
       await reler();up=por(s=>s.parentId===ini.id&&s.parentLinkType==='ACCEPT');await widget(up.id);}
     let dn=por(s=>s.parentId===up.id&&s.parentLinkType==='DENY');
     if(!dn){const c=await call('POST',V+'funnel/'+fid+'/step',{name:CFG.dn.nome,thankYouPage:false,parentId:up.id,parentLinkType:'DENY',funnelId:fid,productId:CFG.produto,offerId:idDe[CFG.dn.key],offerUrl:CFG.dn.url,acceptLabel:CFG.dn.ok,denyLabel:CFG.dn.no});
       if(c.http>=300){r.erro='downsell '+c.http+' '+JSON.stringify(c.j).slice(0,200);log.push(r);continue;}
       await reler();dn=por(s=>s.parentId===up.id&&s.parentLinkType==='DENY');await widget(dn.id);}
     let ty=por(s=>s.thankYouPage);
     if(!ty){const c=await call('POST',V+'funnel/'+fid+'/step',{name:'Obrigado painel',thankYouPage:true,parentId:up.id,parentLinkType:'ACCEPT',funnelId:fid,offerUrl:CFG.ty});
       if(c.http>=300){r.erro='obrigado '+c.http+' '+JSON.stringify(c.j).slice(0,200);log.push(r);continue;}
       await reler();ty=por(s=>s.thankYouPage);}
     for(const tp of ['ACCEPT','DENY']){
       await reler();dn=por(s=>s.id===dn.id);
       const ja=tp==='ACCEPT'?dn.acceptStepId:dn.denyStepId;
       if(!ja){const c=await call('POST',V+'funnel/'+fid+'/step',{id:ty.id,funnelId:fid,parentId:dn.id,parentLinkType:tp,acceptStepId:null,denyStepId:null});
         if(c.http>=300){r.erro='ligar obrigado '+tp+' '+c.http+' '+JSON.stringify(c.j).slice(0,200);break;}}
     }
     await reler();
     r.etapas=st.map(s=>s.name+(s.acceptStepId?' ✓'+s.acceptStepId:'')+(s.denyStepId?' ✗'+s.denyStepId:'')).join(' | ');
     r.ok=!r.erro;
     if(CFG.ativar && r.ok){const g=await call('GET',V+'funnel/'+fid);if(!g.j||g.j.active===false){const at=await call('PUT',V+'funnel/activate/'+fid);r.ativado=at.http===200;if(!r.ativado)r.erro='ativar '+at.http;}else{r.ativado=true;}}
   }catch(x){r.erro=String(x);}
   log.push(r);
 }
 return JSON.stringify(log);
})()
"""
js = JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False))
p = subprocess.run(["agent-browser", "--session", A.sessao, "eval", "--stdin"], input=js, capture_output=True, text=True)
out = (p.stdout or "").strip()
try:
    res = json.loads(json.loads(out)) if out.startswith('"') else json.loads(out)
except ValueError:
    sys.exit("resposta inesperada: " + out[:400] + (p.stderr or "")[:300])
if isinstance(res, dict):
    sys.exit("ERRO: " + json.dumps(res, ensure_ascii=False))
fal = 0
for r in res:
    est = "ERRO " + r["erro"] if r.get("erro") else ("dry" if r.get("dry") else ("ok" + (" (novo)" if r.get("criado") else " (já existia)")))
    fal += 1 if r.get("erro") else 0
    print("%-9s funil=%s  %s  %s" % (r["oferta"], r.get("funil", "-"), est, r.get("etapas", "")))
print("TOTAL %d oferta(s), %d erro(s)" % (len(res), fal))
sys.exit(1 if fal else 0)
