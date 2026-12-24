// banc.mjs <passages> : processeur consommé et images affichées pendant un même défilement, par effet visuel. Voir PROTOCOLE.md
import { chromium } from 'playwright'; import { createServer } from 'node:http'; import { readFileSync, writeFileSync, appendFileSync } from 'node:fs';
const P = +(process.argv[2] || 7), PHOTO = readFileSync(process.env.IMAGE); let g = 7; const al = () => (g = (g * 16807) % 2147483647) / 2147483647;
const mots = 'maison jardin lumière fenêtre rivière montagne papier voiture chemin nuage couleur musique semaine forêt village marché'.split(' '); const texte = (n) => Array.from({ length: n }, () => mots[Math.floor(al() * mots.length)]).join(' ');
const CARTES = Array.from({ length: 60 }, (_, i) => `<section class="c"><img src="/p.jpg" width="1200" height="900" alt=""><i></i><h2>Carte ${i}</h2><p>${texte(30)}</p></section>`).join('');
// chaque effet part de la même page ; « entete » vise le bandeau fixe, « cartes » les 60 cartes
const E = {
  aucun: '', 'aucun-bis': '',
  'ombre-petite': '.c{box-shadow:0 1px 3px #0004}', 'ombre-large': '.c{box-shadow:0 24px 64px #0006}', 'filtre-drop-shadow': '.c{filter:drop-shadow(0 24px 32px #0006)}',
  'halo-flou': '.c i{display:block;position:absolute;inset:40px;background:#5b8cff;filter:blur(40px);opacity:.5}', 'halo-degrade': '.c i{display:block;position:absolute;inset:0;background:radial-gradient(closest-side,#5b8cff80,#5b8cff00)}',
  'photo-floue': '.c img{filter:blur(12px)}',
  'entete-translucide': '.e{background:#ffffffd9}', 'entete-flou-8': '.e{background:#ffffffb0;backdrop-filter:blur(8px)}', 'entete-flou-24': '.e{background:#ffffffb0;backdrop-filter:blur(24px)}',
  'cartes-verre': '.c{background:#ffffffb0;backdrop-filter:blur(12px)}', 'fond-fixe': 'body{background:linear-gradient(#fde,#def) fixed}', 'melange': '.c img{mix-blend-mode:multiply}', 'masque': '.c img{mask-image:linear-gradient(#000 60%,transparent)}' };
const page = (e) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>x</title><style>body{margin:0;font:16px/1.5 sans-serif;background:linear-gradient(#fde,#def)}.e{position:fixed;inset:0 0 auto;height:72px;background:#fff;z-index:2}main{padding:96px 16px;display:grid;gap:32px}.c{position:relative;background:#fff;border-radius:16px;padding:16px}.c i{display:none}.c img{display:block;width:100%;height:auto;border-radius:8px}h2,p{margin:8px 0;position:relative}${E[e]}</style></head><body><header class="e"></header><main>${CARTES}</main></body></html>`;
const srv = createServer((q, r) => { const x = q.url.slice(1); r.setHeader('content-type', x === 'p.jpg' ? 'image/jpeg' : 'text/html; charset=utf-8'); r.end(x === 'p.jpg' ? PHOTO : page(x)); }).listen(0, '127.0.0.1'); await new Promise((r) => srv.once('listening', r));
const MODES = { gpu: [], logiciel: ['--disable-gpu'] }; const S = 'brut/mesures.jsonl'; writeFileSync(S, ''); let version = '';
const un = async (b, mode, effet) => { const nav = await b.newBrowserCDPSession(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true }); const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await p.goto(`http://127.0.0.1:${srv.address().port}/${effet}`, { waitUntil: 'load' }); await p.waitForTimeout(800);
  const lit = async () => { const o = { t: performance.now(), rendu: 0, gpu: 0, tout: 0 }; for (const x of (await nav.send('SystemInfo.getProcessInfo')).processInfo) { o.tout += x.cpuTime; if (x.type === 'renderer') o.rendu += x.cpuTime; if (x.type === 'GPU') o.gpu += x.cpuTime; } return o; };
  const T = []; nav.on('Tracing.dataCollected', (d) => T.push(...d.value));
  // la page défile de 27 px par image, 240 fois : chaque effet doit peindre le même nombre d'images
  const defile = (n) => p.evaluate((n) => new Promise((ok) => { let k = 0, d = performance.now(); const D = []; const f = (t) => { if (k) D.push(t - d); d = t; if (k++ === n) return ok(D); scrollBy(0, 27); requestAnimationFrame(f); }; requestAnimationFrame(f); }), n);
  await defile(30); await nav.send('Tracing.start', { transferMode: 'ReportEvents', traceConfig: { includedCategories: ['disabled-by-default-devtools.timeline.frame'], excludedCategories: ['*'] } });
  const a = await lit(); const D = await defile(240); const z = await lit(); const fin = new Promise((r) => nav.once('Tracing.tracingComplete', r)); await nav.send('Tracing.end'); await fin;
  const k = (nom) => T.filter((x) => x.name === nom).length; const y = await p.evaluate(() => Math.round(scrollY)); await c.close(); const s = D.reduce((x, y) => x + y, 0) / 1000;
  return { mode, effet, secondes: +s.toFixed(2), y, tout: Math.round((z.tout - a.tout) * 1000), rendu: Math.round((z.rendu - a.rendu) * 1000), gpu: Math.round((z.gpu - a.gpu) * 1000), images: k('DrawFrame'), perdues: k('DroppedFrame'), lentes: D.filter((x) => x > 25).length }; };
for (const [mode, args] of Object.entries(MODES)) { const b = await chromium.launch({ channel: 'chrome', headless: true, args }); version = b.version(); await un(b, mode, 'aucun');
  for (let i = 0; i < P; i++) for (const e of Object.keys(E).toSorted(() => Math.random() - .5)) appendFileSync(S, JSON.stringify(await un(b, mode, e)) + '\n'); await b.close(); }
writeFileSync('brut/versions.txt', `Chrome ${version}\n`); srv.close();
