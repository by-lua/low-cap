// Colar no worker da área. Depende de session(), access(), json(), offersFor() e keysOf() da própria área.
// Ofertas que faltam a um e-mail (usado pela rotina das notificações).
async function ofertasDe(email, env) {
  const record = await access(email, env);
  return record ? (record.all ? [] : offersFor(keysOf(record))) : null;
}

async function push(request, env, url) {
  if (url.pathname === '/api/push/key') return json({ key: env.VAPID_PUBLIC_KEY });
  if (url.pathname === '/api/push/next') {
    // O id é o resumo do endereço secreto do aparelho; a mensagem não traz dados da pessoa.
    const id = url.searchParams.get('id') || '';
    const sub = /^[\w-]{43}$/.test(id) ? await env.MEMBERS.get(`p:${id}`, 'json') : null;
    return json(sub?.msg || {});
  }
  if (url.pathname !== '/api/push/subscribe' || !['POST', 'DELETE'].includes(request.method)) return json({ ok: false }, 404);
  if (request.headers.get('origin') !== url.origin) return json({ ok: false }, 403);
  const current = await session(request, env);
  if (!current) return json({ ok: false }, 401);
  const body = await request.json().catch(() => null);
  if (!endpointValido(body?.endpoint)) return json({ ok: false, error: 'endpoint' }, 400);
  const id = await idDe(body.endpoint);
  const previous = await env.MEMBERS.get(`p:${id}`, 'json');
  if (request.method === 'DELETE') {
    if (previous?.email === current.email) await env.MEMBERS.delete(`p:${id}`);
    return json({ ok: true });
  }
  const sub = { count: 0, created: Date.now(), ...previous, email: current.email, endpoint: body.endpoint };
  if (previous) { await env.MEMBERS.put(`p:${id}`, JSON.stringify(sub)); return json({ ok: true }); }
  // Confirmação na hora, para a pessoa ver que ficou ativo (não conta para o limite).
  const sent = await enviar(id, sub, { title: 'Notificações ativadas', body: 'Só te avisamos de vez em quando, com preços de membro.', url: '/panel/', tag: 'ola' }, env);
  return json({ ok: true, sent });
}

// dentro do export default:
  async scheduled(_event, env, ctx) {
    ctx.waitUntil(rotina(env, (email) => ofertasDe(email, env)).then((n) => console.log('push enviados', n)));
  },
// no fetch: if (url.pathname.startsWith('/api/push/')) return push(request, env, url);
