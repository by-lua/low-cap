#!/usr/bin/env python3
"""GATE «oferta de Portugal / checkout híbrido»: Trackeador × Hotmart × página × painel (regra de 12/12/2026).
Roda antes de ligar produto, antes de tráfego e SEMPRE que preço, bump ou oferta mudar na página ou no Trackeador.
Falha (exit 1) se qualquer item abaixo estiver errado. Nada de dado da empresa aqui: tudo entra por argumento.

Checks por produto do Trackeador (`trackeador --org <org> cg …`):
  G1  `cg hotmart-combos <slug>`: nenhuma combinação oferta × bumps com «FALTA»; todo link tem `off=<código>`.
  G2  `cg saida produto <slug> ver`: sem «Falta a oferta de saída da Hotmart»; todo degrau da escada de saída/voltar
      (→ oferta X) é uma oferta COM combos (oferta oculta como `saida-auto` não aceita combos: use `sortie` visível).
  G3  VALOR: o preço da oferta na Hotmart (tabela real do produto) == valor esperado (oferta + bumps do Trackeador).
      Fonte da tabela: --hotmart-tsv <arquivo nome<TAB>preço<TAB>código> e/ou --ao-vivo (lê o painel da Hotmart).
      Código sem preço conhecido = FALHA (sem prova), nunca «ok».
  G4  PAINEL: todo código Hotmart usado nos links existe em --offers (site/server/offers.mjs); senão a compra não libera acesso.
  G5  PÁGINA: cada preço de oferta de entrada do Trackeador (front/upgrade/saída) aparece na página (--pagina index.html).
      Preço mudou na página → muda no Trackeador → muda na Hotmart (G3 pega).
  G9  FUNIS NA HOTMART: --funis-hotmart \"<prefixo>\" --combos-json <json> [--exigir-funil-ativo]: 1 funil por oferta de entrada (a que não leva o produto do upsell no bump); criação: hotmart-funil-upsell.py.
  G8  ENTREGA: `cg produtos status <slug> --entrega webhook` com «Compra aprovada para as contas de pagamento sim» e linha «Webhooks:» (produto fora do filtro do webhook de
      entrega vende e NÃO libera acesso; caso FR /offre t790, 12/12/2026).
  G6  FUNIL: `cg funil <slug> ver` com upsell/downsell ligados; «sem upsell ativo» = FALHA, salvo --sem-upsell-ok <slug,...>
      (decisão registrada da pessoa).
Uso:
  gate-pt-hotmart.py --org <ORGANIZAÇÃO> --produtos cal-mag-pt-essentiel,cal-mag-pt-complet,cal-mag-pt-upgrade \\
      --hotmart-tsv hotmart-tmp/CODIGOS-9171734.tsv --offers site/server/offers.mjs --pagina site/index.html [--ao-vivo --hotmart-produto 9171734 --sessao hotmart-<SÓCIO>]
"""
import argparse, json, re, subprocess, sys, time

ap = argparse.ArgumentParser()
ap.add_argument("--org", required=True)
ap.add_argument("--produtos", required=True)
ap.add_argument("--hotmart-tsv", action="append", default=[])
ap.add_argument("--ao-vivo", action="store_true")
ap.add_argument("--hotmart-produto")
ap.add_argument("--sessao", default="hotmart-<SÓCIO>")
ap.add_argument("--offers")
ap.add_argument("--pagina")
ap.add_argument("--sem-upsell-ok", default="")
ap.add_argument("--sem-hotmart", action="store_true", help="oferta SÓ no Trackeador (ex.: FR com Stripe/PayPal): pula combos/valores/escada Hotmart (G1-G4), mantém entrega, funil e página")
ap.add_argument("--paginas-upsell-hotmart", default="", help="URLs (separadas por vírgula) das páginas de upsell/downsell do funil da Hotmart; cada uma tem de dar 200 e conter off=<código>")
ap.add_argument("--funis-hotmart", default="", help="G9: prefixo dos funis na Hotmart (ex.: 'PT App'); exige --combos-json e --sessao; confere 1 funil por oferta de entrada")
ap.add_argument("--combos-json", default="", help="JSON de combos do produto da Hotmart (campos off, bumps)")
ap.add_argument("--pular-bump", default="App", help="entrada com este bump já tem o produto do upsell: não precisa de funil")
ap.add_argument("--exigir-funil-ativo", action="store_true", help="G9: funil inativo vira FALHA (use no dia de ligar o tráfego)")
A = ap.parse_args()

falhas, avisos = [], []
def F(m): falhas.append(m); print("  ✗", m)
def W(m): avisos.append(m); print("  !", m)
def ok(m): print("  ✓", m)
def cg(*a):
    r = subprocess.run(["trackeador", "--org", A.org, "cg", *a], capture_output=True, text=True)
    return (r.stdout or "") + (r.stderr or "")
def cents(s):
    s = s.strip().replace("€", "").replace("EUR", "").strip()
    if "," in s: s = s.replace(".", "").replace(",", ".")
    return round(float(s) * 100)

# ---------- tabela real da Hotmart (código -> centavos)
hot = {}
for f in A.hotmart_tsv:
    for l in open(f, encoding="utf8"):
        p = l.rstrip("\n").split("\t")
        if len(p) >= 3 and re.fullmatch(r"\w{8}", p[2]):
            try: hot[p[2]] = cents(p[1])
            except ValueError: pass
if A.ao_vivo:
    def ab(*a):
        r = subprocess.run(["agent-browser", "--session", A.sessao, *a], capture_output=True, text=True); return (r.stdout or "") + (r.stderr or "")
    def ev(js): return ab("eval", js)
    ev('location.href="https://app.hotmart.com/products/manage/%s/offers"' % A.hotmart_produto); time.sleep(8)
    vistos = 0
    for pagina in range(1, 15):
        if pagina > 1:
            r = ev("""(()=>{const a=[...document.querySelectorAll('a')].find(e=>e.textContent.trim()==='%d'&&e.offsetParent);if(!a)return 'no';a.scrollIntoView({block:'center'});const r=a.getBoundingClientRect();const o={bubbles:true,cancelable:true,view:window,clientX:r.left+r.width/2,clientY:r.top+r.height/2,pointerId:1,isPrimary:true,button:0};['pointerdown','mousedown','pointerup','mouseup','click'].forEach(k=>a.dispatchEvent(new (k.startsWith('pointer')?PointerEvent:MouseEvent)(k,o)));return 'ok'})()""" % pagina)
            if "no" in r: break
            time.sleep(3)
        try: t = json.loads(ev("document.body.innerText") or '""')
        except ValueError: t = ""
        for m in re.finditer(r"^(.+)\t€ ([\d.,]+)\t(\w{8})\t", t, re.M): hot[m.group(3)] = cents(m.group(2))
    print("Hotmart ao vivo: %d ofertas lidas (confira contra o total do painel)" % len(hot))

offers_mjs = open(A.offers, encoding="utf8").read() if A.offers else None
pagina = open(A.pagina, encoding="utf8").read() if A.pagina else None
sem_up = {s.strip() for s in A.sem_upsell_ok.split(",") if s.strip()}
precos_entrada = {}  # slug -> {oferta: centavos}

for slug in [s.strip() for s in A.produtos.split(",") if s.strip()]:
    print("\n== %s" % slug)
    out = "" if A.sem_hotmart else cg("hotmart-combos", slug)
    if not A.sem_hotmart and "Link da oferta (sem bump)" not in out: F("%s: sem link base da Hotmart (`cg hotmart-externo`)" % slug)
    oferta, ofertas = None, {}
    for l in out.splitlines():
        m = re.match(r"Oferta .*\(--oferta (\S+)\)\s*·\s*([\d.,]+) EUR", l)
        if m: oferta = m.group(1); ofertas[oferta] = cents(m.group(2)); precos_entrada.setdefault(slug, {})[oferta] = ofertas[oferta]; continue
        m = re.search(r"\[--bumps ([\d,]+)\]\s+oferta na Hotmart: ([\d.,]+) EUR\s+(\S+)", l)
        if m and oferta:
            esperado, alvo = cents(m.group(2)), m.group(3)
            nome = "%s + bumps %s" % (oferta, m.group(1))
            if alvo == "FALTA": F("%s: %s SEM link na Hotmart (esperado %s €)" % (slug, nome, m.group(2))); continue
            c = re.search(r"off=(\w+)", alvo)
            if not c: F("%s: %s link sem off=<código>: %s" % (slug, nome, alvo)); continue
            cod = c.group(1)
            if cod in hot:
                if hot[cod] != esperado: F("%s: %s — Hotmart cobra %.2f € mas o Trackeador espera %.2f € (código %s): corrigir na Hotmart" % (slug, nome, hot[cod]/100, esperado/100, cod))
            else: F("%s: %s — código %s sem preço conhecido na Hotmart (sem prova; rode com --ao-vivo ou atualize o TSV)" % (slug, nome, cod))
            if offers_mjs is not None and ('"%s"' % cod) not in offers_mjs: F("%s: %s — código %s fora de offers.mjs (compra não libera acesso)" % (slug, nome, cod))
    if not ofertas and not A.sem_hotmart: F("%s: nenhuma oferta com combos listada" % slug)
    if not [f for f in falhas if f.startswith(slug + ":")]: ok("%s: combos e valores" % slug)
    # G2 saída
    s = "" if A.sem_hotmart else cg("saida", "produto", slug, "ver")
    if re.search(r"Falta a oferta de saída da Hotmart|Sem oferta de saída na Hotmart", s): F("%s: saída sem oferta na Hotmart (`cg hotmart-externo --checkout %s --oferta saida-auto --url …` + combos na `sortie`)" % (slug, slug))
    for alvo in set(re.findall(r"(?:saída|voltar) → (\S+) \(", s)):
        if alvo not in ofertas: F("%s: a escada de saída/voltar leva a «%s», que não tem combos de bump na Hotmart (oferta oculta? crie a `sortie` visível e remova a oculta)" % (slug, alvo))
    # G8 entrega (webhook de saída cobre este produto?)
    st = cg("produtos", "status", slug, "--entrega", "webhook")
    if "Compra aprovada para as contas de pagamento não" in st or not re.search(r"^\s*Webhooks:", st, re.M):
        F("%s: SEM webhook de entrega cobrindo o produto (`trackeador webhooks editar <id> --produtos …` com o id do checkout de `cg links %s --json`)" % (slug, slug))
    else: ok("%s: webhook de entrega cobre o produto" % slug)
    # G6 funil
    fu = cg("funil", slug, "ver")
    if "sem upsell ativo" in fu and slug not in sem_up: F("%s: funil sem upsell/downsell ligado (`cg funil %s ligar --upsell … --downsell …`; ou registre --sem-upsell-ok)" % (slug, slug))
    elif "sem upsell ativo" in fu: W("%s: sem upsell (aceito pela pessoa)" % slug)
    else: ok("%s: funil com upsell" % slug)

# G5 página
if pagina is not None:
    print("\n== página")
    for slug, d in precos_entrada.items():
        for cod, c in d.items():
            br = ("%d,%02d" % (c // 100, c % 100))
            if br not in pagina: W("%s/%s: %s € não aparece na página (aceitável só se a oferta não é anunciada nela, ex. saída por popup)" % (slug, cod, br))
            else: ok("%s/%s: %s € na página" % (slug, cod, br))

# G7 funil da Hotmart (páginas de upsell/downsell com o código da oferta da Hotmart)
if A.sem_hotmart:
    pass
elif A.paginas_upsell_hotmart.strip():
    import urllib.request
    print("\n== funil Hotmart (páginas)")
    for u in [x.strip() for x in A.paginas_upsell_hotmart.split(",") if x.strip()]:
        try:
            h = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "gate"}), timeout=25).read().decode("utf8", "ignore")
            cods = set(re.findall(r"off=(\w{8})", h)) or set(re.findall(r"pay\.hotmart\.com/(\w+)", h))
            if not cods: F("%s: página sem código da Hotmart (off=…)" % u)
            else:
                ok("%s: 200, código(s) %s" % (u, ",".join(sorted(cods))))
                if offers_mjs is not None:
                    for c in cods:
                        if ('"%s"' % c) not in offers_mjs: W("%s: código %s fora do offers.mjs (upsell sem entrega mapeada?)" % (u, c))
        except Exception as e:
            F("%s: não abriu (%s)" % (u, e))
else:
    F("funil Hotmart: nenhuma página de upsell/downsell informada (--paginas-upsell-hotmart). Oferta híbrida sem funil Hotmart = incompleta")

# G9 funil NA HOTMART: um funil por oferta de entrada (quem entra por MB WAY/Multibanco/cartão na Hotmart tem de ver o upsell)
if A.funis_hotmart:
    print("\n== G9 funis na Hotmart (%s)" % A.funis_hotmart)
    JS = r"""(async()=>{const c=[];const sc=(st)=>{for(const k of Object.keys(st)){let v=st.getItem(k);if(!v)continue;const p=(t)=>{if(/^eyJ[\w-]+\.[\w-]+\.[\w-]+$/.test(t)){try{c.push({t,e:JSON.parse(atob(t.split('.')[1].replace(/-/g,'+').replace(/_/g,'/'))).exp||0});}catch(_){}}};p(v);try{const j=JSON.parse(v);const w=(o)=>{if(!o||typeof o!=='object')return;for(const x of Object.values(o)){if(typeof x==='string')p(x);else w(x);}};w(j);}catch(_){}}};sc(localStorage);sc(sessionStorage);const t=c.filter(x=>x.e>Date.now()/1000).sort((a,b)=>b.e-a.e)[0];if(!t)return JSON.stringify({erro:'sem token'});const H={Authorization:'Bearer '+t.t};const all=[];for(let p=0;p<30;p++){const r=await fetch('https://api-vlc.hotmart.com/funnel/rest/v1/funnel?page='+p+'&size=100',{headers:H});const j=await r.json();const it=j.items||j.content||j.data||[];if(!it.length)break;let n=0;for(const f of it){if(!all.find(a=>a.id===f.id)){all.push({id:f.id,n:f.name,a:f.active});n++;}}if(!n)break;}return JSON.stringify(all);})()"""
    try:
        subprocess.run(["agent-browser", "--session", A.sessao, "eval", "location.href='https://app.hotmart.com/tools/sales/funnel'"], capture_output=True, text=True, timeout=60)
        time.sleep(9)  # o token da Hotmart só existe no storage de app.hotmart.com
        pr = subprocess.run(["agent-browser", "--session", A.sessao, "eval", "--stdin"], input=JS, capture_output=True, text=True, timeout=90)
        o = (pr.stdout or "").strip(); fun = json.loads(json.loads(o)) if o.startswith('"') else json.loads(o)
        if isinstance(fun, dict): raise ValueError(fun.get("erro", "?"))
        por = {}
        for f in fun: por.setdefault(f["n"], []).append(f)
        ent = [e for e in json.load(open(A.combos_json, encoding="utf8")) if e.get("off") and not any(b in (e.get("bumps") or []) for b in A.pular_bump.split(",") if b)]
        falta = []; inativos = []
        for e in ent:
            n = ("%s - %s" % (A.funis_hotmart, e["off"]))[:30]
            fs = por.get(n)
            if not fs: falta.append(e["off"] + " (" + e["name"] + ")"); continue
            if len(fs) > 1: W("funil duplicado: %s (%s)" % (n, ",".join(str(x["id"]) for x in fs)))
            if not any(x["a"] for x in fs): inativos.append(e["off"])
        if falta: F("%d oferta(s) de entrada SEM funil na Hotmart: %s" % (len(falta), ", ".join(falta[:12])))
        else: ok("%d/%d ofertas de entrada têm funil" % (len(ent), len(ent)))
        if inativos:
            (F if A.exigir_funil_ativo else W)("%d funil(is) INATIVO(S) (ligar só com o OK da pessoa, depois do gate): %s" % (len(inativos), ", ".join(inativos[:12])))
        else: ok("todos os funis ativos")
    except Exception as e:
        F("G9: não leu os funis da Hotmart (%s). Abrir app.hotmart.com logado no perfil %s" % (e, A.sessao))
print("\nRESULTADO: %d falha(s), %d aviso(s)" % (len(falhas), len(avisos)))
sys.exit(1 if falhas else 0)
