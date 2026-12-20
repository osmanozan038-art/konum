// Uygulama olarak kurulabilmesi icin; her seferinde agdan alir (sayfa guncel kalir).
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => e.respondWith(fetch(e.request)));
