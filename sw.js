const CACHE = 'baddies-v16';
const ARCHIVOS = ['./', 'index.html', 'manifest.json', 'logo.png', 'icon-192.png', 'icon-512.png', 'logo-ig.png', 'dmserif.woff2', 'quicksand-500.woff2', 'quicksand-600.woff2', 'quicksand-700.woff2', 'mano-0.webp', 'mano-1.webp', 'mano-2.webp', 'mano-3.webp', 'mano-4.webp', 'mano-5.webp'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARCHIVOS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Primero red (para recibir actualizaciones), si no hay internet usa la copia guardada
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request).then(r => { const copia = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copia)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('index.html')))
  );
});
