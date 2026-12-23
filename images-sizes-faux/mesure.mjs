// mesure.mjs : grille de douze photos, mobile (390 px, densité 3) sur le réseau lent, ordinateur (1 440 px, densité 1) sur le rapide ; défilement jusqu'en bas
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async (options) => { const c = await b.newContext(options); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop(), e.element?.tagName ?? '']))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
const E = reseau === 'lent' ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true } : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 };
const t = async (cas) => { const [c, p] = await ouvre(E); await p.goto(`https://localhost:${port}/${cas}.html`, { waitUntil: 'load', timeout: 180000 }); await peint(p); await p.waitForTimeout(300);
  const a = await p.evaluate(() => ({ lcp: __l.at(-1)[0], el: __l.at(-1)[1], load: Math.round(performance.getEntriesByType('navigation')[0].loadEventStart), octetsLoad: performance.getEntriesByType('resource').reduce((s, k) => s + k.encodedBodySize, 0) }));
  await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 300) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } }); await p.waitForFunction(() => [...document.images].every((i) => i.complete && i.naturalWidth), null, { timeout: 180000 });
  const z = await p.evaluate(() => { const I = [...document.images], w = (i) => +i.currentSrc.match(/-(\d+)\.jpg/)[1]; return { octets: performance.getEntriesByType('resource').reduce((s, k) => s + k.encodedBodySize, 0), demandes: performance.getEntriesByType('resource').length, haut: [...new Set(I.slice(0, 4).map(w))].join('/'), bas: [...new Set(I.slice(4).map(w))].join('/'), affichee: Math.round(I[0].getBoundingClientRect().width * devicePixelRatio) }; });
  await c.close(); return { ...a, ...z }; };
const C = ['juste', 'absent', 'wordpress-sans-auto', 'wordpress-auto']; await t('juste');
for (let i = 0; i < +P; i++) for (const cas of hasard(C)) console.log(JSON.stringify({ reseau, cas, ...(await t(cas)) }));
console.error('chrome ' + b.version()); await b.close();
