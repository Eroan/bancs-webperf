import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http'; import { readFileSync, writeFileSync } from 'node:fs';
const P = +(process.env.PASSAGES || 5);
const sansParade = (css) => css.split('\n').filter((l) => !l.startsWith('.entete:has(')).join('\n');
const page = (temoin) => `<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>banc-en-tete-sens</title>
<style>body{margin:0}.entete{height:60px;background:#ddd}main{height:6000px}.tiroir{display:none;position:fixed;inset:0;background:#fff}.tiroir.ouvert{display:block}
${temoin ? sansParade(readFileSync('extrait.css', 'utf8')) : readFileSync('extrait.css', 'utf8')}</style><header class="entete"><a id="lien" href="#x">Accueil</a><div class="tiroir"></div></header><main><a id="contenu" href="#y">contenu</a></main>
<script>window.__cls=0;try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__cls+=e.value)).observe({type:'layout-shift',buffered:true})}catch{}</script><script>{${readFileSync('extrait.js')}}</script></html>`;
const s = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html' }); r.end(page(q.url.includes('temoin'))); }); await new Promise((o) => s.listen(0, '127.0.0.1', o));
const url = `http://127.0.0.1:${s.address().port}/`, R = { date: new Date().toISOString(), passages: P, moteurs: {}, mesures: [] };
const etat = (g) => g.evaluate(() => { const b = document.querySelector('.entete').getBoundingClientRect(); return { haut: Math.round(b.top), y: Math.round(scrollY) }; });
for (const [m, l] of [['chrome', () => chromium.launch({ channel: 'chrome' })], ['firefox', () => firefox.launch()], ['webkit', () => webkit.launch()]]) {
  const n = await l(); R.moteurs[m] = n.version();
  for (let p = 0; p < P; p++) for (const [reduit, temoin] of [[false, false], [true, false], [false, true]]) {
    const c = await n.newContext({ viewport: { width: 800, height: 600 }, reducedMotion: reduit ? 'reduce' : 'no-preference' }), g = await c.newPage(); await g.goto(url + (temoin ? '?temoin' : ''));
    if (await g.title() !== 'banc-en-tete-sens') throw new Error('BANC ABSENT');
    const molette = async (d) => { await g.mouse.move(400, 300); await g.mouse.wheel(0, d); await g.waitForTimeout(700); }, x = { m, p, reduit, temoin };
    x.depart = await etat(g); await molette(800); x.descendu = await etat(g); await molette(-200); x.remonte = await etat(g);
    x.tiroir = await g.evaluate(() => { const t = document.querySelector('.tiroir'); t.classList.add('ouvert'); const h = t.getBoundingClientRect().height; t.classList.remove('ouvert'); return h; });
    await molette(400); x.remasque = await etat(g); await g.evaluate(() => { document.querySelector('.entete').tabIndex = -1; });
    x.transition = await g.evaluate(() => getComputedStyle(document.querySelector('.entete')).transitionDuration); 
    // focus clavier : un appui sur Tab met le navigateur en mode clavier, puis focus() du lien masqué
    await g.keyboard.press('Shift'); await g.evaluate(() => document.getElementById('lien').focus({ focusVisible: true })); await g.waitForTimeout(500);
    x.focus = { ...(await etat(g)), visible: await g.evaluate(() => document.getElementById('lien').matches(':focus-visible')) };
    x.cls = await g.evaluate(() => __cls); R.mesures.push(x); await c.close(); }
  await n.close(); }
s.close(); writeFileSync('brut/serie.json', JSON.stringify(R)); console.log(R.moteurs, R.mesures.length);
