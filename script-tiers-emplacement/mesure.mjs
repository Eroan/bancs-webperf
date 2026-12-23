// mesure.mjs <réseau> <port> <passages> <ralentissement processeur> : mobile émulé, contexte neuf, ordre tiré au sort
import { chromium } from 'playwright'; import { readFileSync } from 'node:fs';
const [, , reseau, port, P, cpu] = process.argv; const { variantes } = JSON.parse(readFileSync(`.tmp/${reseau}/variantes.json`));
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-certificate-errors'] });
const t = async (v) => {
  const c = await b.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage();
  await (await c.newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +cpu });
  await p.addInitScript(() => { window.__l = []; window.__t = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), e.url.split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => __t.push([Math.round(e.startTime), Math.round(e.duration)]))).observe({ type: 'longtask', buffered: true }); });
  const S = []; for (const i of [1, 2]) {
  await p.goto(`https://localhost:${port}/${v}-${i}.html`, { waitUntil: 'load', timeout: 60000 });
  if (v !== 'aucun') await p.waitForFunction(() => window.__envoi, null, { timeout: 30000 }); await p.waitForTimeout(300);
  S.push(await p.evaluate(() => { const R = performance.getEntriesByType('resource'), n = performance.getEntriesByType('navigation')[0], x = R.find((q) => /tiers\.js/.test(q.name)), h = R.find((q) => /hero/.test(q.name)); return { proto: n.nextHopProtocol, fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], load: Math.round(n.loadEventStart), hero: Math.round(h.responseEnd), recu: x ? Math.round(x.responseEnd) : null, cache: x ? x.transferSize === 0 : null, debut: window.__debut ? Math.round(__debut) : null, envoi: window.__envoi ? Math.round(__envoi) : null, longue: Math.max(0, ...__t.map((q) => q[1])) }; })); }
  await c.close(); return S; };
await t(variantes[0]);
for (let i = 0; i < +P; i++) for (const v of variantes.toSorted(() => Math.random() - .5)) for (const [k, m] of (await t(v)).entries()) console.log(JSON.stringify({ reseau, v, page: k + 1, ...m }));
console.error('chrome ' + b.version()); await b.close();
