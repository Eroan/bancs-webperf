// Balisage, préchargements, priorités et requêtes de next/image, next/script et next/link. Voir PROTOCOLE.md.
import { chromium } from 'playwright';
import { spawn } from 'node:child_process';
import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
const PASSAGES = +(process.env.PASSAGES || 5), NOM = process.env.NOM || `serie-p${PASSAGES}`;
const dir = new URL('./app-next/', import.meta.url).pathname;
const v = (p) => JSON.parse(readFileSync(`${dir}node_modules/${p}/package.json`)).version;
const libre = () => new Promise((r) => { const s = http.createServer().listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => r(p)); }); });
const IMAGES = ['defaut', 'sizes', 'fill', 'fill-sizes', 'eager', 'eager-high', 'high', 'preload', 'preload-high'].map((n) => `img-${n}`);
const SCRIPTS = ['script-avant', 'script-defaut', 'script-repos'], LIENS = ['liens-defaut', 'liens-true', 'liens-false'];
async function demarre(modele) {
  const port = await libre();
  const srv = spawn(process.execPath, ['node_modules/next/dist/bin/next', 'start', '-p', port, '-H', '127.0.0.1'], { cwd: dir, env: { ...process.env, PARTIEL: modele === 'partiel' ? '1' : '0' } });
  let journal = ''; srv.stdout.on('data', (d) => journal += d); srv.stderr.on('data', (d) => journal += d);
  const relais = http.createServer((q, s) => setTimeout(() => {
    const r = http.request({ host: '127.0.0.1', port, path: q.url, method: q.method, headers: q.headers }, (a) => { s.writeHead(a.statusCode, a.headers); a.pipe(s); });
    r.on('error', () => s.destroy()); q.pipe(r);
  }, /^\/(_next\/image|ext-)/.test(q.url) ? 300 : 0));
  await new Promise((r) => relais.listen(0, '127.0.0.1', r));
  const O = `http://127.0.0.1:${relais.address().port}`;
  for (let i = 0; i < 100; i++) { try { if ((await (await fetch(`${O}/img-defaut`)).text()).includes('<h1>img-defaut</h1>')) return { O, stop: () => { srv.kill(); relais.closeAllConnections(); relais.close(); } }; } catch {} await new Promise((r) => setTimeout(r, 200)); }
  srv.kill(); throw new Error(`BANC ABSENT ${journal}`);
}
const nav = await chromium.launch({ channel: 'chrome', headless: true });
const res = { date: new Date().toISOString(), passages: PASSAGES, next: v('next'), react: v('react'), navigateur: nav.version(), mesures: [] };
const ECRANS = { bureau: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 }, mobile: { viewport: { width: 412, height: 915 }, deviceScaleFactor: 2.625, isMobile: true, hasTouch: true } };
async function charge(O, page_, ecran, geste) {
  const ctx = await nav.newContext(ECRANS[ecran]); const page = await ctx.newPage(); const cdp = await ctx.newCDPSession(page);
  const req = new Map(); await cdp.send('Network.enable');
  cdp.on('Network.requestWillBeSent', (e) => req.set(e.requestId, { url: e.request.url, type: e.type, methode: e.request.method, priorite: e.request.initialPriority, t: e.timestamp, initiateur: e.initiator.type, rsc: e.request.headers['rsc'] || e.request.headers['RSC'] || null, prefetch: Object.entries(e.request.headers).filter(([k]) => /next-router/i.test(k) && !/state-tree/i.test(k)).map(([k, x]) => `${k}: ${x}`) }));
  cdp.on('Network.resourceChangedPriority', (e) => { const r = req.get(e.requestId); if (r) r.prioriteFinale = e.newPriority; });
  cdp.on('Network.loadingFinished', (e) => { const r = req.get(e.requestId); if (r) r.octets = e.encodedDataLength; });
  await page.addInitScript(() => { window.__t = {}; addEventListener('DOMContentLoaded', () => { __t.dcl = performance.now(); }); addEventListener('load', () => { __t.load = performance.now(); });
    const h = setInterval(() => { if (Object.keys(document.querySelector('main') || {}).some((k) => k.startsWith('__react'))) { __t.hydratation = performance.now(); clearInterval(h); } }, 2);
    let ext; Object.defineProperty(window, '__ext', { get: () => ext, set: (x) => { ext = x; __t.exec = performance.now(); __t.hydrate = Object.keys(document.querySelector('main') || {}).some((k) => k.startsWith('__react')); } }); });
  await page.goto(`${O}/${page_}`, { waitUntil: 'load' }); await page.waitForTimeout(page_.startsWith('img-') ? 600 : page_.startsWith('script-') ? 900 : 1500);
  const avant = req.size; if (geste) { await geste(page); await page.waitForTimeout(800); }
  const dom = await page.evaluate(() => ({ t: window.__t, largeur: innerWidth, dpr: devicePixelRatio, img: [...document.images].map((i) => ({ loading: i.getAttribute('loading'), fetchpriority: i.getAttribute('fetchpriority'), sizes: i.getAttribute('sizes'), srcset: (i.srcset.match(/\s(\d+(w|\dx|x))/g) || []).join(' ').trim(), servie: +(new URL(i.currentSrc).searchParams.get('w') || 0) })), ext: performance.getEntriesByType('resource').filter((r) => /\/ext-/.test(r.name)).map((r) => ({ debut: r.startTime })) }));
  const corps = {}; for (const [id, r] of req) if (r.rsc) { try { const b = await cdp.send('Network.getResponseBody', { requestId: id }); r.contenu = (b.base64Encoded ? Buffer.from(b.body, 'base64').toString() : b.body).includes('marque-contenu-'); } catch { r.contenu = null; } }
  await ctx.close(); return { dom, req: [...req.values()], avant };
}
for (const modele of ['partiel', 'ancien']) {
  const { O, stop } = await demarre(modele);
  const PLAN = [...(modele === 'partiel' ? [...IMAGES.flatMap((p) => [[p, 'bureau'], [p, 'mobile']]), ...SCRIPTS.map((p) => [p, 'bureau'])] : []), ...LIENS.map((p) => [p, 'bureau'])];
  for (const [p, e] of PLAN) await charge(O, p, e);                       // échauffement non enregistré
  console.log(`${modele} : échauffement de ${PLAN.length} pages, non enregistré`);
  for (let passage = 1; passage <= PASSAGES; passage++) for (const [p, e] of PLAN) {
    const html = await (await fetch(`${O}/${p}`)).text();
    const tete = html.slice(0, html.indexOf('</head>'));
    const { dom, req, avant } = await charge(O, p, e, p === 'liens-false' ? (pg) => pg.hover('a[href="/produit/3"]') : null);
    const m = { modele, page: p, ecran: e, passage, dom };
    if (p.startsWith('img-')) { m.liens = (html.match(/<link[^>]+as="image"[^>]*>/g) || []).map((l) => ({ fetchpriority: (l.match(/fetchPriority="(\w+)"/i) || [])[1] || null, imagesizes: (l.match(/imageSizes="([^"]*)"/i) || [])[1] || null, srcset: /imageSrcSet=/i.test(l), dansHead: tete.includes(l) }));
      m.requetes = req.filter((r) => /_next\/image/.test(r.url)).map((r) => ({ w: +new URL(r.url).searchParams.get('w'), priorite: r.priorite, finale: r.prioriteFinale || r.priorite, initiateur: r.initiateur, octets: r.octets })); }
    if (p.startsWith('script-')) m.baliseServie = { script: /<script[^>]+src="\/ext-/.test(html), preload: /<link[^>]+href="\/ext-[^>]+as="script"|<link[^>]+as="script"[^>]+href="\/ext-/.test(html), dansFlux: /__next_s/.test(html) };
    if (p.startsWith('liens-')) { const f = (l) => ({ n: l.length, octets: l.reduce((a, r) => a + (r.octets || 0), 0), avecContenu: l.filter((r) => r.contenu).length, adresses: new Set(l.map((r) => new URL(r.url).pathname)).size, entetes: [...new Set(l.flatMap((r) => r.prefetch))].sort() });
      m.prechargement = f(req.slice(0, avant).filter((r) => r.rsc)); if (p === 'liens-false') m.survol = f(req.slice(avant).filter((r) => r.rsc)); }
    res.mesures.push(m);
  }
  stop();
}
await nav.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(res, null, 1));
console.log(`écrit brut/${NOM}.json : ${res.mesures.length} chargements, Next.js ${res.next}, Chrome ${res.navigateur}`);
process.exit(0);
