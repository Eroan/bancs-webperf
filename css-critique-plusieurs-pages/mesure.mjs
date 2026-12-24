// mesure.mjs <réseau> <port> <passages> <ralentissement processeur> : une visite = trois pages dans le même contexte, cache HTTP actif
import { chromium } from 'playwright'; import { readFileSync } from 'node:fs';
const [, , reseau, port, P, cpu] = process.argv; const { visites } = JSON.parse(readFileSync('.tmp/www/variantes.json'));
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-certificate-errors'] });
const visite = async (v) => {
  const c = await b.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: +cpu });
  await p.addInitScript(() => { window.__l = []; window.__c = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), e.url.split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { __c += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  const R = [];
  for (const nom of visites[v]) {
    await p.goto(`https://localhost:${port}/${nom}.html`, { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(300);
    R.push(await p.evaluate(() => { const r = performance.getEntriesByType('resource'), n = performance.getEntriesByType('navigation')[0], css = r.find((x) => /\.css/.test(x.name)); return { proto: n.nextHopProtocol, html: n.encodedBodySize, connexion: Math.round(n.connectEnd - n.connectStart), css: css ? css.transferSize : -1, js: r.find((x) => /app/.test(x.name)).transferSize, fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], cls: +__c.toFixed(4) }; }));
  }
  await c.close(); return R; };
const V = Object.keys(visites); await visite(V[0]);
for (let i = 0; i < +P; i++) for (const v of V.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, v, pages: await visite(v) }));
console.error('chrome ' + b.version()); await b.close();
