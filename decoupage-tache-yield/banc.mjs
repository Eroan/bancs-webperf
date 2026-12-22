// Clic réel donné 150 ms après le départ d'un traitement de 600 ms : attente du gestionnaire et durée totale, par découpage.
import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http'; import { readFileSync, writeFileSync } from 'node:fs';
const P = +(process.env.PASSAGES || 6);
const s = http.createServer((q, r) => { const f = { '/': 'page.html', '/extrait.js': 'extrait.js' }[q.url]; if (!f) { r.writeHead(404).end(); return; } r.writeHead(200, { 'content-type': f.endsWith('js') ? 'text/javascript' : 'text/html' }); r.end(readFileSync(f)); });
await new Promise((o) => s.listen(0, '127.0.0.1', o)); const url = `http://127.0.0.1:${s.address().port}/`;
const M = [['chrome', () => chromium.launch({ channel: 'chrome' })], ['firefox', () => firefox.launch()], ['webkit', () => webkit.launch()]];
const V = ['bloquant', 'chaque-yield', 'chaque-minuteur', 'budget-50', 'budget-16'];
const R = { date: new Date().toISOString(), passages: P, moteurs: {}, natif: {}, mesures: [] };
for (const [m, l] of M) { const n = await l(); R.moteurs[m] = n.version();
  for (let p = 0; p < P; p++) for (let k = 0; k < V.length; k++) { const v = V[(k + p) % V.length]; const c = await n.newContext(), g = await c.newPage(); await g.goto(url);
    if (await g.title() !== 'banc-decoupage-tache-yield') throw new Error('BANC ABSENT'); R.natif[m] = await g.evaluate(() => !!globalThis.scheduler?.yield);
    await g.mouse.move(100, 60); await g.waitForTimeout(200); await g.evaluate((x) => lancer(x), v); await new Promise((o) => setTimeout(o, 150)); await g.mouse.click(100, 60);
    await g.waitForFunction(() => window.__fini, null, { timeout: 20000 }); await g.waitForTimeout(100);
    R.mesures.push({ m, v, p, ...(await g.evaluate(() => ({ total: Math.round(__fini), attente: __clics.map(Math.round), longues: __longues }))) }); await c.close(); }
  await n.close(); }
s.close(); writeFileSync(`brut/serie-p${P}.json`, JSON.stringify(R)); console.log(R.moteurs, R.mesures.length);
