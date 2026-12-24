// mesure.mjs : première visite, mêmes balises de head dans huit ordres, deux serveurs, ordre des visites tiré au sort
import https from 'node:https';
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', `--origin-to-force-quic-on=localhost:${portb}`, '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async () => { const c = await b.newContext(MOBILE); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__t = 0; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop().slice(0, 20), e.element?.tagName ?? '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { __t += e.duration - 50; })).observe({ type: 'longtask', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
// Ligne libre avant chaque visite : deux sondes HTTPS de suite sous 1,2 fois la durée au repos.
const sonde = (port) => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', servername: 'localhost', headers: { host: 'localhost:' + port }, port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const libre = async (port, base) => { const d = Date.now(); let n = 0; for (;;) { n = await sonde(port) < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 60000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const repos = async (port) => Math.min(await sonde(port), await sonde(port), await sonde(port));
const t = async (cas, port) => { const [c, p] = await ouvre(); await p.goto(`https://localhost:${port}/${cas}.html`, { waitUntil: 'load', timeout: 120000 }); await peint(p); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), x = (q) => Math.round(Math.max(-1, ...R.filter((k) => q.test(k.name)).map((k) => k.responseEnd))); const d = (q) => Math.round(R.find((k) => q.test(k.name)).startTime); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], balise: __l.at(-1)[2], load: Math.round(n.loadEventStart), dcl: Math.round(n.domContentLoadedEventStart), longues: Math.round(__t), cls: +__cls.toFixed(4), feuilles: x(/s\d\.css/), sync: x(/\/sync\.js/), async: x(/\/async\.js/), proto: [...new Set([n, ...R].map((k) => k.nextHopProtocol))].join('+'), image: x(/hero/), police: x(/woff2/), debutFeuille: d(/s0\.css/), scripts: window.__js, demandes: R.length }; }); await c.close(); return r; };
const C = ['capo', 'capo-image-apres-css', 'capo-image-async-apres-css', 'styles-avant-script', 'cms', 'inverse', 'capo-gros-json-fin', 'gros-json-devant'];
const V = [['nginx', port, await repos(port)], ['caddy-h3', portb, await repos(portb)]]; for (const [s, q, d] of V) { if (d > 1e4) throw new Error('serveur injoignable ' + s); await t('capo', q); console.error(`sonde ${reseau} ${s} : ${Math.round(d)} ms ligne libre`); }
for (let i = 0; i < +P; i++) for (const [cas, [serveur, q, d]] of hasard(C.flatMap((c) => V.map((v) => [c, v])))) { const attente = await libre(q, d); console.log(JSON.stringify({ reseau, serveur, cas, attente, ...(await t(cas, q)) })); }
console.error('chrome ' + b.version()); await b.close();
