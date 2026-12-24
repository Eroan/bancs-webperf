// pages.mjs <réseau> <port> <passages> <spki> : photo de premier écran et galerie de 24 photos, par format, Chrome aux réglages d'usine
import https from 'node:https'; import { chromium } from 'playwright';
const [, , reseau, port, P, spki] = process.argv; const S = `https://www.banc.test:${port}`;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP *.banc.test 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', servername: 'www.banc.test', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return; if (Date.now() - d > 90000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const t = async (page, format) => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true }); const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), Math.round(e.loadTime), e.url]))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  await p.goto(`${S}/${page}-${format}.html`, { waitUntil: 'load', timeout: 120000 }); await p.waitForFunction(() => window.__l.some((x) => x[2]), null, { timeout: 30000 }); await p.waitForTimeout(500);
  const r = await p.evaluate(() => { const l = __l.at(-1); return { lcp: l[0], recue: l[1], load: Math.round(performance.getEntriesByType('navigation')[0].loadEventEnd), octets: performance.getEntriesByType('resource').reduce((s, x) => s + x.encodedBodySize, 0) }; }); await c.close(); console.log(JSON.stringify({ reseau, page, format, ...r })); };
await libre(); for (let i = 0; i < +P; i++) for (const [a, f] of ['photo', 'galerie'].flatMap((a) => ['jpeg', 'webp', 'avif', 'jxl'].map((f) => [a, f])).toSorted(() => Math.random() - .5)) { await libre(); await t(a, f); }
console.error('chrome ' + b.version()); await b.close();
