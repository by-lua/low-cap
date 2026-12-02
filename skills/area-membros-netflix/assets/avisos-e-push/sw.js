// Service worker só para notificações (não guarda páginas em cache).
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('push', (event) => event.waitUntil((async () => {
  let msg = null;
  try {
    const sub = await self.registration.pushManager.getSubscription();
    const hash = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(sub.endpoint));
    const id = btoa(String.fromCharCode(...new Uint8Array(hash))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    msg = await (await fetch(`/api/push/next?id=${id}`, { cache: 'no-store' })).json();
  } catch { /* sem rede: mostra o aviso genérico */ }
  await self.registration.showNotification(msg?.title || 'Novidades na tua área', {
    body: msg?.body || 'Entra para ver.', icon: '/panel/icone-192.png', badge: '/panel/icone-192.png',
    tag: msg?.tag || 'oferta', data: { url: msg?.url || '/panel/' },
  });
})()));
self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  event.waitUntil((async () => {
    const url = new URL(event.notification.data?.url || '/panel/', self.location.origin).href;
    const [aberta] = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
    if (aberta) { await aberta.focus(); return aberta.navigate(url).catch(() => self.clients.openWindow(url)); }
    return self.clients.openWindow(url);
  })());
});
