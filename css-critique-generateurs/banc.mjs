import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import http from 'node:http';
import { chromium } from 'playwright'; import { critical } from 'critical'; import Beasties from 'beasties';
// critical lance chromium.launch() sans option de navigateur : même module Playwright, Chrome installé imposé pour lui comme pour la mesure.
const lancer = chromium.launch.bind(chromium); chromium.launch = (o = {}) => lancer({ channel: 'chrome', ...o });
const ICI = import.meta.dirname; const W = path.join(ICI, 'www'); fs.mkdirSync(W, { recursive: true });
const lire = (f) => fs.readFileSync(path.join(ICI, f), 'utf8'); const ver = (p) => JSON.parse(lire(`node_modules/${p}/package.json`)).version;
fs.copyFileSync(path.join(ICI, 'node_modules/bootstrap/dist/css/bootstrap.min.css'), path.join(W, 'bootstrap.min.css'));
const carte = (i) => `<div class="col-12 col-md-6 col-lg-4"><div class="card h-100 shadow-sm"><div class="card-body"><h3 class="card-title h5">Carte ${i}</h3><p class="card-text">Texte de la carte ${i}.</p><a class="btn btn-outline-primary btn-sm" href="#">Lire</a></div></div></div>`;
const page = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Banc</title><link rel="stylesheet" href="bootstrap.min.css"></head><body>
<nav class="navbar navbar-expand-lg bg-body-tertiary"><div class="container"><a class="navbar-brand" href="#">Marque</a><button class="navbar-toggler" type="button" aria-label="Menu"><span class="navbar-toggler-icon"></span></button><div class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link active" href="#">Accueil</a></li><li class="nav-item"><a class="nav-link" href="#">Tarifs</a></li></ul></div></div></nav>
<main><section class="container py-5"><div class="alert alert-danger d-none">Erreur cachée</div><div class="row align-items-center g-5"><div class="col-lg-6"><h1 class="display-4 fw-bold">Titre principal de la page</h1><p class="lead">Accroche sur deux lignes environ, pour occuper le premier écran.</p><a class="btn btn-primary btn-lg px-4" href="#">Commencer</a></div><div class="col-lg-6"><img class="img-fluid rounded" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" width="600" height="400" alt=""></div></div></section>
<section class="container py-5"><h2>Cartes</h2><div class="row g-4">${Array.from({ length: 12 }, (_, i) => carte(i + 1)).join('')}</div></section>
<section class="container py-5"><h2>Tableau</h2><table class="table table-striped table-hover"><thead><tr><th>A</th><th>B</th></tr></thead><tbody>${'<tr><td>1</td><td>2</td></tr>'.repeat(10)}</tbody></table></section>
<section class="container py-5"><h2>Formulaire</h2><form class="row g-3"><div class="col-md-6"><label class="form-label" for="n">Nom</label><input class="form-control" id="n"></div><div class="col-md-6"><label class="form-label" for="s">Sujet</label><select class="form-select" id="s"><option>Un</option></select></div><div class="col-12 form-check"><input class="form-check-input" type="checkbox" id="c"><label class="form-check-label" for="c">Accord</label></div></form></section>
<section class="container py-5"><div class="accordion"><div class="accordion-item"><h2 class="accordion-header"><button class="accordion-button collapsed" type="button">Question</button></h2><div class="accordion-collapse collapse"><div class="accordion-body">Réponse</div></div></div></div><nav><ul class="pagination"><li class="page-item"><a class="page-link" href="#">1</a></li></ul></nav></section></main>
<footer class="bg-dark text-white py-4"><div class="container">Pied</div></footer></body></html>`;
fs.writeFileSync(path.join(W, 'index.html'), page);
const src = path.join(W, 'index.html'); const DIM = [{ width: 375, height: 800 }, { width: 1440, height: 900 }];
const styles = (h) => [...h.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/g)].map((m) => m[1]).join('\n');
const T = { 'critical, moteur statique': async () => (await critical({ src, inline: false, engine: 'static' })).css,
  'critical, moteur de rendu (375 et 1440 px)': async () => (await critical({ src, inline: false, engine: 'render', dimensions: DIM })).css,
  'Beasties': async () => styles(await new Beasties({ path: W, logLevel: 'silent' }).process(page)),
  'témoin : feuille entière': async () => lire('www/bootstrap.min.css'),
  'témoin négatif : règles .container retirées du moteur de rendu': async () => (await critical({ src, inline: false, engine: 'render', dimensions: DIM })).css.replace(/\.container\b/g, '.absente') };
const res = { date: new Date().toISOString().slice(0, 10), versions: { critical: ver('critical'), beasties: ver('beasties'), bootstrap: ver('bootstrap'), playwright: ver('playwright') }, mesures: {} };
const gz = (s) => zlib.gzipSync(s, { level: 9 }).length;
const srv = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); r.end('<!doctype html>'); }); await new Promise((ok) => srv.listen(0, '127.0.0.1', ok));
const nav = await chromium.launch(); res.versions.chromium = nav.version();
const releve = async (css, w) => { const p = await nav.newPage({ viewport: { width: w, height: 800 } }); await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.setContent(page.replace(/<link[^>]*>/, () => `<style>${css}</style>`));
  const r = await p.evaluate(() => [...document.body.querySelectorAll('*')].map((e) => { const b = e.getBoundingClientRect(); return [e.tagName + '.' + e.className, b.top, b.left, b.width, b.height]; })); await p.close(); return r; };
const entiere = lire('www/bootstrap.min.css'); const ref = {}; const LARG = [375, 768, 1280, 1440]; for (const w of LARG) ref[w] = await releve(entiere, w);
for (const [k, f] of Object.entries(T)) { const t0 = performance.now(); const css = await f(); const ms = Math.round(performance.now() - t0); const ecarts = {}; const ex = [];
  for (const w of LARG) { const r = await releve(css, w); let n = 0; r.forEach((e, i) => { const o = ref[w][i]; const vu = (x) => x[1] < 800 && x[1] + x[4] > 0 && x[3] > 0 && x[4] > 0; if (!vu(e) && !vu(o)) return;
    const entier = e[1] + e[4] <= 800 && o[1] + o[4] <= 800; const d = Math.max(Math.abs(e[1] - o[1]), Math.abs(e[2] - o[2]), Math.abs(e[3] - o[3]), entier ? Math.abs(e[4] - o[4]) : 0); if (d > 1) { n++; if (ex.length < 3) ex.push(`${w} px ${e[0]}`); } }); ecarts[w] = n; }
  res.mesures[k] = { octets: Buffer.byteLength(css), gzip: gz(css), ms, ecarts, exemples: ex, bas_de_page: ['.table', '.accordion', '.pagination', '.form-select'].filter((s) => css.includes(s)) }; }
await nav.close(); srv.close(); fs.writeFileSync(path.join(ICI, 'brut', 'serie.json'), JSON.stringify(res, null, 1)); console.log('brut/serie.json écrit');
