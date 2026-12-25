import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
import { chromium } from 'playwright';
const PASSAGES = +(process.env.PASSAGES || 5);
const REGLE = '.carte__media { aspect-ratio: 4 / 3; }', COURTE = '.carte__media { min-height: 180px; }';
const PUBLIE = readFileSync(new URL('./publie/regle-avant-premier-rendu.js', import.meta.url), 'utf8');
const PW = JSON.parse(readFileSync(new URL('./node_modules/playwright/package.json', import.meta.url), 'utf8')).version;
const CAS = ['temoin/bas', 'ecourte/bas', 'tardif/bas', 'apres-load/bas', 'initialisation/bas', 'feuille-construite/bas', 'feuille/bas',
  'min-height/bas', 'temoin/haut', 'apres-load/haut', 'initialisation/haut', 'feuille-construite/haut', 'feuille/haut'];
const page = (cas, pos) => `<!doctype html><html lang="fr"><meta charset="utf-8"><title>Banc</title>
<style>body{margin:0 16px;font:16px/1.5 Arial}.avant{height:${pos === 'bas' ? 1800 : 40}px}.carte__media img{display:block;width:100%;height:auto}
.produits a{display:block;height:120px;background:#ddd;margin:8px 0}.apres{height:1500px;background:#eee}
${cas === 'feuille' ? REGLE : cas === 'min-height' ? COURTE : ''}</style>
<div class="avant"></div><h1>Collection</h1><div class="carte__media"></div>
<div class="produits"><a href="#">Sac</a><a href="#">Gourde</a></div><div class="apres">Détails</div>
<script>window.poserImage=()=>new Promise(r=>{const i=new Image();i.onload=()=>{window.__image=performance.now();document.querySelector('.carte__media').append(i);r()};
i.src='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="640" height="480"><rect width="640" height="480" fill="teal"/></svg>')})</script>`;
const srv = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://banc');
  if (u.pathname !== '/') { r.statusCode = 204; return r.end(); }
  r.setHeader('content-type', 'text/html; charset=utf-8'); r.setHeader('cache-control', 'no-store');
  r.end(page(u.searchParams.get('cas'), u.searchParams.get('pos')));
}).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r));
const nav = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-mock-keychain', '--password-store=basic'] });
const attendre = ms => new Promise(r => setTimeout(r, ms));
const injecter = p => p.evaluate(css => { const s = document.createElement('style'); s.textContent = css; document.head.append(s); }, REGLE);
const mesures = [];
for (let n = 1; n <= PASSAGES; n++) for (const nom of CAS) {
  const [cas, pos] = nom.split('/');
  const ctx = await nav.newContext({ viewport: { width: 390, height: 844 } }), p = await ctx.newPage();
  await p.addInitScript(() => {
    window.__ls = [];
    new PerformanceObserver(l => l.getEntries().forEach(e => window.__ls.push({ t: e.startTime, valeur: e.value, entreeRecente: e.hadRecentInput,
      sources: e.sources.map(s => ({ noeud: s.node?.className || s.node?.nodeName, avant: s.previousRect.y, apres: s.currentRect.y })) })))
      .observe({ type: 'layout-shift', buffered: true });
  });
  if (cas === 'initialisation') await p.addInitScript(css => {
    const poser = () => { const s = document.createElement('style'); s.textContent = css; document.documentElement.append(s); };
    if (document.documentElement) poser();
    else new MutationObserver((_, o) => { if (document.documentElement) { o.disconnect(); poser(); } }).observe(document, { childList: true });
  }, REGLE);
  if (cas === 'feuille-construite') await p.addInitScript(PUBLIE);
  await p.goto(`http://127.0.0.1:${srv.address().port}/?cas=${cas}&pos=${pos}`);
  await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
  if (cas === 'apres-load') await injecter(p);
  if (pos === 'bas') {
    await p.mouse.move(200, 400);
    for (let i = 0; i < 17; i++) { await p.mouse.wheel(0, 100); await attendre(40); }
    await attendre(300);
  }
  const titreVisible = await p.evaluate(() => { const y = document.querySelector('h1').getBoundingClientRect().y; return y >= 0 && y < innerHeight; });
  if (cas !== 'ecourte') {
    await attendre(1000);
    if (cas === 'tardif') await injecter(p);
    await attendre(1000);
    await p.evaluate(() => poserImage());
    await attendre(700);
  }
  mesures.push({ passage: n, cas: nom, titreVisible, ...await p.evaluate(() => ({ entrees: window.__ls, image: window.__image ?? null,
    images: document.images.length, ratio: getComputedStyle(document.querySelector('.carte__media')).aspectRatio,
    hauteurBloc: document.querySelector('.carte__media').offsetHeight })) });
  await ctx.close();
}
const date = new Date().toISOString();
writeFileSync(new URL(`./brut/serie-${PASSAGES}p-${date.replace(/[:.]/g, '-')}.json`, import.meta.url),
  JSON.stringify({ date, passages: PASSAGES, chrome: nav.version(), playwright: PW, mesures }, null, 1));
await nav.close(); srv.close();
console.log(`${mesures.length} relevés écrits`);
