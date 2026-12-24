// mesure.mjs <réseau> <port> <passages> <ralentissement processeur> : deux pages de suite dans le même contexte, icônes en cache à la seconde
import { chromium } from 'playwright'; import { readFileSync } from 'node:fs';
const [, , reseau, port, P, cpu] = process.argv; const { pages } = JSON.parse(readFileSync('.tmp/www/variantes.json')); const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-certificate-errors'] });
const t = async (v) => {
  const c = await b.newContext({ ignoreHTTPSErrors: true, viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage(); const cdp = await c.newCDPSession(p); await cdp.send('Emulation.setCPUThrottlingRate', { rate: +cpu }); const S = [];
  for (const k of [1, 2]) { await cdp.send('Performance.disable'); await p.goto('about:blank'); await cdp.send('Performance.enable', { timeDomain: 'threadTicks' });
    const M = async () => Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map((m) => [m.name, m.value])); const a = await M();
    await p.goto(`https://localhost:${port}/${v}-${k}.html`, { waitUntil: 'load', timeout: 60000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); const z = await M();
    S.push({ rendu: +(((z.LayoutDuration - a.LayoutDuration) + (z.RecalcStyleDuration - a.RecalcStyleDuration)) * 1000).toFixed(1), taches: +((z.TaskDuration - a.TaskDuration) * 1000).toFixed(1), ...(await p.evaluate(() => { const R = performance.getEntriesByType('resource'), n = performance.getEntriesByType('navigation')[0], fcp = Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime); return { proto: n.nextHopProtocol, fcp, requetes: R.length, octets: n.encodedBodySize + R.filter((r) => r.transferSize > 0).reduce((s, r) => s + r.encodedBodySize, 0), icones: Math.max(fcp, Math.round(n.responseEnd), ...R.map((r) => Math.round(r.responseEnd))), noeuds: document.querySelectorAll('*').length }; })) }); }
  await c.close(); return S; };
await t(pages[0]); for (let i = 0; i < +P; i++) for (const v of pages.toSorted(() => Math.random() - .5)) for (const [k, m] of (await t(v)).entries()) console.log(JSON.stringify({ reseau, v, page: k + 1, ...m }));
console.error('chrome ' + b.version()); await b.close();
