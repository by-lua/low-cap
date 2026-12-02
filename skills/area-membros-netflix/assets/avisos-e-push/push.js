// Notificações no aparelho (Web Push) com ofertas do que a pessoa ainda não tem.
// Sem conteúdo no push: o service worker busca o texto em /api/push/next, assim não é preciso cifrar nada.
// Limites (não invasivo): 1.ª só 24 h depois de ativar, no máximo 1 a cada 3 dias e 6 no total.
export const PRIMEIRA = 864e5, INTERVALO = 3 * 864e5, MAXIMO = 6;
const SERVICOS = /(^|\.)(fcm\.googleapis\.com|jmt\d+\.google\.com|push\.apple\.com|push\.services\.mozilla\.com|notify\.windows\.com)$/;

const enc = new TextEncoder();
const b64 = (bytes) => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

export function endpointValido(endpoint) {
  try { const u = new URL(endpoint); return u.protocol === 'https:' && SERVICOS.test(u.hostname) && endpoint.length < 1000; } catch { return false; }
}
export const idDe = async (endpoint) => b64(await crypto.subtle.digest('SHA-256', enc.encode(endpoint)));

// VAPID (RFC 8292): JWT ES256 assinado com a chave privada guardada como segredo.
async function vapid(endpoint, env) {
  const key = await crypto.subtle.importKey('jwk', JSON.parse(env.VAPID_PRIVATE_JWK), { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const parte = (o) => b64(enc.encode(JSON.stringify(o)));
  const base = `${parte({ typ: 'JWT', alg: 'ES256' })}.${parte({ aud: new URL(endpoint).origin, exp: Math.floor(Date.now() / 1000) + 43200, sub: env.VAPID_SUBJECT })}`;
  const assinatura = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, enc.encode(base));
  return `vapid t=${base}.${b64(assinatura)}, k=${env.VAPID_PUBLIC_KEY}`;
}

// Devolve false quando o aparelho já não existe (subscrição apagada).
export async function enviar(id, sub, msg, env) {
  await env.MEMBERS.put(`p:${id}`, JSON.stringify({ ...sub, msg }));
  const r = await fetch(sub.endpoint, { method: 'POST', headers: { authorization: await vapid(sub.endpoint, env), ttl: '86400', urgency: 'low' } });
  if (r.status === 404 || r.status === 410) { await env.MEMBERS.delete(`p:${id}`); return false; }
  return r.ok;
}

// Corre uma vez por dia. ofertasDe(email) devolve as ofertas que faltam à pessoa (null = sem acesso).
export async function rotina(env, ofertasDe, agora = Date.now()) {
  let cursor, enviados = 0;
  do {
    const pagina = await env.MEMBERS.list({ prefix: 'p:', cursor });
    for (const { name } of pagina.keys) {
      try {
        const sub = await env.MEMBERS.get(name, 'json');
        if (!sub || sub.count >= MAXIMO || agora - sub.created < PRIMEIRA || agora - (sub.last || 0) < INTERVALO - 36e5) continue;
        const ofertas = await ofertasDe(sub.email);
        if (!ofertas) { await env.MEMBERS.delete(name); continue; }
        if (!ofertas.length) continue; // já tem tudo: silêncio
        const o = ofertas[sub.count % ofertas.length];
        const msg = { title: o.title, body: `${o.desc} Preço de membro: ${o.price.toFixed(2).replace('.', ',')} €.`, url: '/panel/#novidades', tag: 'oferta' };
        if (await enviar(name.slice(2), { ...sub, last: agora, count: (sub.count || 0) + 1 }, msg, env)) enviados += 1;
      } catch (erro) { console.log('push falhou', erro.message); }
    }
    cursor = pagina.list_complete ? null : pagina.cursor;
  } while (cursor);
  return enviados;
}
