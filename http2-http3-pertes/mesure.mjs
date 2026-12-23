// mesure.mjs <réseau> <perte %> <port nginx> <passages> <spki> : première visite, deux serveurs (Caddy au port + 100) et deux protocoles tirés au sort, un navigateur par protocole
import { chromium } from 'playwright';
const [, , reseau, perte, port, P, spki] = process.argv; const base = ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki];
const N = { h2: await chromium.launch({ channel: 'chrome', headless: true, args: [...base, '--disable-quic'] }), h3: await chromium.launch({ channel: 'chrome', headless: true, args: [...base, `--origin-to-force-quic-on=localhost:${port},localhost:${+port + 100}`] }) };
const t = async (serveur, proto) => {
  const c = await N[proto].newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true }); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), e.url.split('/').pop()]))).observe({ type: 'largest-contentful-paint', buffered: true }); });
  await p.goto(`https://localhost:${serveur === 'nginx' ? port : +port + 100}/p.html`, { waitUntil: 'load', timeout: 120000 }); await p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 10000 }); await p.waitForTimeout(300);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'); return { protos: [...new Set([n, ...R].map((x) => x.nextHopProtocol))].join('+'), connexion: Math.round(n.connectEnd - n.connectStart), ttfb: Math.round(n.responseStart), fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], load: Math.round(n.loadEventStart), ko: Math.round([n, ...R].reduce((s, x) => s + x.encodedBodySize, 0) / 1024) }; });
  await c.close(); return r; };
const cas = ['nginx', 'caddy'].flatMap((s) => ['h2', 'h3'].map((k) => [s, k])); for (const k of cas) await t(...k);
for (let i = 0; i < +P; i++) for (const [serveur, proto] of cas.toSorted(() => Math.random() - .5)) console.log(JSON.stringify({ reseau, perte: +perte, serveur, proto, ...(await t(serveur, proto)) }));
console.error('chrome ' + N.h2.version()); for (const b of Object.values(N)) await b.close();
