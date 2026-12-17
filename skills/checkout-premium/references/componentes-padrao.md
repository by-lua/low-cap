# Componentes de referência — padrão aprovado (país, telefone, pagamento, cartão)

Código de partida **sem marca e sem dado real** para qualquer projeto Next.js/React.
Adapte imports de preço/idioma/gateway ao projeto; não copie literalmente.

Regras completas: `references/PADRAO-CG-APROVADO.md`. Imagens: `(imagem de referência não incluída: ver `low-ticket/references/REFERENCIAS-VISUAIS.md`)`.

---

## 1. `CountryPicker` (bandeira + busca, lista completa)

```tsx
"use client";
import { useEffect, useMemo, useRef, useState } from "react";

export type CountryOption = { code: string; name: string; nativeName?: string | null; flag: string };

export const COUNTRY_COOKIE = "tk_cg_country";

export function CountryPicker({
  country, options, texts,
}: {
  country: string | null;
  options: CountryOption[];
  texts: { change: string; search: string; empty: string; close: string };
}) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);
  const triggerRef = useRef<HTMLButtonElement>(null);
  const current = options.find((o) => o.code === country) ?? null;

  const norm = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const shown = useMemo(() => {
    const q = norm(query.trim());
    if (!q) return options;
    return options.filter((o) =>
      norm(o.name).includes(q) || norm(o.nativeName ?? "").includes(q) || o.code.toLowerCase() === q,
    );
  }, [options, query]);

  useEffect(() => {
    if (!open) return;
    inputRef.current?.focus();
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") close(); };
    document.addEventListener("keydown", onKey);
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => { document.removeEventListener("keydown", onKey); document.body.style.overflow = prev; };
  }, [open]);

  function close() { setOpen(false); setQuery(""); triggerRef.current?.focus(); }

  function choose(code: string) {
    try { document.cookie = `${COUNTRY_COOKIE}=${code}; Path=/; Max-Age=31536000; SameSite=Lax`; } catch {}
    const url = new URL(window.location.href);
    url.searchParams.set("country", code);
    url.searchParams.delete("lang");
    setOpen(false); setQuery("");
    // Navegação suave: o formulário continua montado e não perde o que foi digitado.
    window.history.replaceState(null, "", `${url.pathname}${url.search}`);
    window.dispatchEvent(new CustomEvent("country:change", { detail: { code } }));
  }

  return (
    <div className="cp-countrybar">
      <button ref={triggerRef} type="button" className="cp-trigger" aria-haspopup="dialog" aria-expanded={open} onClick={() => setOpen(true)}>
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src={current?.flag ?? "/flags/un.svg"} alt="" width={20} height={14} />
        <span>{texts.change}</span>
        <svg viewBox="0 0 20 20" aria-hidden="true"><path d="m5 8 5 5 5-5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" /></svg>
      </button>

      {open ? (
        <div className="cp-back" onMouseDown={(e) => { if (e.target === e.currentTarget) close(); }}>
          <div className="cp-panel" role="dialog" aria-modal="true" aria-label={texts.change}>
            <div className="cp-head">
              <h2>{texts.change}</h2>
              <button type="button" className="cp-x" aria-label={texts.close} onClick={close}>×</button>
            </div>
            <label className="cp-search">
              <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" fill="none" stroke="currentColor" strokeWidth="1.6" /><path d="m13.5 13.5 3.5 3.5" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" /></svg>
              <input ref={inputRef} value={query} onChange={(e) => setQuery(e.target.value)} placeholder={texts.search} aria-label={texts.search} autoComplete="off" />
            </label>
            <div className="cp-list" role="listbox">
              {shown.length === 0 ? <p className="cp-empty">{texts.empty}</p> : shown.map((o) => {
                const on = o.code === country;
                return (
                  <button key={o.code} type="button" role="option" aria-selected={on} className={`cp-row${on ? " is-on" : ""}`} data-country={o.code} onClick={() => choose(o.code)}>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img src={o.flag} alt="" width={24} height={16} loading="lazy" />
                    <span className="cp-name">{o.name}{o.nativeName ? <> | {o.nativeName}</> : null}</span>
                    {on ? <span className="cp-check" aria-hidden="true">✓</span> : null}
                  </button>
                );
              })}
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
}
```

CSS mínimo (ajuste à paleta do projeto):

```css
.cp-trigger{display:inline-flex;align-items:center;gap:.5rem;border:1px solid #e5e7eb;border-radius:999px;padding:.4rem .75rem;font-size:.8rem;background:#fff}
.cp-back{position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.35);display:flex;align-items:flex-end;justify-content:center}
.cp-panel{width:100%;max-height:85dvh;background:#fff;border-radius:16px 16px 0 0;display:flex;flex-direction:column;overflow:hidden}
@media(min-width:768px){.cp-back{align-items:flex-start;justify-content:flex-end;padding:4.5rem 1.5rem 0 0}.cp-panel{width:24rem;max-height:70vh;border-radius:14px;margin-right:1rem}}
.cp-list{overflow:auto;padding:.25rem 0}
.cp-row{display:flex;align-items:center;gap:.75rem;width:100%;padding:.7rem 1rem;background:#fff;border:0;text-align:left}
.cp-row.is-on{background:#f3f4f6}
.cp-check{margin-left:auto;color:#16a34a;font-weight:700}
```

Lista de países (servidor ou constante única — mesma ordem em toda oferta):

```ts
// Topo fixo; depois A–Z. Nunca filtrar pelos mercados da oferta.
const HEAD = ["AR","BO","CL","CO","EC","ES","MX","PE","PY","UY","US","BR","PT","FR"];
```

---

## 2. `PhoneField` (bandeira + DDI à esquerda, número à direita, máscara por país)

```tsx
"use client";
import { useEffect, useMemo, useState } from "react";

type PhoneMeta = { code: string; dial: string; mask: string };

// Só exemplos — complete com os países que a oferta atende.
const PHONES: PhoneMeta[] = [
  { code: "BR", dial: "+55", mask: "(##) #####-####" },
  { code: "PT", dial: "+351", mask: "### ### ###" },
  { code: "ES", dial: "+34", mask: "### ## ## ##" },
  { code: "MX", dial: "+52", mask: "## #### ####" },
  { code: "AR", dial: "+54", mask: "## ####-####" },
  { code: "US", dial: "+1", mask: "(###) ###-####" },
];

function applyMask(value: string, mask: string) {
  const digits = value.replace(/\D/g, "");
  let i = 0;
  // preenche as posições "#" e remove separadores pendentes no fim
  return mask.replace(/#/g, () => digits[i++] ?? "").replace(/[^0-9)]+$/, "");
}

export function PhoneField({
  country, value, onChange, error, label, placeholder,
}: {
  country: string; value: string; onChange: (e164: string, digits: string) => void;
  error?: string | null; label: string; placeholder: string;
}) {
  const [dial, setDial] = useState<string>(PHONES.find((p) => p.code === country)?.dial ?? "+1");
  const meta = useMemo(() => PHONES.find((p) => p.dial === dial) ?? PHONES[0], [dial]);

  useEffect(() => {
    const next = PHONES.find((p) => p.code === country);
    if (next) setDial(next.dial);
  }, [country]);

  const digits = value.replace(/\D/g, "");
  const masked = applyMask(digits, meta.mask);

  return (
    <div>
      {label ? <label className="cp-label" htmlFor="cp-phone">{label}</label> : null}
      <div className={`cp-phone${error ? " is-err" : ""}`}>
        <span className="cp-dial">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={`/flags/${meta.code.toLowerCase()}.svg`} alt="" width={20} height={14} />
          <select value={dial} onChange={(e) => setDial(e.target.value)} aria-label="DDI">
            {PHONES.map((p) => <option key={p.code} value={p.dial}>{p.dial}</option>)}
          </select>
        </span>
        <input
          id="cp-phone" type="tel" inputMode="tel" autoComplete="tel"
          value={masked} placeholder={placeholder}
          onChange={(e) => {
            const d = e.target.value.replace(/\D/g, "");
            onChange(`${dial}${d}`, d);
          }}
        />
      </div>
      {error ? <p role="alert" className="cp-err">{error}</p> : null}
    </div>
  );
}
```

```css
.cp-phone{display:flex;align-items:stretch;border:1px solid #e5e7eb;border-radius:10px;background:#fff;overflow:hidden}
.cp-dial{display:flex;align-items:center;gap:.4rem;padding:0 .7rem;border-right:1px solid #e5e7eb;background:#fafafa}
.cp-dial select{border:0;background:transparent;font:inherit;color:inherit}
.cp-phone input{flex:1;min-height:46px;border:0;padding:0 .8rem;outline:none}
.cp-phone.is-err{border-color:#dc2626}
```

- Estado guarda **só dígitos** + DDI. Enviar `+<ddi><dígitos>` (E.164).
- Ao trocar país (evento `country:change`), reaplicar `setDial` e reformatar o que
  já existe — nunca limpar o número.
- Validação por país antes de cobrar; erro focado e no idioma da tela.

---

## 3. Blocos de pagamento + cartão na página (Stripe Elements)

```tsx
"use client";
import { useEffect, useRef, useState } from "react";

type Method = { key: string; label: string; icon: React.ReactNode };

export function PaymentBlocksAndCard({
  methods, defaultMethod, onPaid, onError, texts,
}: {
  methods: Method[]; defaultMethod: string;
  onPaid: () => void; onError: (m: string) => void;
  texts: { heading: string; pay: string; processing: string; cardLabel: string };
}) {
  const [method, setMethod] = useState<string>(defaultMethod);
  const cardRef = useRef<HTMLDivElement>(null);
  const stripeRef = useRef<any>(null);
  const cardElRef = useRef<any>(null);
  const [busy, setBusy] = useState(false);

  // Monta o Card Element só quando Cartão está escolhido (ou já vem escolhido).
  useEffect(() => {
    if (method !== "card") return;
    let cancelled = false;
    (async () => {
      const mod = await import("@stripe/stripe-js");
      const stripe = await mod.loadStripe(process.env.NEXT_PUBLIC_STRIPE_KEY!);
      if (cancelled || !stripe || !cardRef.current) return;
      const elements = stripe.elements({ locale: "pt" }); // locale do país
      const card = elements.create("card", { hidePostalCode: true });
      card.mount(cardRef.current);
      stripeRef.current = stripe;
      cardElRef.current = card;
    })();
    return () => { cancelled = true; cardElRef.current?.destroy?.(); cardElRef.current = null; };
  }, [method]);

  async function pay() {
    if (busy) return; setBusy(true);
    try {
      // 1) o pedido nasce AQUI, no clique, nunca ao escolher o método
      const r = await fetch("/api/checkout", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ method }) });
      const data = await r.json();
      if (data.clientSecret) {
        const res = await stripeRef.current.confirmCardPayment(data.clientSecret, {
          payment_method: { card: cardElRef.current },
        });
        if (res.error) { onError(res.error.message); setBusy(false); return; }
      }
      onPaid();
    } catch { onError(texts.heading); setBusy(false); }
  }

  return (
    <section>
      <h2>{texts.heading}</h2>
      <div className="pb-grid" role="radiogroup" aria-label={texts.heading}>
        {methods.map((m) => (
          <button key={m.key} type="button" role="radio" aria-checked={method === m.key}
            className={`pb-tile${method === m.key ? " is-on" : ""}`} data-method={m.key}
            onClick={() => { setMethod(m.key); }}>
            <span className="pb-ico" aria-hidden="true">{m.icon}</span>
            <span className="pb-name">{m.label}</span>
          </button>
        ))}
      </div>

      {method === "card" ? (
        <div className="pb-card">
          <label>{texts.cardLabel}</label>
          {/* O Card Element (iframe da Stripe) monta aqui — nenhum input nosso
              captura número/validade/CVV. */}
          <div ref={cardRef} className="pb-card-mount" />
          <button type="button" className="btn-primary" disabled={busy} onClick={pay}>
            {busy ? texts.processing : texts.pay}
          </button>
        </div>
      ) : (
        <button type="button" className="btn-primary" disabled={busy} onClick={pay}>
          {busy ? texts.processing : texts.pay}
        </button>
      )}
    </section>
  );
}
```

```css
.pb-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem}
@media(max-width:480px){.pb-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.pb-tile{display:flex;flex-direction:column;align-items:center;gap:.45rem;min-height:76px;justify-content:center;border:1px solid #e5e7eb;border-radius:10px;background:#fff;color:#111}
.pb-tile.is-on{background:var(--checkout-accent,#0b6856);color:#fff;border-color:transparent}
.pb-ico svg,.pb-ico img{width:26px;height:26px;color:currentColor;filter:none}
.pb-card{display:flex;flex-direction:column;gap:.9rem;margin-top:1rem}
.pb-card-mount{min-height:46px;border:1px solid #e5e7eb;border-radius:10px;padding:12px}
```

**Gateway diferente de Stripe:** troque só a montagem e a confirmação pelo SDK
oficial (Mercado Pago Brick, Leona, etc.). Os campos continuam vindo do elemento
seguro; a regra "pedido só no clique" não muda.

**Parcelas:** com Stripe, use `Payment Element` com `installments` habilitado
(`elements.create("payment", { ... })`) ou o `payment_method_options.installments`
no `confirmCardPayment`. Com outro gateway, o `<select>` de parcelas é alimentado
pela API dele e o valor vai no corpo do pedido.

---

## 4. Ordem do formulário (padrão)

```
[endereço? só se o gateway exigir]
Nome completo
E-mail
Telefone (bandeira + DDI)
Order bumps
Formas de pagamento (blocos) + cartão aberto embaixo
Resumo / Total
Botão comprar
```

Sem botão "Continuar" no meio. O pedido nasce **uma vez**, no botão final.
