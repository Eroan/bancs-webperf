import { createServer } from 'node:http';
import { writeFileSync } from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';
const PASSAGES = Number(process.env.PASSAGES || 3);
const recus = [];
const srv = createServer((q, r) => {
  const u = new URL(q.url, 'http://x');
  if (u.pathname === '/collecte') {
    let n = 0; q.on('data', (d) => { n += d.length; });
    q.on('end', () => { recus.push({ cle: u.searchParams.get('cle'), qui: u.searchParams.get('qui'), octets: n }); setTimeout(() => { r.writeHead(204, { 'access-control-allow-origin': '*' }); r.end(); }, 1500); });
    return;
  }
  r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
  r.end('<!doctype html><title>banc</title><p>banc</p>');
});
await new Promise((ok) => srv.listen(0, ok));
const P = srv.address().port; const SITE = `http://localhost:${P}`, TIERS = `http://127.0.0.1:${P}`;
const K = 1024;
const CAS = { temoin: [0, 5, 50], petit: [5, 5, 50], gros: [62, 5, 50], 'gros-repli': [62, 5, 50, 'keepalive'], 'gros-ordinaire': [62, 5, 50, 'simple'], 'gros-fini': [62, 5, 2500], 'gros-iframe': [62, 5, 50, null, true], 'seul-trop-gros': [0, 70, 50], 'seul-1-mio': [0, 1024, 50], 'fetch-trop-gros': [0, 70, 50, 'fetch-seul'] };
const res = [], versions = {};
for (const [moteur, lancer] of Object.entries({ chrome: () => chromium.launch({ channel: 'chrome' }), firefox: () => firefox.launch(), webkit: () => webkit.launch() })) {
  const nav = await lancer(); versions[moteur] = nav.version();
  for (const [cas, [t, s, attente, repli, iframe]] of Object.entries(CAS)) for (let n = 1; n <= PASSAGES; n++) {
    const cle = `${moteur}-${cas}-${n}`; const ctx = await nav.newContext(); const page = await ctx.newPage(); await page.goto(SITE + '/');
    let cible = page;
    if (iframe) { await page.evaluate((src) => new Promise((ok) => { const f = document.createElement('iframe'); f.onload = ok; f.src = src; document.body.append(f); }), TIERS + '/cadre'); cible = page.frames().find((f) => f.url().includes('/cadre')); }
    const envoi = { url: `${TIERS}/collecte?qui=tiers&cle=${cle}`, o: t * K };
    const tiers = t ? await cible.evaluate(({ url, o }) => navigator.sendBeacon(url, 'x'.repeat(o)), envoi) : null;
    await page.waitForTimeout(attente);
    const site = await page.evaluate(async ({ url, o, repli }) => {
      const corps = 'y'.repeat(o); const beacon = repli === 'fetch-seul' ? null : navigator.sendBeacon(url, corps); let secours = null;
      if (!beacon && repli) { const p = fetch(url, { method: 'POST', body: corps, mode: 'no-cors', keepalive: repli !== 'simple' }); secours = await p.then(() => 'parti', (e) => e.name); }
      return { beacon, secours };
    }, { url: `${SITE}/collecte?qui=site&cle=${cle}`, o: s * K, repli });
    await page.waitForTimeout(700);
    const de = (q) => recus.filter((x) => x.cle === cle && x.qui === q).map((x) => x.octets);
    res.push({ moteur, cas, n, tiers, tiersRecu: de('tiers'), site: site.beacon, secours: site.secours, siteRecu: de('site') }); await ctx.close();
  }
  await nav.close();
}
srv.closeAllConnections(); srv.close();
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify({ date: new Date().toISOString(), versions, res }, null, 1));
