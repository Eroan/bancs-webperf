// mesure.mjs : première visite, cinq annonces × trois temps de serveur, ordre tiré au sort
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async (options) => { const c = await b.newContext(options); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop(), e.element?.tagName ?? '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
const t = async (mode, ms) => { const [c, p] = await ouvre(MOBILE); await p.goto(`https://localhost:${port}/p/${mode}/${ms}`, { waitUntil: 'load', timeout: 60000 }); await peint(p); await p.waitForTimeout(500);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), x = (q) => R.filter((k) => q.test(k.name)), a = (q, k) => Math.round(x(q)[0]?.[k] ?? -1);
    return { proto: n.nextHopProtocol, premier: Math.round(n.responseStart), final: Math.round(n.finalResponseHeadersStart || n.responseStart), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], feuille: a(/s\.css/, 'startTime'), feuilleFin: a(/s\.css/, 'responseEnd'), image: a(/i0/, 'startTime'), police: a(/woff2/, 'responseEnd'), initFeuille: x(/s\.css/)[0]?.initiatorType, initImage: x(/i0/)[0]?.initiatorType, demandes: R.length, load: Math.round(n.loadEventStart), cls: +__cls.toFixed(4) }; });
  await c.close(); return r; };
const C = ['rien', 'entete-tout', '103-feuille', '103-feuille-image', '103-tout'].flatMap((mode) => [50, 300, 1000].map((ms) => ({ mode, ms })));
await t('rien', 50);
for (let i = 0; i < +P; i++) for (const x of hasard(C)) console.log(JSON.stringify({ reseau, ...x, ...(await t(x.mode, x.ms)) }));
console.error('chrome ' + b.version()); await b.close();
