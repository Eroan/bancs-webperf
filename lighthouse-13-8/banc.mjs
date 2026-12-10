// Séries A (lantern), B (duree), C (fin). SERIE, PASSAGES, SORTIE, CHROME_PATH lus dans l'environnement.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { demarrer, LANTERN_LOCALES, MARQUEUR } from './serveur.mjs';
const SERIE = process.env.SERIE, SORTIE = process.env.SORTIE, CHROME = process.env.CHROME_PATH;
if (!['lantern', 'duree', 'fin'].includes(SERIE) || !SORTIE || !CHROME) throw new Error('SERIE (lantern|duree|fin), SORTIE et CHROME_PATH requis');
const N = +(process.env.PASSAGES || { lantern: 6, duree: 4, fin: 3 }[SERIE]);
const LH = v => `node_modules/lh${v}/cli/index.js`;
const CHROME_FLAGS = '--chrome-flags=--headless=new';
function lancer(args) {
  return new Promise((ok, ko) => {
    const t0 = performance.now();
    const p = spawn(process.execPath, args, { env: process.env, stdio: ['ignore', 'ignore', 'pipe'] });
    let err = ''; p.stderr.on('data', d => err += d);
    p.on('close', c => c === 0 ? ok(performance.now() - t0) : ko(new Error(`sortie ${c} : ${args.join(' ')}\n${err.slice(-600)}`)));
  });
}
function extraire(f) {
  const r = JSON.parse(fs.readFileSync(f, 'utf8')); const a = r.audits; const m = a.metrics.details.items[0];
  const proto = {}; for (const x of a['network-requests']?.details?.items || []) proto[x.protocol || '?'] = (proto[x.protocol || '?'] || 0) + 1;
  const sc = r.categories.performance?.score;
  return { version: r.lighthouseVersion, chrome: r.environment.hostUserAgent.match(/Chrome\/([\d.]+)/)[1],
    score: sc == null ? null : Math.round(sc * 100),
    fcp: a['first-contentful-paint'].numericValue, lcp: a['largest-contentful-paint'].numericValue, si: a['speed-index'].numericValue,
    tbt: a['total-blocking-time'].numericValue, cls: a['cumulative-layout-shift'].numericValue,
    ofcp: m.observedFirstContentfulPaint, olcp: m.observedLargestContentfulPaint, oload: m.observedLoad, ofin: m.observedTraceEnd,
    protocoles: proto, total: r.timing.total,
    etapes: Object.fromEntries(r.timing.entries.filter(e => e.duration >= 50).map(e => [e.name, Math.round(e.duration)])) };
}
const { s, port } = await demarrer();
if (await (await fetch(`http://127.0.0.1:${port}/__banc`)).text() !== MARQUEUR) throw new Error('serveur du banc absent');
const loc = p => `http://127.0.0.1:${port}/${p}`;
const REELLES = { 'awp-accueil': 'https://agencewebperformance.fr/', 'awp-article': 'https://agencewebperformance.fr/pagespeed-insights-vs-lighthouse/', 'horizon': 'https://theme-horizon-demo.myshopify.com/' };
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'banc-lh138-')), mesures = [];
const fichier = path.join(SORTIE, `mesures-${SERIE}.json`);
const sauver = () => fs.writeFileSync(fichier, JSON.stringify({ serie: SERIE, passages: N, mesures }));
const tourne = (l, i) => l.map((_, k) => l[(k + i) % l.length]);

if (SERIE === 'lantern') {
  const PAGES = { ...Object.fromEntries(LANTERN_LOCALES.map(p => [p, loc(p)])), ...REELLES };
  for (let i = 0; i < N; i++) for (const page of tourne(Object.keys(PAGES), i)) {
    const dir = path.join(temp, `${page}-${i}`); fs.mkdirSync(dir);
    await lancer([LH(138), PAGES[page], `-G=${dir}`, '--only-categories=performance', '--quiet', CHROME_FLAGS]);
    for (const v of i === 0 ? ['136', '137', '138', '138bis'] : ['136', '137', '138']) {
      const out = path.join(temp, 'r.json');
      await lancer([LH(v.slice(0, 3)), `-A=${dir}`, '--only-categories=performance', '--output=json', `--output-path=${out}`, '--quiet']);
      mesures.push({ page, i, audit: v, ...extraire(out) });
    }
    fs.rmSync(dir, { recursive: true, force: true }); sauver(); console.log(`lantern ${page} ${i}`);
  }
}

if (SERIE === 'duree') {
  const PAGES = { 'texte-preload': loc('texte-preload'), 'image-concurrence': loc('image-concurrence'), 'awp-article': REELLES['awp-article'], horizon: REELLES.horizon };
  const MODES = { perf: ['--only-categories=performance'], defaut: [], inventaire: ['--only-categories=performance,accessibility,best-practices,seo'],
    devtools: ['--only-categories=performance', '--throttling-method=devtools'] };
  for (let i = 0; i < N; i++) for (const mode of Object.keys(MODES)) for (const page of Object.keys(PAGES)) for (const v of tourne(['136', '137', '138'], i)) {
    const out = path.join(temp, 'r.json');
    const ms = await lancer([LH(v), PAGES[page], '--output=json', `--output-path=${out}`, '--quiet', CHROME_FLAGS, ...MODES[mode]]);
    mesures.push({ mode, page, i, collecte: v, processus: Math.round(ms), ...extraire(out) });
    sauver(); console.log(`duree ${mode} ${page} ${i} ${v} ${Math.round(ms)} ms`);
  }
}

if (SERIE === 'fin') {
  const CAS = { simule: { flags: [], d: [500, 1500, 2500] }, devtools: { flags: ['--throttling-method=devtools'], d: [3000, 7000, 12000] } };
  for (let i = 0; i < N; i++) for (const mode of Object.keys(CAS)) for (const type of ['cls-tardif', 'lcp-tardif']) for (const d of CAS[mode].d) for (const v of tourne(['136', '138'], i)) {
    const out = path.join(temp, 'r.json');
    await lancer([LH(v), `${loc(type)}?d=${d}`, '--only-categories=performance', '--output=json', `--output-path=${out}`, '--quiet', CHROME_FLAGS, ...CAS[mode].flags]);
    mesures.push({ mode, type, d, i, collecte: v, ...extraire(out) });
    sauver(); console.log(`fin ${mode} ${type} d=${d} ${i} ${v}`);
  }
}
s.close(); fs.rmSync(temp, { recursive: true, force: true }); console.log('FIN');
