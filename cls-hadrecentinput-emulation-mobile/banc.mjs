// Un décalage par chargement, à un délai choisi après le FCP ; écrit brut/serie.json.
import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
const page0 = readFileSync(new URL('./www/page.html', import.meta.url));
const srv = createServer((q, r) => { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); r.end(page0); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${srv.address().port}/page.html`;
const vp = { viewport: { width: 412, height: 823 }, deviceScaleFactor: 2 };
const CTX = { 'isMobile + hasTouch': { ...vp, isMobile: true, hasTouch: true }, 'sans isMobile': vp, 'hasTouch seul': { ...vp, hasTouch: true } };
const CAS = [...[100, 300, 450, 700, 1300].map((d) => ['page ordinaire', `?d=${d}`, d]),
  ...[200, 900].map((d) => ['débordement à FCP + 2 000 ms', `?deborde=1&d=${d}`, d]),
  ...[200].map((d) => ['débordement, minimum-scale=1', `?deborde=1&min=1&d=${d}`, d])];
const SONDE = process.env.SONDE || new URL('./sonde.js', import.meta.url).pathname;
const nav = await chromium.launch({ channel: 'chrome', headless: true });
const out = { date: new Date().toISOString(), chrome: nav.version(), series: [], sonde: [] };
for (const [cn, co] of Object.entries(CTX)) for (const [cas, qs, d] of CAS) for (let i = 0; i < 5; i++) {
  const c = await nav.newContext(co); const p = await c.newPage(); await p.goto(base + qs);
  await p.waitForTimeout((cas === 'page ordinaire' ? 0 : 2000) + d + 500);
  const R = await p.evaluate(() => R); await c.close();
  const grands = R.shifts.filter((s) => s.v > 0.05);
  if (grands.length !== 1) { console.error('TÉMOIN POSITIF EN ÉCHEC', cn, cas, d, JSON.stringify(R)); process.exit(1); }
  out.series.push({ contexte: cn, cas, delai: d, ecart: Math.round(grands[0].t - R.fcp), marque: grands[0].h, valeur: +grands[0].v.toFixed(4) });
}
for (const [cn, co] of Object.entries(CTX)) for (const d of [300, 1300]) {
  const c = await nav.newContext(co); await c.addInitScript({ path: SONDE }); const p = await c.newPage(); await p.goto(`${base}?d=${d}`);
  await p.waitForTimeout(d + 500);
  out.sonde.push({ contexte: cn, delai: d, resume: await p.evaluate(() => window.__cwv.summary()) }); await c.close();
}
await nav.close(); srv.close();
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify(out, null, 1));
console.log(`${out.series.length} chargements, Chrome ${out.chrome}`);
