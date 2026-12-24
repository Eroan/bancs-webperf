// mesure.mjs <réseau> <port> <passages> <ralentissement processeur> : mobile émulé, contexte neuf, ordre tiré au sort
import { chromium } from 'playwright'; import { readFileSync } from 'node:fs';
const [, , reseau, port, P, cpu] = process.argv;
let { variantes } = JSON.parse(readFileSync('.tmp/www/variantes.json')); if (process.env.SEULES) variantes = process.env.SEULES.split(',');
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-certificate-errors'] });
const t = async (nom) => {
  const c = await b.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage();
  if (+cpu > 1) await (await c.newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +cpu });
  await p.addInitScript(() => { window.__l = []; window.__c = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), e.url.split('/').pop() || e.element?.tagName || '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { __c += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  await p.goto(`https://localhost:${port}/${nom}.html`, { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(250);
  const r = await p.evaluate(() => { const R = performance.getEntriesByType('resource'), fin = (m) => Math.round(Math.max(0, ...R.filter((x) => m.test(x.name)).map((x) => x.responseEnd))); const h = R.find((x) => /hero/.test(x.name));
    return { proto: performance.getEntriesByType('navigation')[0].nextHopProtocol, large: innerWidth, fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], cls: +__c.toFixed(4), css: fin(/\.css/), hero_demande: Math.round(h.requestStart), hero_fin: Math.round(h.responseEnd), cartes_fin: fin(/carte/), n: R.length }; });
  await c.close(); return r; };
await t(variantes[0]);
for (let i = 0; i < +P; i++) for (const v of variantes.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, v, ...(await t(v)) }));
console.error('chrome ' + b.version()); await b.close();
