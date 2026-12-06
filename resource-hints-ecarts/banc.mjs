// Banc resource-hints-ecarts : une page qui cumule les écarts de resource hints décrits par la fiche ; requêtes comptées
// côté serveur, avertissements de la console relevés, extrait de contrôle publié (extrait.js) rejoué en mode console.
import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const PASSAGES = Number(process.env.PASSAGES || 5);
const EXTRAIT = readFileSync('extrait.js', 'utf8');
const compte = {};
const types = { js: 'text/javascript', css: 'text/css', woff2: 'font/woff2', png: 'image/png' };
const serveur = (nom) => http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end('resource-hints-ecarts');
  const cle = `${nom}${u.pathname}`; compte[cle] = (compte[cle] || 0) + 1;
  res.setHeader('Cache-Control', 'no-store');
  if (nom === 'B') res.setHeader('Access-Control-Allow-Origin', '*');
  if (u.pathname === '/') { res.setHeader('Content-Type', 'text/html'); return res.end(page()); }
  const ext = u.pathname.split('.').pop();
  res.setHeader('Content-Type', types[ext] || 'application/octet-stream');
  if (ext === 'js') return res.end(u.pathname.includes('module') ? 'export const m = 1;' : 'window.async_ok = 1;');
  if (ext === 'css') return res.end('p { color: #222 }');
  res.end(Buffer.alloc(64));
});
const A = serveur('A'), B = serveur('B');
await Promise.all([A, B].map(s => new Promise(ok => s.listen(0, '127.0.0.1', ok))));
const OA = `http://127.0.0.1:${A.address().port}`, OB = `http://localhost:${B.address().port}`;
for (const o of [OA, OB]) if (await (await fetch(`${o}/__banc`)).text() !== 'resource-hints-ecarts') throw new Error('BANC ABSENT');
const page = () => `<!doctype html><html><head><title>banc</title>
<link rel="preconnect" href="${OB}">
<link rel="dns-prefetch" href="http://inutile.test">
<link rel="preload" href="/r/sans-as.js">
<link rel="preload" as="font" type="font/woff2" href="${OB}/r/police.woff2">
<link rel="preload" as="font" type="font/woff2" href="${OB}/r/police-ok.woff2" crossorigin>
<link rel="preload" as="script" href="/r/module.js">
<link rel="preload" as="script" href="/r/async.js">
<link rel="preload" as="image" href="/r/inutile.png">
<link rel="preload" as="style" href="/r/ok.css">
<link rel="stylesheet" href="/r/ok.css">
<style>
@font-face { font-family: A; src: url(${OB}/r/police.woff2) format("woff2"); }
@font-face { font-family: B; src: url(${OB}/r/police-ok.woff2) format("woff2"); }
.a { font-family: A } .b { font-family: B }
</style>
<script type="module" src="/r/module.js"></script>
<script async src="/r/async.js"></script>
</head><body><p class="a">texte A</p><p class="b">texte B</p></body></html>`;

const attendre = ms => new Promise(ok => setTimeout(ok, ms));
const passages = [];
let version;
for (let n = 1; n <= PASSAGES; n++) {
  for (const k of Object.keys(compte)) delete compte[k];
  const nav = await lancer(CHROME); version = nav.version;
  const o = await nav.onglet();
  await o.s('Page.enable'); await o.s('Log.enable'); await o.s('Runtime.enable');
  const charge = o.attendre('Page.loadEventFired');
  await o.s('Page.navigate', { url: `${OA}/` });
  await charge;
  await attendre(6000);
  const r = await o.console(EXTRAIT);
  const messages = o.evenements.filter(e => e.method === 'Log.entryAdded' || e.method === 'Runtime.consoleAPICalled')
    .map(e => e.method === 'Log.entryAdded' ? `${e.params.entry.level}: ${e.params.entry.text}` : `${e.params.type}: ${e.params.args.map(a => a.value ?? a.description).join(' ')}`);
  passages.push({ passage: n, requetes: { ...compte }, messages, extrait: r.result.value ?? null, erreur: r.exceptionDetails?.text ?? null });
  await o.fermer(); await nav.fermer();
}
const sortie = { date: new Date().toISOString(), navigateur: version, charge: process.env.CHARGE || null, origines: { A: 'http://127.0.0.1:<port A>', B: 'http://localhost:<port B>' }, passages };
const remplace = x => JSON.parse(JSON.stringify(x).replaceAll(OA, 'http://127.0.0.1:<port A>').replaceAll(OB, 'http://localhost:<port B>'));
const f = `brut/serie-${sortie.date.slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify(remplace(sortie), null, 1));
for (const s of [A, B]) { s.closeAllConnections(); s.close(); }
console.log(f);
