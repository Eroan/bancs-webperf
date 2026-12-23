// Initiateur (protocole DevTools) d'images posées par script, avec et sans scheduler.yield(), selon la provenance de la réponse.
import { chromium } from 'playwright';
import http from 'node:http';
import { writeFileSync } from 'node:fs';
const PASSAGES = +(process.env.PASSAGES || 5);
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
const APP = `const poser = (nom) => {
  const i = new Image(); i.src = '/img/' + nom + '.png'; document.body.append(i); };
poser('direct');
(async () => { await scheduler.yield(); poser('yield-premier-niveau'); })();
(async () => { await new Promise((r) => setTimeout(r, 0)); poser('promesse-setTimeout'); })();
addEventListener('DOMContentLoaded', async () => { await scheduler.yield(); poser('yield-domcontentloaded'); });
addEventListener('load', async () => { await scheduler.yield(); poser('yield-load'); });
addEventListener('load', () => poser('ecouteur-load'));
`;
const CAS = ['direct', 'promesse-setTimeout', 'ecouteur-load', 'yield-premier-niveau', 'yield-domcontentloaded', 'yield-load'];
const srv = http.createServer((q, r) => { const u = q.url;
  if (u.startsWith('/img/')) { r.writeHead(200, { 'content-type': 'image/png', 'cache-control': 'public, max-age=3600' }); return r.end(PNG); }
  if (u === '/app.js') { r.writeHead(200, { 'content-type': 'text/javascript', 'cache-control': 'public, max-age=3600' }); return r.end(APP); }
  if (u === '/favicon.ico') { r.writeHead(204); return r.end(); }
  r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
  r.end(u === '/vide' ? '<!doctype html><title>vide</title>' : '<!doctype html>\n<title>banc-initiateur</title>\n<body>\n<p>images posées par script</p>\n<script src="/app.js"></script>\n'); });
await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const O = `http://localhost:${srv.address().port}`;
const res = { date: new Date().toISOString(), passages: PASSAGES, mesures: [] };
const nav = await chromium.launch({ channel: 'chrome' }); res.chrome = nav.version();
async function charger(page, debug, sansCache, action) {
  const c = await page.context().newCDPSession(page), vu = {}, id = {};
  await c.send('Network.enable'); await c.send('Network.setCacheDisabled', { cacheDisabled: sansCache });
  if (debug) { await c.send('Debugger.enable'); await c.send('Debugger.setAsyncCallStackDepth', { maxDepth: 32 }); }
  c.on('Network.requestWillBeSent', (e) => { const m = e.request.url.match(/\/img\/(.+)\.png/); if (!m) return; id[e.requestId] = m[1]; let s = e.initiator.stack, haut = null; while (s && !haut) { haut = s.callFrames[0] || null; s = s.parent; }
    vu[m[1]] = { type: e.initiator.type, ou: haut ? `${haut.url.split('/').pop()}:${haut.lineNumber + 1}` : e.initiator.url ? `document:${(e.initiator.lineNumber ?? -1) + 1}` : '', source: 'réseau' }; });
  c.on('Network.requestServedFromCache', (e) => { if (id[e.requestId]) vu[id[e.requestId]].source = 'cache mémoire'; });
  c.on('Network.responseReceived', (e) => { if (id[e.requestId] && e.response.fromDiskCache && vu[id[e.requestId]].source === 'réseau') vu[id[e.requestId]].source = 'cache disque'; });
  await action(); await page.waitForTimeout(400); await c.detach(); return vu;
}
for (let p = 1; p <= PASSAGES; p++) for (const debug of [true, false]) {
  const ctx = await nav.newContext(); let page = await ctx.newPage(); const url = `${O}/`;
  const note = (chargement, vu) => { for (const k of CAS) res.mesures.push({ passage: p, debug, chargement, cas: k, ...(vu[k] || { type: 'ABSENTE', ou: '', source: '' }) }); };
  note('premier chargement', await charger(page, debug, false, () => page.goto(url, { waitUntil: 'load' })));
  note('rechargement du même onglet', await charger(page, debug, false, () => page.reload({ waitUntil: 'load' })));
  await page.goto(`${O}/vide`); note('retour par navigation, même onglet', await charger(page, debug, false, () => page.goto(url, { waitUntil: 'load' })));
  await page.close(); page = await ctx.newPage(); note('nouvel onglet', await charger(page, debug, false, () => page.goto(url, { waitUntil: 'load' })));
  note('rechargement, cache désactivé', await charger(page, debug, true, () => page.reload({ waitUntil: 'load' })));
  await ctx.close();
}
await nav.close(); srv.close(); writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify(res, null, 1)); console.log(`écrit : ${res.mesures.length} relevés, Chrome ${res.chrome}`); process.exit(0);
