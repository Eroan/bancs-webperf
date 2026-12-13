// Copie publique du snippet banc-web-worker-calcul-au-clic du wiki technique (seule la sortie change : brut/serie-*.json).
// Banc : filtrer + trier 200 000 éléments au clic, thread principal vs Web Worker (données résidentes, données clonées, Comlink).
// Prérequis : npm i playwright comlink ; Chrome installé (channel 'chrome').
// Usage : node banc-worker.mjs [passages=5] [cpu=1]   (cpu > 1 : bridage CDP du seul thread principal, le worker n'est pas bridé)
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { chromium } from 'playwright';
const CHARGE_AVANT = os.loadavg()[0];   // charge du poste au lancement : une série lancée sur un poste occupé le dit dans ses résultats

const PASSAGES = +(process.argv[2] || 5);
const CPU = +(process.argv[3] || 1);
const N = 200000;

// code partagé : génération déterministe et calcul
const COMMUN = `
function genere(n){ let s = 42; const r = () => (s = (s * 1103515245 + 12345) % 2147483648) / 2147483648;
  const syl = ['ka','lé','mi','nè','ru','sà','ti','vô','ze','pa']; const out = new Array(n);
  const mot = () => { let m = ''; const k = 2 + Math.floor(r() * 3); for (let j = 0; j < k; j++) m += syl[Math.floor(r() * 10)]; return m; };
  for (let i = 0; i < n; i++) { const nom = mot(); let desc = ''; for (let j = 0; j < 8; j++) desc += mot() + ' ';
    out[i] = { id: i, nom, desc, prix: Math.round(r() * 100000) / 100, stock: Math.floor(r() * 50) }; }
  return out; }
function calcule(donnees, q){ const t = performance.now();
  const res = donnees.filter(o => o.stock > 0 && (o.nom + ' ' + o.desc).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().includes(q)).sort((a, b) => a.nom.localeCompare(b.nom, 'fr') || a.prix - b.prix);
  return { total: res.length, premiers: res.slice(0, 50), ms: performance.now() - t, res }; }
`;
const WORKER = `${COMMUN}
let donnees = null;
onmessage = (e) => {
  if (e.data.type === 'init') { donnees = genere(${N}); postMessage({ type: 'pret' }); return; }
  if (e.data.type === 'calcule-resident') { const r = calcule(donnees, e.data.q); postMessage({ type: 'res', total: r.total, premiers: r.premiers, ms: r.ms }); return; }
  if (e.data.type === 'calcule-clone') { const r = calcule(e.data.donnees, e.data.q); postMessage({ type: 'res', total: r.total, premiers: r.premiers, res: r.res, ms: r.ms }); return; }
};`;
const WORKER_COMLINK = `import * as Comlink from '/comlink.mjs';
${COMMUN}
const donnees = genere(${N});
Comlink.expose({ calcule(q){ const r = calcule(donnees, q); return { total: r.total, premiers: r.premiers, ms: r.ms }; } });`;

const page = (v) => `<!doctype html><html><head><meta charset="utf-8"><title>banc worker ${v}</title></head><body>
<button id="calc" style="width:200px;height:60px">Filtrer et trier</button>
<button id="cpt" style="width:200px;height:60px">Compteur</button> <span id="n">0</span>
<p id="etat">init</p><ol id="liste"></ol>
<script type="module">
${COMMUN}
const V = '${v}'; window.__r = { t: {} };
const etat = document.getElementById('etat'), liste = document.getElementById('liste');
document.getElementById('cpt').addEventListener('click', () => { document.getElementById('n').textContent = +document.getElementById('n').textContent + 1; });
function affiche(total, premiers, t0){ liste.innerHTML = premiers.map(o => '<li>' + o.nom + ' ' + o.prix + '</li>').join(''); etat.textContent = total + ' résultats';
  window.__r.t.affiche = performance.now(); window.__r.t.clicAffiche = performance.now() - t0; }
let donnees = null, w = null, api = null;
if (V === 'principal' || V === 'clone') donnees = genere(${N});
if (V === 'clone') w = new Worker('/worker.js');
if (V === 'resident') { w = new Worker('/worker.js'); await new Promise(r => { w.onmessage = e => e.data.type === 'pret' && r(); w.postMessage({ type: 'init' }); }); }
if (V === 'comlink') { const Comlink = await import('/comlink.mjs'); api = Comlink.wrap(new Worker('/worker-comlink.js', { type: 'module' })); await api.calcule('zzzz'); }
document.getElementById('calc').addEventListener('click', async () => {
  const t0 = performance.now(); etat.textContent = 'calcul…';
  if (V === 'principal') { const r = calcule(donnees, 'lemi'); window.__r.calculMs = r.ms; affiche(r.total, r.premiers, t0); }
  if (V === 'resident') { w.onmessage = e => { window.__r.calculMs = e.data.ms; affiche(e.data.total, e.data.premiers, t0); }; w.postMessage({ type: 'calcule-resident', q: 'lemi' }); }
  if (V === 'clone') { w.onmessage = e => { const a = performance.now(); const d = e.data; const n = d.res.length; window.__r.lectureRetourMs = performance.now() - a; window.__r.calculMs = d.ms; affiche(d.total, d.premiers, t0); };
    const a = performance.now(); w.postMessage({ type: 'calcule-clone', q: 'lemi', donnees }); window.__r.postMessageMs = performance.now() - a; }
  if (V === 'comlink') { const r = await api.calcule('lemi'); window.__r.calculMs = r.ms; affiche(r.total, r.premiers, t0); }
});
etat.textContent = 'pret';
</script></body></html>`;

const COMLINK = fs.readFileSync(path.resolve('node_modules/comlink/dist/esm/comlink.mjs'));
const srv = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  const js = b => { res.writeHead(200, { 'Content-Type': 'application/javascript', 'Cache-Control': 'no-store' }); res.end(b); };
  if (u.pathname === '/__banc') return res.end('banc-worker');
  if (u.pathname === '/worker.js') return js(WORKER);
  if (u.pathname === '/worker-comlink.js') return js(WORKER_COMLINK);
  if (u.pathname === '/comlink.mjs') return js(COMLINK);
  const m = u.pathname.match(/^\/(principal|resident|clone|comlink)\.html$/);
  if (m) { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); return res.end(page(m[1])); }
  res.statusCode = 404; res.end();
});
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const O = `http://127.0.0.1:${srv.address().port}`;
if ((await (await fetch(O + '/__banc')).text()) !== 'banc-worker') { console.error('BANC ABSENT'); process.exit(1); }

const SONDE = () => {
  const m = window.__m = { lt: [], ev: [] };
  new PerformanceObserver(l => l.getEntries().forEach(e => m.lt.push([e.startTime, e.duration]))).observe({ type: 'longtask', buffered: true });
  new PerformanceObserver(l => l.getEntries().forEach(e => { if (e.interactionId) m.ev.push({ nom: e.name, cible: e.target && e.target.id, id: e.interactionId, debut: e.startTime, duree: e.duration, delai: e.processingStart - e.startTime, traitement: e.processingEnd - e.processingStart }); })).observe({ type: 'event', durationThreshold: 16, buffered: true });
};

const browser = await chromium.launch({ channel: 'chrome', headless: true });
const VARIANTES = ['principal', 'resident', 'clone', 'comlink'];
const brut = [];
for (let n = 1; n <= PASSAGES; n++) for (const v of VARIANTES) {
  const ctx = await browser.newContext({ viewport: { width: 1000, height: 700 } });
  await ctx.addInitScript(SONDE);
  const p = await ctx.newPage();
  if (CPU > 1) await (await ctx.newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: CPU });
  await p.goto(`${O}/${v}.html`);
  await p.waitForFunction(() => document.getElementById('etat').textContent === 'pret', null, { timeout: 60000 });
  await p.waitForTimeout(1000);
  const tAvant = await p.evaluate(() => performance.now());
  const c1 = p.mouse.click(100, 30);                  // bouton « Filtrer et trier »
  await new Promise(r => setTimeout(r, 50));
  const c2 = p.mouse.click(310, 30);                  // bouton « Compteur », 50 ms plus tard
  await Promise.all([c1, c2]);
  await p.waitForFunction(() => /résultats/.test(document.getElementById('etat').textContent), null, { timeout: 60000 });
  await p.waitForTimeout(1000);
  const r = await p.evaluate(() => ({ r: window.__r, m: window.__m, etat: document.getElementById('etat').textContent, n: document.getElementById('n').textContent, premier: document.querySelector('#liste li')?.textContent }));
  const ev = r.m.ev.filter(e => e.debut > tAvant);
  const inter = cible => { const e = ev.filter(x => x.cible === cible); return e.length ? { duree: Math.max(...e.map(x => x.duree)), delai: Math.round(Math.max(...e.map(x => x.delai))) } : null; };
  const lt = r.m.lt.filter(([s]) => s > tAvant);
  brut.push({ variante: v, cpu: CPU, etat: r.etat, compteur: r.n, premier: r.premier,
    inpCalc: inter('calc'), inpCompteur: inter('cpt'), calculMs: Math.round(r.r.calculMs), clicAffiche: Math.round(r.r.t.clicAffiche),
    postMessageMs: r.r.postMessageMs != null ? Math.round(r.r.postMessageMs) : null, lectureRetourMs: r.r.lectureRetourMs != null ? Math.round(r.r.lectureRetourMs) : null,
    longtasks: lt.map(([, d]) => Math.round(d)) });
  await ctx.close();
}
const version = browser.version();
await browser.close(); srv.close();
fs.mkdirSync('brut', { recursive: true });
fs.writeFileSync(`brut/serie-cpu${CPU}-p${PASSAGES}.json`, JSON.stringify({ chrome: version, playwright: JSON.parse(fs.readFileSync('node_modules/playwright/package.json')).version, comlink: JSON.parse(fs.readFileSync('node_modules/comlink/package.json')).version, passages: PASSAGES, cpu: CPU, chargeDuPoste: { coeurs: os.cpus().length, moyenne1min: CHARGE_AVANT, moyenne1minApres: os.loadavg()[0] }, n: N, date: new Date().toISOString(), brut }, null, 1));
const med = a => { const s = a.filter(x => x != null).sort((x, y) => x - y); return s.length ? `${s[Math.floor((s.length - 1) / 2)]} [${s[0]}–${s[s.length - 1]}]` : 'n/a'; };
console.log(`Chrome ${version}, ${N} éléments, CPU x${CPU}, ${PASSAGES} passages`);
for (const v of VARIANTES) {
  const r = brut.filter(x => x.variante === v);
  console.log(`${v.padEnd(9)} | INP clic calcul ${med(r.map(x => x.inpCalc?.duree))} | INP clic compteur ${med(r.map(x => x.inpCompteur?.duree))} (délai ${med(r.map(x => x.inpCompteur?.delai))}) | calcul ${med(r.map(x => x.calculMs))} ms | clic→affichage ${med(r.map(x => x.clicAffiche))} | postMessage ${med(r.map(x => x.postMessageMs))} | lecture retour ${med(r.map(x => x.lectureRetourMs))} | longtask max ${med(r.map(x => x.longtasks.length ? Math.max(...x.longtasks) : 0))} | ${[...new Set(r.map(x => x.etat + '/' + x.premier + '/cpt' + x.compteur))].join(' ; ')}`);
}
