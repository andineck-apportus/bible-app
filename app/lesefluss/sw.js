// Lesen ohne Netz (docs/PAKETE.md). Dieser Dienst lädt nichts von sich aus: Er behält, was die Seite holt, und gibt es heraus, wenn das Netz fehlt.
// Speicher: …seite (die Seite selbst), …gelesen (Besuchtes), …offline (auf Wunsch geladen, app/lesefluss/offline.js), …nc (nicht kommerzielle Pakete n/, immer getrennt).
'use strict';
const VOR = '__SPEICHER__', BASIS = new URL('./', self.location).href;
const relativ = u => u.href.startsWith(BASIS) ? u.pathname.slice(new URL(BASIS).pathname.length) : null;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil((async () => {   // Speicher eines früheren Aufbaus der Pakete passen nicht mehr
  for (const n of await caches.keys()) if (/^level\d+-/.test(n) && !n.startsWith(VOR)) await caches.delete(n);
  await self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url), p = relativ(u);
  if (q.method !== 'GET' || p === null || q.headers.has('x-offline')) return;   // x-offline: die Seite legt es selbst ab
  if (q.mode === 'navigate') { if (p === '' || p === 'index.html') e.respondWith(seite(e)); return; }
  if (u.searchParams.has('v')) e.respondWith(paket(e, p));
});

// Die Seite: immer zuerst aus dem Netz, damit eine neue Fassung sofort gilt. Antwortet es nicht in vier Sekunden, kommt die gespeicherte.
async function seite(e) {
  const c = await caches.open(VOR + 'seite'), alt = await c.match(BASIS);
  const netz = fetch(e.request).then(async r => { if (r.ok) await c.put(BASIS, r.clone()).catch(() => {}); return r; });
  e.waitUntil(netz.catch(() => {}));
  return alt ? Promise.race([netz.catch(() => alt), new Promise(ja => setTimeout(() => ja(alt), 4000))]) : netz;
}
// Pakete und Schrift tragen ihre Fassung in der Adresse (?v=…). Dieselbe Adresse heisst derselbe Inhalt: gespeichert geht vor.
// Fehlt das Netz, gilt die frühere Fassung; sie wird erst gelöscht, wenn die neue da ist.
async function paket(e, p) {
  const da = await caches.match(e.request, {ignoreVary: true});
  if (da) return da;
  const frueher = () => caches.match(e.request, {ignoreVary: true, ignoreSearch: true});
  let r; try { r = await fetch(e.request); } catch (x) { const f = await frueher(); if (f) return f; throw x; }
  if (r.status >= 500) return await frueher() || r;
  if (r.ok) { const k = r.clone(); e.waitUntil((async () => {
    const c = await caches.open(VOR + (p.startsWith('n/') ? 'nc' : 'gelesen'));
    await c.put(e.request, k);
    for (const x of await c.keys(e.request, {ignoreSearch: true, ignoreVary: true})) if (x.url !== e.request.url) await c.delete(x);
  })().catch(() => {})); }
  return r;
}
