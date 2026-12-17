#!/usr/bin/env python3
"""GATE OBRIGATÓRIO da área de membros (regra de 13/12/2026). Sai 0 só se a área está pronta; qualquer falha sai 1 e lista o que falta.
Uso:
  gate-area-membros.py --painel <pasta/painel ou index.html> [--url https://site/painel/] [--email-completo X] [--email-essencial Y]
                       [--checkout hotmart|trackeador] [--checkout-host <domínio próprio>]   (Portugal usa hotmart: exige link pay.hotmart.com com off=; as demais ofertas usam o checkout que ELAS usam, hoje Trackeador; Hotmart só onde a oferta de fato usa Hotmart)
Parte estática (sempre): sem mailto:/wa.me/null/#/«em breve» nas ofertas; CHECKOUT_MEMBROS e PRECOS_AREA com as mesmas chaves e sem null;
  utmMembro presente (index.html e index.template.html com a mesma contagem).
Regra de clique (regra de 13/12/2026): upgrade para o Completo = pop-up com mockup, lista dos bónus e preço; bump/upsell/extra = o card já abre o checkout (link direto com UTM).
Parte ao vivo (com --url e os 2 e-mails; precisa do Python do playwright): login Completo = nenhum cadeado; login Essencial = cada card
  bloqueado abre pop-up, com preço, link de checkout próprio, 3 UTMs de membro e HTTP 200; sem rolagem lateral em 390 px.
Seletores padrão = molde UK/FR do painel (#email, #login-go, #grid-main/#grid-bonus/#grid-extras .card, #offer-mdl, #offer-cta, #offer-price); troque por --sel-* se o painel for outro.
Caminhos por argumento (aceita espaço). Sem dado pessoal aqui: e-mails vêm por argumento."""
import argparse, os, re, sys, urllib.parse, urllib.request
ap = argparse.ArgumentParser()
ap.add_argument("--painel", required=True); ap.add_argument("--url"); ap.add_argument("--email-completo"); ap.add_argument("--email-essencial")
ap.add_argument("--checkout", choices=["trackeador", "hotmart"], default="trackeador", help="checkout que a OFERTA usa: Portugal = hotmart; as demais = o que a oferta usa hoje (hoje trackeador); oferta de outro país só usa hotmart se o checkout dela for Hotmart")
ap.add_argument("--hotmart", action="store_true", help="atalho de --checkout hotmart")
ap.add_argument("--checkout-host", action="append", default=[], help="domínio próprio de checkout do Trackeador previamente conferido, sem https:// nem caminho")
ap.add_argument("--sel-email", default="#email"); ap.add_argument("--sel-login", default="#login-go")
ap.add_argument("--sel-cards", default="#grid-main .card, #grid-modules .card, #grid-bonus .card, #grid-extras .card")
ap.add_argument("--sel-onboarding", help="seletor de uma etapa inicial do painel, como a escolha de hemisfério")
ap.add_argument("--sel-close", help="seletor para fechar o modal de upgrade e conferir o próximo card")
ap.add_argument("--sel-img", default="#offer-img"); ap.add_argument("--sel-modal", default="#offer-mdl"); ap.add_argument("--sel-cta", default="#offer-cta"); ap.add_argument("--sel-price", default="#offer-price")
a = ap.parse_args(); falhas = []
HOT = a.hotmart or a.checkout == "hotmart"
checkout_hosts = {"pay.hotmart.com"} if HOT else {"pay.adstrackeador.com", *map(str.lower, a.checkout_host)}

def checkout_problem(href):
    try:
        url = urllib.parse.urlsplit(href)
        hostname = url.hostname or ""
    except ValueError:
        return "URL inválida"
    if url.scheme != "https" or hostname not in checkout_hosts or url.username or url.password:
        return "destino fora do checkout configurado"
    pieces = [part.lower() for part in urllib.parse.unquote(url.path).split("/") if part]
    if not pieces or any(part in {"suporte", "support", "ajuda", "help", "contact", "contato", "whatsapp"} for part in pieces):
        return "destino sem oferta de pagamento"
    if HOT and not urllib.parse.parse_qs(url.query).get("off"):
        return "link Hotmart sem código de oferta off="
    if not HOT and hostname == "pay.adstrackeador.com" and len(pieces) < 2:
        return "link Trackeador sem código de oferta"
    return ""
def F(m): falhas.append(m); print("FALHA:", m)
def ok(m): print("ok:", m)
p = os.path.abspath(a.painel); pasta = p if os.path.isdir(p) else os.path.dirname(p)
arqs = [os.path.join(pasta, n) for n in ("index.html", "index.template.html") if os.path.exists(os.path.join(pasta, n))]
if not arqs: F("sem index.html no painel")
cont = {}
for f in arqs:
    s = open(f, encoding="utf8").read(); cont[f] = s.count("utmMembro")
    blocks = dict(re.findall(
        r"\b(CHECKOUT_MEMBROS|PRECOS_AREA|MEMBER_OFFERS|APP_MEMBER|OFERTAS_[A-Z_]+)"
        r"\s*=\s*(\{[^\n]*?\}\s*;|\{.*?^\s*\}\s*;?)",
        s, re.S | re.M,
    ))
    if not blocks:
        F(f"{os.path.basename(f)}: sem configuração de ofertas de membro")
        continue
    offers = "\n".join(blocks.values())
    for pattern, name in (
        (r"mailto:|tel:", "contato"),
        (r"wa\.me|whatsapp", "WhatsApp"),
        (r":\s*null\b", "null"),
        (r"em breve|coming soon|muy pronto|bientôt", "«em breve»"),
    ):
        if re.search(pattern, offers, re.I):
            F(f"{os.path.basename(f)}: {name} nas ofertas de membro")
    links, prices = blocks.get("CHECKOUT_MEMBROS"), blocks.get("PRECOS_AREA")
    if links and prices:
        def keys(block):
            return set(re.findall(r"""(?:^|[,{])\s*['"]?([\w-]+)['"]?\s*:""", block, re.M))
        if keys(links) != keys(prices):
            F(f"{os.path.basename(f)}: chaves diferentes entre CHECKOUT_MEMBROS {sorted(keys(links))} e PRECOS_AREA {sorted(keys(prices))}")
        else:
            ok(f"{os.path.basename(f)}: {len(keys(links))} ofertas com preço e checkout")
    fields = r"""(?:\burl|\bhref|\bcheckoutUrl)\s*:\s*(['"])(.*?)\1"""
    urls = [href for _, href in re.findall(fields, offers)]
    if links:
        urls.extend(href for _, href in re.findall(r""":\s*(['"])(.*?)\1""", links))
    if not urls:
        F(f"{os.path.basename(f)}: nenhuma URL de checkout de membro")
    for href in dict.fromkeys(urls):
        problem = checkout_problem(href)
        if problem:
            F(f"{os.path.basename(f)}: oferta sem checkout válido ({problem}): {href[:70]}")
if len(set(cont.values())) > 1: F(f"utmMembro com contagem diferente entre index.html e index.template.html: {cont}")
elif cont and min(cont.values()) == 0: F("utmMembro ausente")
elif cont: ok(f"utmMembro presente ({list(cont.values())[0]}x)")
# Cápsula laranja no preço (padrão da pessoa, 13/12/2026)
for f in cont:
    css = open(f, encoding="utf8").read()
    if not re.search(r"\.price[^{}]*\{[^}]*background:\s*#F28A1E", css, re.I) and not re.search(r"\.price[^{}]*\{[^}]*background:\s*#(?:f[0-9a-f]8[0-9a-f]{3}|ff[0-9a-f]{4}|f7[0-9a-f]{4})", css, re.I):
        F(f"{os.path.basename(f)}: preço sem cápsula laranja (.price com background laranja #F28A1E)")
    else:
        ok(f"{os.path.basename(f)}: preço em cápsula laranja")
checked_http = {}
def http(u):
    if u in checked_http:
        return checked_http[u]
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25) as response:
            return checkout_problem(response.url) or response.status
    except Exception as e: return str(e)[:50]
if a.url:
    if not (a.email_completo and a.email_essencial): F("ao vivo exige --email-completo e --email-essencial (as DUAS contas de teste)")
    else:
        from playwright.sync_api import sync_playwright
        visivel = "(()=>{const m=document.querySelector(%r);return !!m && getComputedStyle(m).display!=='none' && !m.hidden})()" % a.sel_modal
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            def entrar(pg, em):
                pg.goto(a.url, wait_until="domcontentloaded", timeout=15000); pg.wait_for_timeout(900)
                if pg.is_visible(a.sel_email): pg.fill(a.sel_email, em); pg.click(a.sel_login)
                pg.wait_for_timeout(1800)
                if a.sel_onboarding and pg.is_visible(a.sel_onboarding):
                    pg.click(a.sel_onboarding)
            for vp in ({"width": 390, "height": 844}, {"width": 1440, "height": 900}):
                c = b.new_context(viewport=vp); pg = c.new_page(); entrar(pg, a.email_completo)
                if pg.evaluate("document.documentElement.scrollWidth>innerWidth"): F(f"rolagem lateral {vp['width']}px (completo)")
                bloq = pg.evaluate("[...document.querySelectorAll(%r)].filter(e=>/🔒|lock|Members price/i.test(e.innerText)).length" % a.sel_cards)
                if bloq: F(f"conta COMPLETA vê {bloq} card(s) bloqueado(s) {vp['width']}px")
                else: ok(f"conta completa sem cadeado ({vp['width']}px)")
                c.close()
                c = b.new_context(viewport=vp); pg = c.new_page(); entrar(pg, a.email_essencial)
                if pg.evaluate("document.documentElement.scrollWidth>innerWidth"): F(f"rolagem lateral {vp['width']}px (essencial)")
                idx = pg.evaluate("[...document.querySelectorAll(%r)].map((e,i)=>/🔒|lock|Members price/i.test(e.innerText)?i:-1).filter(i=>i>=0)" % a.sel_cards)
                if not idx: F("conta ESSENCIAL não vê nenhum card bloqueado (nada à venda?)")
                for i in idx:
                    if not a.sel_close:
                        entrar(pg, a.email_essencial)
                    el = pg.query_selector_all(a.sel_cards)[i]
                    nome = [x for x in el.inner_text().split("\n") if x][-2:]
                    direto = el.evaluate("e=>e.tagName==='A' && !!e.href")
                    if direto:   # bump/upsell/extra: o card JÁ É o link do checkout (sem pop-up); só o upgrade para o Completo abre pop-up com mockup
                        h = el.get_attribute("href") or ""; q = urllib.parse.parse_qs(urllib.parse.urlparse(h).query)
                        preco = " ".join(filter(None, [el.get_attribute("data-tk-value"), el.get_attribute("data-tk-currency")]))
                    else:
                        el.click(); pg.wait_for_timeout(500)
                        if not pg.evaluate(visivel): F(f"card bloqueado sem pop-up de venda ({vp['width']}px): {nome}"); continue
                        h = pg.get_attribute(a.sel_cta, "href") or ""; q = urllib.parse.parse_qs(urllib.parse.urlparse(h).query)
                        preco = pg.inner_text(a.sel_price) if pg.query_selector(a.sel_price) else ""
                        if a.sel_img and not pg.evaluate("s=>{const i=document.querySelector(s);return !!i && !i.hidden && i.naturalWidth>0}", a.sel_img): F(f"pop-up do Completo sem mockup {nome}")
                    if not direto and a.sel_close:
                        pg.click(a.sel_close)
                    problem = checkout_problem(h)
                    if problem:
                        F(f"CTA sem checkout ({vp['width']}px) {nome}: {problem}: {h[:60]}")
                        continue
                    if (q.get("utm_source") or [""])[0] != "area-membros" or (q.get("utm_medium") or [""])[0] != "membro" or not (q.get("utm_campaign") or [""])[0].startswith("area-membros-"):
                        F(f"UTM de membro incompleta {nome}: {h[:90]}")
                    if not re.search(r"\d", preco): F(f"pop-up sem preço {nome}")
                    if vp["width"] == 390:
                        st = http(h)
                        if st != 200: F(f"checkout não responde 200 ({st}) {nome}: {h[:80]}")
                        else: print(f"ok: {nome[-1][:34]} | {preco} | {urllib.parse.urlparse(h).path[:40]} | UTM ok | 200")
                c.close()
            b.close()
print("\nGATE:", "APROVADO" if not falhas else f"REPROVADO ({len(falhas)} falha(s))"); sys.exit(1 if falhas else 0)
