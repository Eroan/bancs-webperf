// moteurs.mjs <réseau> <port> <passages> : mêmes pages dans trois moteurs, un port de 127.0.0.1 par « domaine » tiers (pages du dossier /p/)
import https from 'node:https';
import { chromium, firefox, webkit } from 'playwright';
const [, , reseau, port, P] = process.argv;
const M = { chrome: await chromium.launch({ channel: 'chrome', headless: true }), firefox: await firefox.launch({ headless: true }), webkit: await webkit.launch({ headless: true }) };
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 90000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const t = async (m, cas) => { const c = await M[m].newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, ignoreHTTPSErrors: true, ...(m === 'firefox' ? {} : { isMobile: true }) }); const p = await c.newPage(); await p.goto(`https://127.0.0.1:${port}/p/${cas}.html`, { waitUntil: 'load', timeout: 120000 }); await p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length && document.querySelector('img')?.complete, null, { timeout: 60000 }); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const R = performance.getEntriesByType('resource'), h = R.find((e) => /hero/.test(e.name)), T = R.filter((e) => /\/t\d+\.js/.test(e.name)); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), photoDemandee: Math.round(h.requestStart), photo: Math.round(h.responseEnd), scripts: window.__n ?? 0, tiersDemandes: T.map((e) => Math.round(e.requestStart)).sort((a, b) => a - b), tiersPremierOctet: T.map((e) => Math.round(e.responseStart)).sort((a, b) => a - b) }; }); await c.close(); return r; };
const C = ['0-0', '500-10', '2000-10', '0-0-tard', '500-10-tard', '2000-10-tard'].flatMap((c) => Object.keys(M).map((m) => [m, c]));
for (const m of Object.keys(M)) await t(m, '0-0');
for (let i = 0; i < +P; i++) for (const [m, cas] of C.toSorted(() => Math.random() - .5)) { const attente = await libre(); console.log(JSON.stringify({ reseau, moteur: m, cas, attente, ...(await t(m, cas)) })); }
console.error(Object.entries(M).map(([m, b]) => m + ' ' + b.version()).join(', ')); for (const b of Object.values(M)) await b.close();
