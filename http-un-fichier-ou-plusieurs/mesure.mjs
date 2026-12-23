// mesure.mjs <config> <port> <protocole attendu> <passages> <spki> : navigation à cache vide, jusqu'à DOMContentLoaded (scripts defer exécutés)
import { chromium } from 'playwright'; const [, , cfg, port, proto, P, spki] = process.argv;
const args = ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki]; if (proto === 'h3') args.push('--origin-to-force-quic-on=localhost:' + port);
const b = await chromium.launch({ channel: 'chrome', headless: true, args }); const t = async (n) => {
  const c = await b.newContext({ ignoreHTTPSErrors: proto !== 'h3' }); const p = await c.newPage(); await p.addInitScript(() => performance.setResourceTimingBufferSize(1000)); await p.goto(`https://localhost:${port}/p${n}.html`, { waitUntil: 'load', timeout: 60000 });
  const r = await p.evaluate(() => { const e = performance.getEntriesByType('navigation')[0], r = performance.getEntriesByType('resource'); return { fichiers: r.length, dcl: e.domContentLoadedEventStart - e.fetchStart, modules: window.__m, protos: [...new Set([e, ...r].map((x) => x.nextHopProtocol))].join('+'), ko: Math.round(r.reduce((s, x) => s + x.transferSize, 0) / 1000) }; }); await c.close(); return r; };
await t(1); for (let i = 0; i < +P; i++) for (const n of [1, 6, 25, 100, 300].sort(() => Math.random() - .5)) console.log(JSON.stringify({ cfg, proto, n, ...(await t(n)), nb: undefined }));
console.error('chrome ' + b.version()); await b.close();
