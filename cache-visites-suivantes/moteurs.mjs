// moteurs.mjs <port clair> : requêtes reçues par le serveur à la page suivante et au rechargement, dans trois moteurs (comptes, aucune durée)
import { chromium, firefox, webkit } from 'playwright'; import { readFileSync, statSync } from 'node:fs';
const LOG = '.tmp/log-rapide/nginx.log', S = `http://127.0.0.1:${process.argv[2]}`;
for (const [nom, m, o] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) { const b = await m.launch({ headless: true, ...o }); console.error(nom + ' ' + b.version());
  for (let i = 0; i < 3; i++) for (const cas of ['un-an', 'immutable', 'revalide', 'sans-validateur', 'no-store', 'sans-en-tete-ancien']) { const c = await b.newContext(); const p = await c.newPage();
    for (const [e, f] of [['premiere', () => p.goto(`${S}/${cas}/p1.html`)], ['suivante', () => p.goto(`${S}/${cas}/p2.html`)], ['rechargement', () => p.reload()]]) { const o2 = statSync(LOG).size; await f(); await p.waitForTimeout(500); const L = readFileSync(LOG).subarray(o2).toString().split('\n').filter((x) => x.includes('/f/')).map((x) => x.split(' ')[0]);
      console.log(JSON.stringify({ moteur: nom, cas, etape: e, pleines: L.filter((x) => x === '200').length, revalidees: L.filter((x) => x === '304').length })); } await c.close(); } await b.close(); }
