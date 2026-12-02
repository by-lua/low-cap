"use client";

/**
 * MÓDULO OPCIONAL «UPSELL NA ÁREA» — referência genérica, sem marca/produto.
 *
 * O que entrega, no /painel autenticado:
 *  1. banner discreto, sempre ativo (teste disponível / teste ativo / expirado / comprado);
 *  2. pop-up de 1ª visita oferecendo o teste grátis de N dias;
 *  3. segunda chance do upsell no 1º login de quem não comprou: preço original
 *     riscado + preço com desconto, uma vez por pessoa (localStorage + servidor);
 *  4. CTA de pagamento pelo link da Stripe (a área NÃO cria produto/preço).
 *
 * Contexto: na Hotmart o upsell já ficava num box dentro da área. Fora da
 * Hotmart, este módulo é a versão config-driven e o pagamento é Stripe.
 *
 * Integração:
 *  - config por oferta em JSON (ex.: `painel/upsells.json`), servida/resolvida
 *    pelo servidor; o cliente NUNCA inventa preço nem URL (placeholder =
 *    CTA desabilitado);
 *  - o servidor expõe `owned`, `purchased`, `trial`, `trialConfig`, `offers`,
 *    `engagement` e as rotas POST de teste/`seen`;
 *  - o webhook Stripe (rota própria, corpo cru + `Stripe-Signature`, idempotência
 *    por event.id) libera `skuLiberado` pelo e-mail do checkout;
 *  - montar UMA vez no hub, FORA da região que o gerador de PDF avalia em `vm`
 *    (ex.: fora do array `const MODULES`).
 */

import { useEffect, useMemo, useState } from "react";

export type UpsellOffer = {
  upsellId: string;
  nome: string;
  /** SKU liberado no mesmo armazenamento de acesso do painel. */
  skuLiberado: string;
  precoOriginal: number;
  /** Default do servidor: metade do original, arredondada a 2 casas. */
  precoSegundaChance: number;
  moeda: string;
  periodicite?: string;
  trialDays?: number;
  /** Já resolvido pelo servidor (live; em debug local pode vir o de teste). */
  stripeLink: string;
  stripeLinkTest?: string;
};

export type UpsellConfig = {
  offer: string;
  trial?: { sku: string; days: number; upsellId: string };
  upsells: UpsellOffer[];
  /** Opcional: para onde o banner manda quem já tem acesso ao app. */
  appUrl?: string;
  /** Opcional: checkout atual do app (para o estado pós-teste). */
  appCheckoutUrl?: string;
};

export type PanelAccess = {
  email: string;
  /** Compras reais + SKU do teste ativo, enquanto vale. */
  owned: string[];
  /** Só compras reais. */
  purchased: string[];
  trial: null | {
    active: boolean;
    used: boolean;
    sku: string;
    upsellId?: string;
    days: number;
    startsAt: string;
    endsAt: string;
    msLeft: number;
  };
  trialConfig: null | { sku: string; days: number; upsellId: string };
  offers: UpsellOffer[];
  engagement: { welcome: boolean; secondChance: string[] };
};

type Props = {
  access: PanelAccess;
  config: UpsellConfig;
  /** Base das rotas da área; ajuste se o projeto usar outro prefixo. */
  apiBase?: string;
  /** Chamado quando o teste for ativado, para o pai recarregar o acesso. */
  onAccessChange?: () => void;
};

const isPlaceholder = (url?: string) => !url || /^placeholder/i.test(String(url).trim());
const daysLeft = (iso: string) => Math.max(0, Math.ceil((Date.parse(iso) - Date.now()) / 86400000));

function money(value: number, currency: string) {
  try {
    return new Intl.NumberFormat(undefined, {
      style: "currency",
      currency: currency || "EUR",
      minimumFractionDigits: 2
    }).format(value);
  } catch {
    return `${value.toFixed(2)} ${currency || ""}`.trim();
  }
}

export default function UpsellNaArea({ access, config, apiBase = "/painel/api", onAccessChange }: Props) {
  const offer = useMemo(
    () => access.offers[0] || config.upsells[0] || null,
    [access.offers, config.upsells]
  );
  const sku = offer?.skuLiberado || config.trial?.sku || "";
  const purchased = access.purchased.includes(sku);
  const trialActive = !!access.trial?.active && access.trial.sku === sku;
  const trialUsed = !!access.trial && !trialActive;
  const canOfferTrial = !purchased && !trialUsed && !isPlaceholder(undefined) && !!config.trial;

  const lsBase = `upsell_area_${config.offer}`;
  const ls = (suffix: string) => `${lsBase}_${suffix}`;

  const [welcomeOpen, setWelcomeOpen] = useState(false);
  const [secondOpen, setSecondOpen] = useState(false);
  const [busy, setBusy] = useState(false);

  const post = async (route: string, body: Record<string, unknown> = {}) => {
    await fetch(`${apiBase}${route}`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(body)
    }).catch(() => null);
  };

  const markSeen = async (what: "welcome" | "secondChance", id?: string) => {
    if (what === "welcome") {
      localStorage.setItem(ls("welcome_seen"), "1");
      await post("/seen", { welcome: true });
    } else if (id) {
      localStorage.setItem(ls(`second_${id}_seen`), "1");
      await post("/seen", { secondChance: id });
    }
  };

  const openSecondChance = async () => {
    if (!offer || purchased || trialActive) return;
    if (access.engagement.secondChance.includes(offer.upsellId)) return;
    if (localStorage.getItem(ls(`second_${offer.upsellId}_seen`))) return;
    // Só depois que o pop-up de parabéns fechar: nunca dois modais juntos.
    setSecondOpen(true);
  };

  useEffect(() => {
    if (!offer || purchased || trialActive) return;
    const sawWelcome = access.engagement.welcome || localStorage.getItem(ls("welcome_seen"));
    if (!sawWelcome && canOfferTrial) {
      setWelcomeOpen(true);
      return;
    }
    void openSecondChance();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [offer?.upsellId, purchased, trialActive, canOfferTrial, access.engagement.welcome]);

  const closeWelcome = async () => {
    setWelcomeOpen(false);
    await markSeen("welcome");
    await openSecondChance();
  };

  const closeSecond = async () => {
    setSecondOpen(false);
    if (offer) await markSeen("secondChance", offer.upsellId);
  };

  const startTrial = async () => {
    if (busy) return;
    setBusy(true);
    try {
      await post("/app-trial/start");
      if (welcomeOpen) await markSeen("welcome");
      setWelcomeOpen(false);
      onAccessChange ? onAccessChange() : window.location.reload();
    } finally {
      setBusy(false);
    }
  };

  if (!offer) return null;

  const stripeReady = !isPlaceholder(offer.stripeLink);
  const displaySecond = offer.precoSegundaChance || offer.precoOriginal / 2;

  return (
    <>
      {/* 1. Banner discreto, sempre ativo, não fechável. */}
      <section
        aria-label={offer.nome}
        className="upsell-banner"
        style={{
          display: "flex",
          alignItems: "center",
          gap: 12,
          padding: "10px 14px",
          margin: "12px 0",
          border: "1px solid rgba(160,120,40,.35)",
          borderRadius: 12,
          background: "rgba(255,250,240,.85)"
        }}
      >
        <div style={{ flex: 1, minWidth: 0 }}>
          {purchased ? (
            <>
              <strong>Inclus dans votre accès</strong>
              <div style={{ opacity: 0.8 }}>{offer.nome}</div>
            </>
          ) : trialActive ? (
            <>
              <strong>Essai en cours — {daysLeft(access.trial!.endsAt)} jour(s) restant(s)</strong>
              <div style={{ opacity: 0.8 }}>{offer.nome}</div>
            </>
          ) : trialUsed ? (
            <>
              <strong>{offer.nome}</strong>
              <div style={{ opacity: 0.8 }}>{money(offer.precoOriginal, offer.moeda)}</div>
            </>
          ) : (
            <>
              <strong>{config.trial?.days ?? 2} jours d'essai gratuit</strong>
              <div style={{ opacity: 0.8 }}>{offer.nome}</div>
            </>
          )}
        </div>
        {purchased ? (
          <a href={config.appUrl || "#"} rel="noopener">Ouvrir</a>
        ) : trialActive ? (
          <a href={config.appUrl || "#"} rel="noopener">Ouvrir l'application</a>
        ) : trialUsed ? (
          <a
            href={isPlaceholder(config.appCheckoutUrl) ? undefined : config.appCheckoutUrl}
            aria-disabled={isPlaceholder(config.appCheckoutUrl)}
            rel="noopener"
          >
            Continuer
          </a>
        ) : (
          <button type="button" onClick={startTrial} disabled={busy || !canOfferTrial}>
            Activer mon essai gratuit
          </button>
        )}
      </section>

      {/* 2. Pop-up de 1ª visita. */}
      {welcomeOpen && (
        <div role="dialog" aria-modal="true" aria-label="Félicitations !" className="upsell-dialog">
          <p><strong>Félicitations !</strong></p>
          <p>
            Vous avez gagné {config.trial?.days ?? 2} jours d'accès gratuit à {offer.nome}.
          </p>
          <button type="button" onClick={startTrial} disabled={busy}>
            Activer mon essai gratuit
          </button>{" "}
          <button type="button" onClick={closeWelcome}>Plus tard</button>
        </div>
      )}

      {/* 3. Segunda chance: preço original riscado + preço com desconto, 1x por pessoa. */}
      {secondOpen && (
        <div role="dialog" aria-modal="true" aria-label={offer.nome} className="upsell-dialog">
          <p><strong>Offre de seconde chance</strong></p>
          <p>
            <s>{money(offer.precoOriginal, offer.moeda)}</s>{" "}
            <strong>{money(displaySecond, offer.moeda)}</strong>
          </p>
          <p>
            {config.trial?.days ?? 2} jours d'essai gratuit, puis{" "}
            {money(displaySecond, offer.moeda)} au lieu de {money(offer.precoOriginal, offer.moeda)}.
          </p>
          {stripeReady ? (
            <a href={offer.stripeLink} target="_blank" rel="noopener noreferrer">
              Profiter de mon offre
            </a>
          ) : (
            <button type="button" disabled title="Lien de paiement à configurer">Profiter de mon offre</button>
          )}{" "}
          <button type="button" onClick={closeSecond}>Non merci</button>
        </div>
      )}
    </>
  );
}

/**
 * Config de exemplo (por oferta — trocar TODOS os placeholders):
 *
 * {
 *   "offer": "<slug-da-oferta>",
 *   "trial": { "sku": "<sku-do-app>", "days": 2, "upsellId": "<id>" },
 *   "upsells": [{
 *     "upsellId": "<id>", "nome": "<nome do upsell>", "skuLiberado": "<sku>",
 *     "precoOriginal": 0, "precoSegundaChance": 0, "moeda": "<EUR|USD|BRL>",
 *     "periodicite": "<mois|unique>", "trialDays": 2,
 *     "stripeLink": "PLACEHOLDER_STRIPE_LINK",
 *     "stripeLinkTest": "PLACEHOLDER_STRIPE_LINK_TEST"
 *   }],
 *   "appUrl": "PLACEHOLDER_APP_URL",
 *   "appCheckoutUrl": "PLACEHOLDER_APP_CHECKOUT_URL"
 * }
 */
