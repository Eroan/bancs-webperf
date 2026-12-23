// mesure.mjs <réseau> <port de base> <passages> : mobile émulé, un profil neuf sur disque par page (dans un contexte Playwright isolé, `preconnect` reste sans effet ; dans un profil réutilisé, Chrome préouvre de lui-même les origines déjà vues), page chargée 3 s après le lancement, ordre tiré au sort
import { chromium } from 'playwright'; import { readFileSync, mkdtempSync, rmSync } from 'node:fs'; import { tmpdir } from 'node:os';
const [, , reseau, port, P] = process.argv; const V = JSON.parse(readFileSync(`.tmp/${reseau}/variantes.json`));
let version = '';
const t = async (v) => {
  const profil = mkdtempSync(`${tmpdir()}/banc-preco-`); const c = await chromium.launchPersistentContext(profil, { channel: 'chrome', headless: true, args: ['--ignore-certificate-errors'], ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true });
  const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || 'texte').split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  version = (await cdp.send('Browser.getVersion')).product.split('/')[1]; await p.waitForTimeout(3000);
  const Q = {}; let zero; // les ressources demandées par la feuille d'un autre domaine manquent dans Resource Timing : lecture par CDP
  cdp.on('Network.requestWillBeSent', (e) => { if (e.type === 'Document') zero = e.timestamp; Q[e.requestId] = { url: e.request.url }; });
  cdp.on('Network.responseReceived', (e) => { if (Q[e.requestId]) Q[e.requestId].t = e.response.timing; }); cdp.on('Network.loadingFinished', (e) => { if (Q[e.requestId]) Q[e.requestId].fin = e.timestamp; });
  await cdp.send('Network.enable'); const x = (q) => { const e = Object.values(Q).find((k) => q.test(k.url) && k.fin); return e ? { connexion: e.t.connectStart < 0 ? 0 : Math.round(e.t.connectEnd - e.t.connectStart), envoi: Math.round((e.t.requestTime - zero) * 1000 + e.t.sendStart), fin: Math.round((e.fin - zero) * 1000) } : null; };
  await p.goto(`https://localhost:${port}/${v}.html`, { waitUntil: 'load', timeout: 60000 }); const attendu = v.startsWith('police') ? /p\.woff2/ : /hero/;
  for (let i = 0; i < 300 && !x(attendu); i++) await p.waitForTimeout(50); await p.waitForTimeout(400);
  const r = await p.evaluate(() => ({ proto: performance.getEntriesByType('navigation')[0].nextHopProtocol, froide: performance.getEntriesByType('navigation')[0].connectEnd - performance.getEntriesByType('navigation')[0].connectStart > 50, fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1] }));
  await c.close(); rmSync(profil, { recursive: true, force: true }); return { ...r, hero: x(/hero/), police: x(/p\.woff2/), feuille: x(/police-.*css/) }; };
for (let i = 0; i < +P; i++) for (const v of V.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, v, ...(await t(v)) }));
console.error('chrome ' + version);
