// mesure.mjs : première visite, sept façons de livrer les mêmes règles, ordre tiré au sort
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async (options) => { const c = await b.newContext(options); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop(), e.element?.tagName ?? '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
const t = async (cas) => { const [c, p] = await ouvre(MOBILE); await p.goto(`https://localhost:${port}/${cas.startsWith('tierce') ? cas + '-' + reseau : cas}.html`, { waitUntil: 'load', timeout: 60000 }); await peint(p);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource').filter((k) => /\.css/.test(k.name)); return { html: Math.round(n.responseStart), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), feuilles: R.length, octets: R.reduce((s, k) => s + k.encodedBodySize, 0), premiere: Math.round(Math.min(...R.map((k) => k.startTime))), derniere: Math.round(Math.max(...R.map((k) => k.startTime))), finie: Math.round(Math.max(...R.map((k) => k.responseEnd))) }; });
  await c.close(); return r; };
const C = ['une', 'liens', 'import', 'chaine', 'chaine-precharge', 'tierce-lien', 'tierce-import']; await t('une');
for (let i = 0; i < +P; i++) for (const cas of hasard(C)) console.log(JSON.stringify({ reseau, cas, ...(await t(cas)) }));
console.error('chrome ' + b.version()); await b.close();
