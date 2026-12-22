// TA7OZY UV-5R Mini PWA: internet varsa HTTP onbellegini atlayip her zaman en gunceli alir, yoksa onbellekten acar.
const CACHE = 'ta7ozy-uv5r-v10';
const ASSETS = ['./', './index.html', './telsiz.html', './kitapcik.html', './manifest.json', './telsiz.webmanifest', './kitapcik.webmanifest', './icon-192.png', './icon-512.png', './telsiz-icon-192.png', './telsiz-icon-512.png', './kitapcik-icon-192.png', './kitapcik-icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(ASSETS.map(u => fetch(u, { cache: 'no-store' }).then(r => r.ok ? c.put(u, r) : null).catch(() => {})))).catch(() => {}));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  const isOwn = url.origin === self.location.origin;
  e.respondWith(
    fetch(e.request, isOwn ? { cache: 'no-store' } : undefined).then(res => {
      if (res && res.ok && isOwn) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(e.request, copy)).catch(() => {});
      }
      return res;
    }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match('./telsiz.html')))
  );
});
