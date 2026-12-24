// mesure.mjs <port> <passages> : WebKit de Playwright, première visite, ordre tiré au sort
import https from 'node:https';
import { webkit } from 'playwright';
const [, , port, P] = process.argv; const b = await webkit.launch({ headless: true });
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 60000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const t = async (cas) => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, ignoreHTTPSErrors: true }); const p = await c.newPage(); await p.goto((cas.startsWith('clair') ? `http://127.0.0.1:${+port + 1}` : `https://127.0.0.1:${port}`) + `/${cas}.html`, { waitUntil: 'load', timeout: 60000 }); await p.waitForFunction(() => window.__b && performance.getEntriesByName('first-contentful-paint').length); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const R = performance.getEntriesByType('resource'), s = R.find((e) => /tiers/.test(e.name)); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), debut: Math.round(s.startTime), fin: Math.round(s.responseEnd), feuille: Math.round(R.find((e) => /s\.css/.test(e.name)).responseEnd) }; }); await c.close(); return r; };
const C = ['clair', 'h1', 'h2'].flatMap((k) => ['sans', 'avec', 'crossorigin'].flatMap((n) => [0, 600].map((m) => `${k}-${n}-${m}`))).concat(['clair', 'h1', 'h2'].flatMap((k) => ['sans', 'avec'].map((n) => `${k}-${n}-tard`)));
await t(C[0]); for (let i = 0; i < +P; i++) for (const cas of C.toSorted(() => Math.random() - .5)) { const attente = await libre(); console.log(JSON.stringify({ cas, attente, ...(await t(cas)) })); }
console.error('webkit ' + b.version()); await b.close();
