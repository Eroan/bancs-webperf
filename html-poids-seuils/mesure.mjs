// mesure.mjs : première visite, treize poids de HTML, ordre tiré au sort
import https from 'node:https';
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async () => { const c = await b.newContext(MOBILE); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__t = 0; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop().slice(0, 20), e.element?.tagName ?? '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { __t += e.duration - 50; })).observe({ type: 'longtask', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
// Ligne libre avant chaque visite : deux sondes HTTPS de suite sous 1,2 fois la durée au repos.
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 60000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const t = async (cas) => { const [c, p] = await ouvre(); await p.goto(`https://localhost:${port}/${cas}.html`, { waitUntil: 'load', timeout: 120000 }); await peint(p); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), x = (q) => Math.round(Math.max(-1, ...R.filter((k) => q.test(k.name)).map((k) => k.responseEnd))); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], balise: __l.at(-1)[2], load: Math.round(n.loadEventStart), dcl: Math.round(n.domContentLoadedEventStart), longues: Math.round(__t), cls: +__cls.toFixed(4), premier: Math.round(n.responseStart), html: Math.round(n.responseEnd), transfere: n.encodedBodySize, decode: n.decodedBodySize, feuille: x(/s\.css/), image: x(/hero/), noeuds: document.getElementsByTagName('*').length }; }); await c.close(); return r; };
const C = ['temoin', ...['balises', 'donnees', 'styles-tete'].flatMap((k) => [20, 50, 90, 190].map((n) => `${k}-${n}`))]; await t(C[0]); console.error(`sonde ${reseau} : ${Math.round(base)} ms ligne libre`);
for (let i = 0; i < +P; i++) for (const cas of hasard(C)) { const attente = await libre(); console.log(JSON.stringify({ reseau, cas, attente, ...(await t(cas)) })); }
console.error('chrome ' + b.version()); await b.close();
