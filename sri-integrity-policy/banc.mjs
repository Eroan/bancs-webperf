// Banc : deux origines locales (le site et un « CDN »). Chaque script servi pousse dans window.__ok le marqueur porté
// par son URL (?c=…) : un marqueur présent prouve l'exécution. Le contenu du fichier ne dépend pas de l'URL, donc
// son empreinte est fixe ; ?ajout=1 lui ajoute un commentaire, ?gz=1 le compresse, ?cors=0 retire l'en-tête CORS.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { createHash } from 'node:crypto';
import { gzipSync } from 'node:zlib';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const JS = "(window.__ok = window.__ok || []).push(new URL(document.currentScript.src).searchParams.get('c'));\n";
const CSS = '#p{color:rgb(1, 2, 3)}\n';
const h = (algo, texte) => `${algo}-${createHash(algo).update(texte).digest('base64')}`;
const OK384 = h('sha384', JS), OK256 = h('sha256', JS), FAUX384 = h('sha384', 'autre contenu'), CSSFAUX = h('sha384', 'autre feuille');
const servir = (req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/lib.js' || u.pathname === '/style.css') {
    let corps = u.pathname === '/lib.js' ? JS : CSS;
    if (u.searchParams.get('ajout')) corps += '/* ajouté par le CDN */\n';
    const tete = { 'Content-Type': u.pathname === '/lib.js' ? 'text/javascript' : 'text/css', 'Cache-Control': 'no-store' };
    if (u.searchParams.get('cors') !== '0') tete['Access-Control-Allow-Origin'] = '*';
    if (u.searchParams.get('gz')) { tete['Content-Encoding'] = 'gzip'; res.writeHead(200, tete); return res.end(gzipSync(corps)); }
    res.writeHead(200, tete); return res.end(corps);
  }
  if (u.pathname === '/page') {
    const cas = CAS[u.searchParams.get('cas')];
    const tete = { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', ...(cas.entetes || {}) };
    res.writeHead(200, tete);
    return res.end(`<!doctype html><html><head><meta charset="utf-8"><title>banc</title><script>window.__ok = []; window.__rapports = [];
      try { new ReportingObserver((rs) => { for (const r of rs) window.__rapports.push({ type: r.type, reportOnly: r.body && r.body.reportOnly, destination: r.body && r.body.destination }); }, { buffered: true }).observe(); } catch (e) { window.__ro = 'ReportingObserver absent'; }
      </script>${cas.html(A, B)}</head><body><p id="p">texte</p></body></html>`);
  }
  res.writeHead(204); res.end();
};
const sA = createServer(servir), sB = createServer(servir);
await new Promise((ok) => sA.listen(0, '127.0.0.1', ok)); await new Promise((ok) => sB.listen(0, '127.0.0.1', ok));
const A = `http://127.0.0.1:${sA.address().port}`, B = `http://127.0.0.1:${sB.address().port}`;
const s = (src, attrs = '') => `<script src="${src}" ${attrs}></script>`;
const POLITIQUE = (a, b) => s(`${a}/lib.js?c=sans-integrity`) + s(`${a}/lib.js?c=integrity-sans-crossorigin`, `integrity="${OK384}"`)
  + s(`${a}/lib.js?c=integrity-crossorigin-meme-origine`, `integrity="${OK384}" crossorigin="anonymous"`)
  + s(`${b}/lib.js?c=integrity-crossorigin-autre-origine`, `integrity="${OK384}" crossorigin="anonymous"`) + "<script>window.__ok.push('script-en-ligne')</script>";
const CAS = {
  'empreinte juste, autre origine, crossorigin (témoin)': { html: (a, b) => s(`${b}/lib.js?c=x`, `integrity="${OK384}" crossorigin="anonymous"`) },
  'empreinte fausse, même origine': { html: (a) => s(`${a}/lib.js?c=x`, `integrity="${FAUX384}"`) },
  'empreinte fausse, autre origine, crossorigin': { html: (a, b) => s(`${b}/lib.js?c=x`, `integrity="${FAUX384}" crossorigin="anonymous"`) },
  'autre origine, empreinte juste, sans crossorigin': { html: (a, b) => s(`${b}/lib.js?c=x`, `integrity="${OK384}"`) },
  'crossorigin, réponse sans Access-Control-Allow-Origin': { html: (a, b) => s(`${b}/lib.js?c=x&cors=0`, `integrity="${OK384}" crossorigin="anonymous"`) },
  'feuille de style à empreinte fausse': { html: (a, b) => `<link rel="stylesheet" href="${b}/style.css" integrity="${CSSFAUX}" crossorigin="anonymous">`, style: true },
  'feuille de style à empreinte juste (témoin)': { html: (a, b) => `<link rel="stylesheet" href="${b}/style.css" integrity="${h('sha384', CSS)}" crossorigin="anonymous">`, style: true },
  'réponse gzip, empreinte du fichier non compressé': { html: (a, b) => s(`${b}/lib.js?c=x&gz=1`, `integrity="${OK384}" crossorigin="anonymous"`) },
  'commentaire ajouté en fin de fichier': { html: (a, b) => s(`${b}/lib.js?c=x&ajout=1`, `integrity="${OK384}" crossorigin="anonymous"`) },
  'SHA-256 juste et SHA-384 fausse': { html: (a, b) => s(`${b}/lib.js?c=x`, `integrity="${OK256} ${FAUX384}" crossorigin="anonymous"`) },
  'deux SHA-384, dont une juste': { html: (a, b) => s(`${b}/lib.js?c=x`, `integrity="${FAUX384} ${OK384}" crossorigin="anonymous"`) },
  'Integrity-Policy': { html: POLITIQUE, entetes: { 'Integrity-Policy': 'blocked-destinations=(script)' }, politique: true },
  'Integrity-Policy-Report-Only': { html: POLITIQUE, entetes: { 'Integrity-Policy-Report-Only': 'blocked-destinations=(script)' }, politique: true },
  'sans politique (témoin des cinq scripts)': { html: POLITIQUE, politique: true },
};
const MOTEURS = { chrome: () => chromium.launch({ channel: 'chrome', headless: true }), firefox: () => firefox.launch({ headless: true }), webkit: () => webkit.launch({ headless: true }) };
const net = (t) => t.replaceAll(A, '<site>').replaceAll(B, '<cdn>').replace(/sha(256|384|512)-[A-Za-z0-9+/=]+/g, 'sha$1-<empreinte>').replace(/integrity '[A-Za-z0-9+/=]{40,}'/g, "integrity '<empreinte>'").replace(/hash is “[A-Za-z0-9+/=]+”/g, 'hash is “<empreinte>”').replace(/\{file: [^}]*\}/g, '').replace(/Content length: \d+/g, 'Content length: <n>').replace(/\s+/g, ' ').trim();
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', versions: {}, mesures: [] };
for (const [moteur, lancer] of Object.entries(MOTEURS)) {
  const navigateur = await lancer();
  resultats.versions[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) for (const cas of Object.keys(CAS)) {
    const contexte = await navigateur.newContext();
    const page = await contexte.newPage();
    const messages = [];
    page.on('console', (m) => { if (['error', 'warning'].includes(m.type())) messages.push(`${m.type()} : ${net(m.text())}`); });
    await page.goto(`${A}/page?cas=${encodeURIComponent(cas)}`, { waitUntil: 'load' });
    await page.waitForTimeout(700);
    const r = await page.evaluate(() => ({ executes: window.__ok, rapports: window.__rapports, ro: window.__ro || null, couleur: getComputedStyle(document.getElementById('p')).color }));
    resultats.mesures.push({ moteur, passage, cas, executes: r.executes, rapports: r.rapports, reportingObserver: r.ro, styleApplique: r.couleur === 'rgb(1, 2, 3)', messages: [...new Set(messages)].sort() });
    await contexte.close();
  }
  await navigateur.close();
}
sA.close(); sB.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; ${JSON.stringify(resultats.versions)}`);
