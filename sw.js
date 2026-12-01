/* Dovira service worker: network-first, so deploys show up without Ctrl+F5.
   Cached copies are used only when the user is offline. */
const CACHE = 'dovira-v2'; // optional: bump on deploys; old caches are deleted on activate
const CORE = ['./', './index.html', './manifest.json', './images/icon.svg'];

self.addEventListener('install', e => {
  self.skipWaiting(); // activate the new version right away
  e.waitUntil(
    caches.open(CACHE).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => {}))))
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim()) // take over open tabs immediately
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    fetch(req)
      .then(res => {
        if (res.ok && res.type === 'basic' && res.status === 200) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.match(req).then(r => r || caches.match('./index.html')))
  );
});