// Lenis avec son réglage courant (autoRaf) contre le défilement natif : écouteurs, molette annulée, boucle au repos, CSS.
import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http'; import { readFileSync, writeFileSync } from 'node:fs'; import { gzipSync } from 'node:zlib';
const P = +(process.env.PASSAGES || 5), D = 'node_modules/lenis/dist/';
const page = (v) => `<!doctype html><html lang="fr"><meta charset="utf-8"><title>banc-lenis</title><link rel="stylesheet" href="/lenis.css"><style>body{margin:0}header{position:sticky;top:0;height:50px;background:#ddd}main{height:8000px}</style><header>x</header><main><a id="a" href="#cible">ancre</a><p id="cible" style="margin-top:4000px">cible</p></main>
<script>window.__e=[];window.__raf=0;const A=EventTarget.prototype.addEventListener;EventTarget.prototype.addEventListener=function(t,f,o){if(/^(wheel|touch|scroll|key)/.test(t))__e.push(t+':'+(o&&typeof o==='object'&&o.passive===false?'non passif':o&&o.passive?'passif':'sans option')+':'+(this===window?'window':this.nodeName));return A.call(this,t,f,o)};const F=requestAnimationFrame;window.requestAnimationFrame=(f)=>{__raf++;return F(f)};
window.__annule=[];</script>${v === 'natif' ? '' : `<script src="/lenis.min.js"></script><script>window.lenis=new Lenis({autoRaf:true})</script>`}
<script>A.call(window,'wheel',(e)=>setTimeout(()=>__annule.push(e.defaultPrevented)),{passive:true});A.call(window,'keydown',(e)=>setTimeout(()=>window.__touche=e.defaultPrevented))</script></html>`;
const s = http.createServer((q, r) => { const u = q.url.split('?')[0]; if (u === '/') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(page(q.url.split('=')[1])); } if (/^\/lenis\.(css|min\.js)$/.test(u)) { r.writeHead(200, { 'content-type': u.endsWith('css') ? 'text/css' : 'text/javascript' }); return r.end(readFileSync(D + u.slice(1))); } r.writeHead(404).end(); });
await new Promise((o) => s.listen(0, '127.0.0.1', o)); const url = `http://127.0.0.1:${s.address().port}/?v=`;
const js = readFileSync(D + 'lenis.min.js'), R = { date: new Date().toISOString(), passages: P, version: JSON.parse(readFileSync('node_modules/lenis/package.json')).version, poids: { brut: js.length, gzip: gzipSync(js, { level: 9 }).length }, moteurs: {}, mesures: [] };
for (const [m, l] of [['chrome', () => chromium.launch({ channel: 'chrome' })], ['firefox', () => firefox.launch()], ['webkit', () => webkit.launch()]]) { const n = await l(); R.moteurs[m] = n.version();
  for (let p = 0; p < P; p++) for (const v of ['natif', 'lenis', 'lenis-reduit']) { const c = await n.newContext({ viewport: { width: 800, height: 600 }, reducedMotion: v === 'lenis-reduit' ? 'reduce' : 'no-preference' }), g = await c.newPage(); await g.goto(url + v);
    if (await g.title() !== 'banc-lenis') throw new Error('BANC ABSENT'); await g.waitForTimeout(500); const x = { m, v, p };
    x.raf = await g.evaluate(async () => { const a = __raf; await new Promise((o) => setTimeout(o, 1000)); return __raf - a; }); x.ecouteurs = await g.evaluate(() => __e);
    await g.mouse.move(400, 300); await g.mouse.wheel(0, 600); await g.waitForTimeout(1800); Object.assign(x, await g.evaluate(() => ({ annule: __annule, y: Math.round(scrollY), collant: document.querySelector('header').getBoundingClientRect().top })));
    await g.keyboard.press('PageDown'); await g.waitForTimeout(900); Object.assign(x, await g.evaluate(() => ({ touche: window.__touche, y2: Math.round(scrollY) }))); R.mesures.push(x); await c.close(); }
  await n.close(); }
s.close(); writeFileSync('brut/serie.json', JSON.stringify(R)); console.log(R.moteurs, R.poids);
