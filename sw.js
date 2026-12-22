// TA7OZY UV-5R Mini PWA: internet varsa gunceli alir ve onbellege yazar, internet yoksa onbellekten acar.
const CACHE = 'ta7ozy-uv5r-v8';
const ASSETS = ['./', './index.html', './telsiz.html', './kitapcik.html', './manifest.json', './telsiz.webmanifest', './kitapcik.webmanifest', './icon-192.png', './icon-512.png', './telsiz-icon-192.png', './telsiz-icon-512.png', './kitapcik-icon-192.png', './kitapcik-icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).catch(() => {}));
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
  e.respondWith(
    fetch(e.request).then(res => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(e.request, copy)).catch(() => {});
      }
      return res;
    }).catch(() => caches.match(e.request).then(r => r || caches.match('./telsiz.html')))
  );
});
