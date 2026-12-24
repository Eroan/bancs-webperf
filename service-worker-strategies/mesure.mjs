// mesure.mjs <réseau> <port> <passages> <spki> : seconde visite, service worker actif ou arrêté
import https from 'node:https'; import { chromium } from 'playwright';
const [, , reseau, port, P, spki] = process.argv, H = 'www.a.banc.test';
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP *.banc.test 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', servername: H, headers: { host: H }, port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return; if (Date.now() - d > 90000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const attendu = { muet: 0, relais: 0, statiques: 4, 'statiques-court': 4, reseau: 4, 'reseau-precharge': 4, cache: 5 };
const pret = async (p, n, qui) => { for (let i = 0; ; i++) { const ok = await p.evaluate(async (n) => { const r = await navigator.serviceWorker.ready; const k = await caches.has('v1') ? (await (await caches.open('v1')).keys()).length : -1; return r.active?.state === 'activated' && !!navigator.serviceWorker.controller && k >= n; }, n); if (ok) return; if (i > 200) throw new Error(qui + ' : service worker jamais prêt'); await p.waitForTimeout(200); } };
const t = async (v, etat) => {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage(); const s = await c.newCDPSession(p); const u = `https://${H}:${port}/${v}/`;
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || 'texte').split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  await p.goto(u + 'a.html', { waitUntil: 'load', timeout: 120000 }); if (v in attendu) await pret(p, attendu[v], v);
  await p.waitForTimeout(600); await p.goto('about:blank'); if (etat === 'arrete') { await s.send('ServiceWorker.enable'); await s.send('ServiceWorker.stopAllWorkers'); await p.waitForTimeout(400); }
  await libre(); const debut = Date.now() / 1000;
  await p.goto(u + 'b.html', { waitUntil: 'load', timeout: 120000 }); await p.waitForFunction(() => window.__l?.at(-1)?.[1] === 'hero.jpg', null, { timeout: 60000 }); await p.waitForTimeout(200);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), f = R.find((e) => /s\.css/.test(e.name)); return { controle: !!navigator.serviceWorker.controller, workerStart: Math.round(n.workerStart), demarrage: n.workerStart ? Math.round(n.fetchStart - n.workerStart) : null, premierOctet: Math.round(n.responseStart), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], feuille: Math.round(f.responseEnd - f.startTime), load: Math.round(n.loadEventStart) }; });
  const fin = Date.now() / 1000; await c.close(); return { ...r, debut, fin }; };
const C = ['sans', 'court', ...Object.keys(attendu)].flatMap((v) => v in attendu ? [[v, 'actif'], [v, 'arrete']] : [[v, 'sans']]);
await t('sans', 'sans'); for (let i = 0; i < +P; i++) for (const [v, etat] of C.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, v, etat, ...(await t(v, etat)) }));
console.error('chrome ' + b.version()); await b.close();
