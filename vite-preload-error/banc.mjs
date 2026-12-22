// Morceau absent après un « déploiement » : message par moteur, événement, reprise dans la page, rechargement naïf ou borné.
import { chromium, firefox, webkit } from 'playwright'; import { build } from 'vite';
import http from 'node:http'; import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
await build({ logLevel: 'error' }); const morceaux = readdirSync('dist/assets'), P = +(process.env.PASSAGES || 5); let absent = null, pages = 0, demandes = 0;
const T = { js: 'text/javascript', css: 'text/css', html: 'text/html' };
const s = http.createServer((q, r) => { const u = q.url.split('?')[0], f = 'dist' + (u === '/' ? '/index.html' : u); if (u === '/') pages++; if (absent && absent.test(u)) { demandes++; r.writeHead(404, { 'cache-control': 'no-store' }); return r.end('absent'); } if (!existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()], 'cache-control': 'no-store' }); r.end(readFileSync(f)); });
await new Promise((o) => s.listen(0, '127.0.0.1', o)); const url = `http://127.0.0.1:${s.address().port}/?mode=`, R = { date: new Date().toISOString(), passages: P, vite: JSON.parse(readFileSync('node_modules/vite/package.json')).version, morceaux, moteurs: {}, mesures: [] };
for (const [m, l] of [['chrome', () => chromium.launch({ channel: 'chrome' })], ['firefox', () => firefox.launch()], ['webkit', () => webkit.launch()]]) { const n = await l(); R.moteurs[m] = n.version();
  for (let p = 0; p < P; p++) for (const cas of ['js', 'css', 'chaine-js', 'chaine-css', 'annule', 'naif', 'borne']) { const c = await n.newContext(), g = await c.newPage(), x = { m, p, cas }; pages = 0; demandes = 0; absent = cas.endsWith('css') ? /panier.*css/ : /panier.*js/;
    await g.goto(url + (/js$|css$/.test(cas) ? 'rien' : cas), { waitUntil: 'commit' }).catch(() => {});
    if (cas === 'naif' || cas === 'borne') { await new Promise((o) => setTimeout(o, 3000)); x.pages = pages; if (cas === 'borne') x.resultat = await g.evaluate(() => window.__resultat); absent = null; }
    else if (cas.startsWith('chaine')) { await g.waitForFunction(() => window.chaine); x.resultat = await g.evaluate(() => chaine().catch((e) => 'rejet non traité ' + e.name)); x.evenements = await g.evaluate(() => __evenements); absent = null; }
    else { await g.waitForFunction(() => window.charger); x.resultat = await g.evaluate(() => charger()); x.evenements = await g.evaluate(() => __evenements); absent = null; const d = demandes; x.reprise = await g.evaluate(() => charger()); }
    R.mesures.push(x); await c.close(); } await n.close(); }
s.close(); writeFileSync('brut/serie.json', JSON.stringify(R)); console.log(R.moteurs, morceaux);
