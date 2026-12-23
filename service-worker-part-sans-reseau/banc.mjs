// Part de ressources servies sans réseau par un Service Worker : indicateurs lus dans la page contre le worker et le serveur.
import { chromium, webkit } from 'playwright';
import http from 'node:http';
import { writeFileSync } from 'node:fs';
const PASSAGES = +(process.env.PASSAGES || 5), DELAI = 200, NB = 10;
const STRATEGIES = ['cache-d-abord', 'reseau-d-abord', 'revalidation', 'reseau-seul', 'relais', 'mixte'];
const SW = `const S = new URL(location).searchParams.get('s'), C = 'c-' + S;
self.addEventListener('install', (e) => e.waitUntil(skipWaiting())); self.addEventListener('activate', (e) => e.waitUntil(clients.claim()));
const vu = {}; self.addEventListener('message', (e) => e.ports[0].postMessage(vu));
const net = async (r, garde) => { const x = await fetch(r); if (garde) (await caches.open(C)).put(r, x.clone()); return x; };
self.addEventListener('fetch', (e) => { const u = new URL(e.request.url); if (!u.pathname.startsWith('/r/')) return;
  const n = +u.pathname.match(/(\\d+)\\.js/)[1]; const mode = S === 'mixte' ? (n < 5 ? 'cache-d-abord' : 'reseau-seul') : S;
  if (mode === 'relais') { vu[u.pathname] = 'reseau'; e.respondWith(fetch(e.request)); return; }
  e.respondWith((async () => { const enCache = await caches.match(e.request); const dit = (o, x) => { vu[u.pathname] = o; return x; };
    if (mode === 'cache-d-abord') return enCache ? dit('cache', enCache) : dit('reseau', await net(e.request, true));
    if (mode === 'reseau-d-abord') { try { return dit('reseau', await net(e.request, true)); } catch { return dit('cache', enCache); } }
    if (mode === 'revalidation') { const suite = net(e.request, true); if (enCache) { e.waitUntil(suite); return dit('cache', enCache); } return dit('reseau', await suite); }
    return dit('reseau', await net(e.request, false)); })()); });`;
let journal = [];
const srv = http.createServer((q, r) => { const u = new URL(q.url, 'http://x');
  if (u.pathname === '/sw.js') { r.writeHead(200, { 'content-type': 'text/javascript', 'service-worker-allowed': '/' }); return r.end(SW); }
  if (u.pathname.startsWith('/r/')) { journal.push(u.pathname); return setTimeout(() => { r.writeHead(200, { 'content-type': 'text/javascript', 'cache-control': 'no-store' }); r.end(`/* ${'x'.repeat(5000)} */`); }, DELAI); }
  if (u.pathname === '/favicon.ico') { r.writeHead(204); return r.end(); }
  const s = u.searchParams.get('s'); r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
  r.end(`<!doctype html><title>banc-sw</title><p>${s}</p><script>navigator.serviceWorker.register('/sw.js?s=${s}')</script>${Array.from({ length: NB }, (_, i) => `<script defer src="/r/${s}-${i}.js"></script>`).join('')}`); });
await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const O = `http://localhost:${srv.address().port}`;
const res = { date: new Date().toISOString(), passages: PASSAGES, moteurs: {}, mesures: [] };
const MOTEUR = process.env.MOTEUR || 'chrome';   // un processus par moteur : le journal du serveur reste propre à chacun
await Promise.all([['chrome', () => chromium.launch({ channel: 'chrome' })], ['webkit', () => webkit.launch()]].filter(([m]) => m === MOTEUR).map(async ([m, l]) => { const n = await l(); res.moteurs[m] = n; }));
for (const [m, nav] of Object.entries(res.moteurs)) { for (let p = 1; p <= PASSAGES; p++) for (const s of STRATEGIES) {
  const ctx = await nav.newContext(), page = await ctx.newPage(); page.setDefaultTimeout(15000);
  await page.goto(`${O}/?s=${s}`); await page.waitForFunction(() => navigator.serviceWorker.controller); await page.goto(`${O}/?s=${s}`); await page.waitForTimeout(600);   // 2e chargement : remplit le cache
  journal = []; await page.goto(`${O}/?s=${s}`); await page.waitForTimeout(600); const recues = journal.length;
  const l = await page.evaluate(async () => { const vu = await new Promise((r) => { const c = new MessageChannel(); c.port1.onmessage = (e) => r(e.data); navigator.serviceWorker.controller.postMessage(0, [c.port2]); });
    return Promise.all(performance.getEntriesByType('resource').filter((e) => /\/r\//.test(e.name)).map(async (e) => ({ ref: vu[new URL(e.name).pathname], ws: e.workerStart > 0, ts: e.transferSize, ebs: e.encodedBodySize, cm: !!(await caches.match(e.name)), src: e.workerFinalSourceType ?? null, d: Math.round(e.responseStart - e.workerStart) }))); });
  res.mesures.push({ moteur: m, passage: p, strategie: s, recues, n: l.length, intercepte: l.filter((x) => x.ws).length, reference: l.filter((x) => x.ref === 'cache').length, transferSize: l.filter((x) => x.ts === 0 && x.ebs > 0).length, cachesMatch: l.filter((x) => x.cm).length, source: [...new Set(l.map((x) => x.src))].join(','), duree: l.map((x) => x.d).sort((a, b) => a - b)[NB / 2] });
  await ctx.close(); } }
for (const k of Object.keys(res.moteurs)) { const n = res.moteurs[k]; res.moteurs[k] = n.version(); await n.close(); }
srv.close(); writeFileSync(new URL(`./brut/${MOTEUR}.json`, import.meta.url), JSON.stringify(res, null, 1)); console.log(`écrit : ${res.mesures.length} mesures`, res.moteurs); process.exit(0);
