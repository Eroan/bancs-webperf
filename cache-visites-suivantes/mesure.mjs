// mesure.mjs <réseau> <port> <passages> <spki> : première page, page suivante dans la foulée, retour connexion fermée, rechargement
import https from 'node:https'; import { chromium } from 'playwright'; import { readFileSync, statSync } from 'node:fs';
const [, , reseau, port, P, spki] = process.argv; const LOG = `.tmp/log-${reseau}/nginx.log`; const S = `https://www.banc.test:${port}`;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP *.banc.test 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', servername: 'www.banc.test', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 90000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const POL = ['un-an', 'immutable', 'revalide', 'sans-validateur', 'no-store', 'sans-en-tete-ancien'];
const visite = async (cas) => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push(Math.round(e.startTime)))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  const etape = async (nom, aller) => { const o = statSync(LOG).size; await aller(); await p.waitForFunction(() => window.__l?.length && performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 }); await p.waitForTimeout(400);
    const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0]; return { ttfb: Math.round(n.responseStart), connexion: Math.round(n.connectEnd - n.connectStart), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1), load: Math.round(n.loadEventEnd) }; });
    const L = readFileSync(LOG).subarray(o).toString().split('\n').filter(Boolean).map((x) => x.split(' ')).filter((x) => x[2].includes('/f/')); const k = (s) => L.filter((x) => x[0] === s).length;
    console.log(JSON.stringify({ reseau, cas, etape: nom, ...r, pleines: k('200'), revalidees: k('304'), octets: L.reduce((s, x) => s + +x[1], 0) })); };
  const aller = (n) => () => p.goto(`${S}/${cas}/p${n}.html`, { waitUntil: 'load', timeout: 120000 });
  await etape('premiere', aller(1)); await etape('suivante', aller(2)); await p.goto('about:blank'); await p.waitForTimeout(3600); await libre(); await etape('retour', aller(3)); await etape('rechargement', () => p.reload({ waitUntil: 'load', timeout: 120000 })); await c.close(); };
for (let i = 0; i < +P; i++) for (const cas of POL.toSorted(() => Math.random() - .5)) { await libre(); await visite(cas); }
console.error('chrome ' + b.version()); await b.close();
