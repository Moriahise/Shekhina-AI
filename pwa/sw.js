const shell = ['/', '/app.js', '/icon.svg', '/manifest.webmanifest'];
const cacheName = 'shekhina-pilot-shell-v5';
self.addEventListener('install', event => {
  event.waitUntil(caches.open(cacheName).then(cache => cache.addAll(shell)));
});
self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);
  if (event.request.method === 'GET' && url.origin === self.location.origin && shell.includes(url.pathname)) {
    event.respondWith(fetch(event.request).catch(() => caches.match(url.pathname)));
  }
});

self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys
    .filter(key => key.startsWith('shekhina-pilot-shell-') && key !== cacheName)
    .map(key => caches.delete(key)))));
});
