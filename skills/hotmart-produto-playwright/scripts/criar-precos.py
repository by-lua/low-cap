#!/usr/bin/env python3
"""Cria precos (ofertas) no produto Hotmart via UI (agent-browser, sessão em $HOTMART_SESSION). Uso: criar-precos.py <productId> <combos.json> [moeda] [inicio] [fim]
Pula nomes ja existentes (le tabela de ofertas). Grava codigos em CODIGOS-<productId>.tsv na pasta atual."""
import json, os, re, subprocess, sys, time, pathlib
S = os.environ.get("HOTMART_SESSION", "hotmart")  # sessão agent-browser do perfil logado
D = pathlib.Path.cwd()  # CODIGOS-<id>.tsv sai na pasta atual (dentro do projeto)
def ab(*a, check=False):
    r = subprocess.run(["agent-browser", "--session", S, *a], capture_output=True, text=True)
    return (r.stdout or "") + (r.stderr or "")
def ev(js):
    return ab("eval", js)
def ref(snap, pat):
    m = re.search(r'(?:textbox|combobox|button) "%s[^"]*"[^\n]*\[(?:disabled, )?ref=(e\d+)\]' % pat, snap)
    return m.group(1) if m else None
def clickopt(txt):
    js = """(()=>{const t=%s;const els=[...document.querySelectorAll('hot-select-option')].filter(e=>e.textContent.trim()===t&&e.offsetParent!==null);const el=els[els.length-1];if(!el)return 'no';const r=el.getBoundingClientRect();const o={bubbles:true,cancelable:true,view:window,clientX:r.left+r.width/2,clientY:r.top+r.height/2,pointerId:1,isPrimary:true,button:0};['pointerover','mouseover','pointermove'].forEach(n=>el.dispatchEvent(new (n.startsWith('pointer')?PointerEvent:MouseEvent)(n,o)));el.dispatchEvent(new PointerEvent('pointerdown',o));el.dispatchEvent(new MouseEvent('mousedown',o));el.dispatchEvent(new PointerEvent('pointerup',o));el.dispatchEvent(new MouseEvent('mouseup',o));el.dispatchEvent(new MouseEvent('click',o));return 'ok'})()""" % json.dumps(txt)
    return ev(js)
def existentes(pid):
    ev('location.href="https://app.hotmart.com/products/manage/%s/offers"' % pid); time.sleep(7)
    out = {}
    def le():
        t = json.loads(ev("document.body.innerText") or '""')
        for m in re.finditer(r"^(.+)\t€ ([\d.,]+)\t(\w{8})\t", t, re.M):
            nm = m.group(1).strip(); out["Básico" if nm == "Preço base" else nm] = (m.group(2), m.group(3))
    le()
    for n in range(2, 12):
        r = ev("""(()=>{const a=[...document.querySelectorAll('a')].find(e=>e.textContent.trim()==='%d'&&e.offsetParent);if(!a)return 'no';a.scrollIntoView({block:'center'});const r=a.getBoundingClientRect();const o={bubbles:true,cancelable:true,view:window,clientX:r.left+r.width/2,clientY:r.top+r.height/2,pointerId:1,isPrimary:true,button:0};['pointerdown','mousedown','pointerup','mouseup','click'].forEach(k=>a.dispatchEvent(new (k.startsWith('pointer')?PointerEvent:MouseEvent)(k,o)));return 'ok'})()""" % n)
        if "no" in r: break
        time.sleep(2.5); le()
    return out
def mouse_click_ph(ph):
    """Clique com mouse real no campo cujo placeholder/aria contém `ph` (o clique por ref não abre o dropdown de moeda, 07/12/2026)."""
    r = ev("""(()=>{const e=[...document.querySelectorAll('input,[role=combobox],hot-select')].find(e=>((e.placeholder||'')+(e.getAttribute('aria-label')||'')+(e.textContent||'')).includes(%s)&&e.offsetParent);if(!e)return '';e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return Math.round(r.x+r.width/2)+' '+Math.round(r.y+r.height/2)})()""" % json.dumps(ph)).strip().strip('"')
    if not r: return False
    x, y = r.split()
    ab("mouse", "move", x, y); time.sleep(0.8); ab("mouse", "down"); ab("mouse", "up"); time.sleep(1.5)
    return True
def mc(x, y):
    ab("mouse", "move", str(x), str(y)); time.sleep(0.8); ab("mouse", "down"); ab("mouse", "up"); time.sleep(1.5)
def mouse_opt(txt):
    """Clica com mouse real na opção visível `txt` do dropdown aberto (clique sintético não pega mais, 07/12/2026)."""
    o = ev("""[...document.querySelectorAll('hot-select-option')].filter(e=>e.offsetParent&&e.textContent.trim()===%s).map(e=>{const r=e.getBoundingClientRect();return Math.round(r.x+r.width/2)+' '+Math.round(r.y+r.height/2)})[0]""" % json.dumps(txt)).strip().strip('"')
    if not o or o == "null": return False
    x, y = o.split(); mc(x, y); time.sleep(1.5); return True
def escolher_md(txt, rotulo, tentativas=4):
    """Escolhe a opção `txt` do hot-select disparando `mousedown` no <hot-select-option> (é o que o componente escuta;
    clique de mouse real/ref não pega de forma confiável). Confere o campo `rotulo` depois. (07/12/2026)"""
    for _ in range(tentativas):
        ok = ev("""(()=>{const o=[...document.querySelectorAll('hot-select-option')].find(e=>e.textContent.trim()===%s);if(!o)return 'no';o.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,composed:true}));return 'ok'})()""" % json.dumps(txt)).strip().strip('"')
        time.sleep(2)
        if ok == "ok":
            for l in ab("snapshot", "-i", "-c").splitlines():
                if 'textbox "%s' % rotulo in l and l.rstrip().endswith(": " + txt): return True
        time.sleep(2)
    return False
def criar(pid, name, descr, valor_digits, moeda="Euro"):
    """Ordem: moeda -> forma -> valor -> nome/descrição -> rola até Salvar (fica em y~2383 sem rolar) e clica com mouse real."""
    ev('location.href="https://app.hotmart.com/products/manage/%s/offers/add"' % pid)
    for _ in range(15):
        time.sleep(2); s = ab("snapshot", "-i", "-c")
        if ref(s, "Nome deste pre"): break
    time.sleep(4)
    if not escolher_md(moeda, "Selecione uma moeda"): return "ERRO moeda"
    if not escolher_md("Pagamento à vista", "Selecione uma forma"): return "ERRO forma"
    s = ab("snapshot", "-i", "-c"); rv, rn, rd = ref(s, "Valor"), ref(s, "Nome deste pre"), ref(s, "Descri")
    if not (rv and rn and rd): return "ERRO refs"
    ab("click", rv); ab("key", "Control+a"); ab("type", rv, valor_digits); time.sleep(1)
    ab("fill", rn, name); ab("fill", rd, descr); time.sleep(1)
    s = ab("snapshot", "-i", "-c")
    if not re.search(r'textbox "Valor"[^\n]*: %s,%s' % (valor_digits[:-2], valor_digits[-2:]), s): return "ERRO valor nao confere"
    JSPOS = """(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Salvar');if(!b)return '';const r=b.getBoundingClientRect();return Math.round(r.x+r.width/2)+' '+Math.round(r.y+r.height/2)})()"""
    ev("""[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Salvar').scrollIntoView({block:'center',behavior:'instant'})""")
    xy = prev = None
    for _ in range(8):  # o scroll da Hotmart é suave: só clicar quando a posição do botão parar de mudar
        time.sleep(1); xy = ev(JSPOS).strip().strip('"')
        if xy and xy == prev: break
        prev = xy
    if not xy: return "ERRO sem botao salvar"
    x, y = xy.split()
    for tent in range(4):  # o 1º clique às vezes só tira o foco do campo: reclicar até aparecer "Estamos criando" (nunca clicar de novo depois disso)
        ab("mouse", "move", str(900 + tent * 40), str(500 + tent * 20)); time.sleep(1)
        ab("mouse", "move", str(int(x)-7), str(int(y)-7)); time.sleep(1.5)
        ab("mouse", "move", x, y); time.sleep(3)  # Salvar só reage depois de ~3 s de hover (07/12/2026)
        ab("mouse", "down"); time.sleep(0.5); ab("mouse", "up"); time.sleep(4)
        if ev("document.body.innerText.includes('Estamos criando')").strip() == "true" or ev("location.href").strip('"\n ').endswith("/offers"): break
    for _ in range(80):  # a Hotmart mostra "Estamos criando sua oferta" por até ~2 min; navegar antes disso perde/duplica a oferta
        time.sleep(2)
        if ev("location.href").strip().strip('"').endswith("/offers"): return "ok"
    return "ERRO timeout salvar"
if __name__ == "__main__":
    pid, cj = sys.argv[1], sys.argv[2]
    moeda = sys.argv[3] if len(sys.argv) > 3 else "Euro"
    ini = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    fim = int(sys.argv[5]) if len(sys.argv) > 5 else 999
    prefixo = sys.argv[6] if len(sys.argv) > 6 else ""
    rows = json.load(open(cj, encoding="utf-8"))[ini:fim]
    ex = existentes(pid)
    print("existentes:", len(ex), flush=True)
    for r in rows:
        if r["name"] in ex:
            print("pula", r["name"], ex[r["name"]], flush=True); continue
        dg = str(r["cents"])
        res = criar(pid, r["name"], prefixo + r["name"], dg, moeda)
        print(res, r["name"], r["price"], flush=True)
        if res != "ok":
            time.sleep(2)
    ex = existentes(pid)
    with open(D / ("CODIGOS-%s.tsv" % pid), "w", encoding="utf-8") as f:
        for n, (p, c) in ex.items(): f.write(f"{n}\t{p}\t{c}\n")
    print("codigos gravados:", len(ex))
