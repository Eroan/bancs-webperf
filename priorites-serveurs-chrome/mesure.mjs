// mesure.mjs <réseau> <passages> <spki> <serveur:port:proto> … : première visite, serveurs et pages tirés au sort
import { chromium } from 'playwright';
const [, , reseau, P, spki, ...S] = process.argv; const srv = S.map((x) => x.split(':')); const h3 = srv.filter((s) => s[2] === 'h3').map((s) => 'localhost:' + s[1]).join(',');
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki, '--origin-to-force-quic-on=' + h3] });
const t = async (port, page) => {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage();
  const cdp = await c.newCDPSession(p); await cdp.send('Network.enable'); const pr = {}; cdp.on('Network.requestWillBeSent', (e) => { pr[e.request.url.split('/').pop()] = e.request.initialPriority; });
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), e.url.split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  await p.goto(`https://localhost:${port}/${page}.html`, { waitUntil: 'load', timeout: 120000 }); await p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 10000 }); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), x = (q) => { const e = R.find((k) => q.test(k.name)); return e ? Math.round(e.responseEnd) : null; }; return { protos: [...new Set([n, ...R].map((k) => k.nextHopProtocol))].join('+'), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], hero: x(/i0\.jpg/), script: x(/a\.js/), rang: R.filter((k) => /\.jpg|a\.js/.test(k.name)).sort((a, z) => a.responseEnd - z.responseEnd).findIndex((k) => /i0\.jpg/.test(k.name)) + 1, load: Math.round(n.loadEventStart) }; });
  await c.close(); return { ...r, prioHero: pr['i0.jpg'], prioScript: pr['a.js'], prioImage: pr['i1.jpg'] }; };
const C = srv.flatMap(([s, port, proto]) => ['seule', 'script', 'images', 'images-hautes'].map((page) => ({ s, port, proto, page })));
for (const s of srv) await t(s[1], 'seule');
for (let i = 0; i < +P; i++) for (const x of C.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, serveur: x.s, attendu: x.proto, page: x.page, ...(await t(x.port, x.page)) }));
console.error('chrome ' + b.version()); await b.close();
