// Banc : transitions React et INP, et tâches du chargement d'un composant React. Chrome sans fenêtre, CDP brut.
// Usage :
//   node banc.mjs serie <prod|profiling> <taux> <passages> <sortie.json>
//   node banc.mjs traces <taux> <passages> <dossier>        (build profiling, une trace par passage et par cas)
//   node banc.mjs chargement <taux> <passages> <sortie.json>
// Le serveur (serveur.mjs) est lancé ici, sur un port libre, et contrôlé par son marqueur.
import fs from 'node:fs';
import zlib from 'node:zlib';
import { spawn } from 'node:child_process';
import { lancer, attendre, dormir } from './cdp.mjs';

const [phase, ...args] = process.argv.slice(2);
const QUERY = 'render 1';
const GAP = 120; // ms entre deux frappes (billet : « like a fast typist »)
const SCENARIOS = {
  cpu: { items: 3000, work: 0.1, cells: 0 },
  dom: { items: 6000, work: 0, cells: 8 },
  domcap: { items: 6000, work: 0, cells: 8, cap: 200 },
};
const MODES = ['urgent', 'transition', 'deferred'];

// Lignes attendues, calculées ici avec la formule de la page (App.jsx).
const words = ['paint', 'layout', 'fiber', 'commit', 'render', 'frame', 'input', 'yield'];
function lignes(sc, q) {
  const data = Array.from({ length: sc.items }, (_, i) => `${words[i % 8]} ${words[(i * 7) % 8]} ${i}`);
  return Math.min(data.filter((d) => d.includes(q.trim())).length, sc.cap ?? Infinity);
}

const srv = spawn(process.execPath, ['serveur.mjs'], { stdio: ['ignore', 'pipe', 'inherit'] });
const PORT = await new Promise((ok, ko) => {
  srv.stdout.on('data', (d) => { const m = String(d).match(/port (\d+)/); if (m) ok(Number(m[1])); });
  setTimeout(() => ko(new Error('serveur muet')), 5000);
});
const BASE = `http://127.0.0.1:${PORT}`;
if ((await (await fetch(`${BASE}/__banc`)).text()) !== 'banc-react-transitions-inp') { console.error('BANC ABSENT : marqueur'); process.exit(2); }
const nav = await lancer();
console.log(`chrome ${nav.version}  port ${PORT}`);

const metriques = async (p) => Object.fromEntries((await p.envoyer('Performance.getMetrics')).metrics.map((m) => [m.name, m.value]));
const deuxImages = 'new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))';

async function frapper(p, texte) {
  for (const ch of texte) {
    const code = ch === ' ' ? 'Space' : /\d/.test(ch) ? `Digit${ch}` : `Key${ch.toUpperCase()}`;
    await p.envoyer('Input.dispatchKeyEvent', { type: 'keyDown', key: ch, code, text: ch });
    await p.envoyer('Input.dispatchKeyEvent', { type: 'keyUp', key: ch, code });
    await dormir(GAP);
  }
}

async function tracer(p) {
  const morceaux = [];
  p.sur('Tracing.dataCollected', ({ value }) => morceaux.push(...value));
  const fini = new Promise((r) => p.sur('Tracing.tracingComplete', r));
  await p.envoyer('Tracing.start', {
    traceConfig: { includedCategories: ['devtools.timeline', 'disabled-by-default-devtools.timeline', 'blink.user_timing',
      'v8.execute', 'latencyInfo', 'disabled-by-default-devtools.timeline.frame', 'loading'] },
    transferMode: 'ReportEvents',
  });
  await p.evaluer('1');   // préchauffage après Tracing.start (référence banc-pilotes-navigateur)
  return async () => { await p.envoyer('Tracing.end'); await fini; return morceaux; };
}

// Un passage de la liste : chargement non bridé, bridage posé, frappe, 2,5 s d'attente bridée (méthode du billet).
async function passageListe(build, taux, nomSc, mode, avecTrace) {
  const sc = SCENARIOS[nomSc];
  const p = await nav.nouvellePage();
  await p.envoyer('Performance.enable', { timeDomain: 'timeTicks' });   // temps mural, comme actualDuration du Profiler
  await p.envoyer('Emulation.setCPUThrottlingRate', { rate: 1 });
  const q = new URLSearchParams({ mode, items: sc.items, work: sc.work, cells: sc.cells, ...(sc.cap ? { cap: sc.cap } : {}) });
  await p.envoyer('Page.navigate', { url: `${BASE}/page/${build}?${q}` });
  const initial = lignes(sc, '');
  const pret = await attendre(p, `window.__perf && __perf.ready > 0 && document.querySelectorAll('li').length === ${initial}`);
  if (!pret) { await p.fermer(); return { erreur: 'page non prête', initial }; }
  await dormir(500); await p.evaluer(deuxImages);
  await p.evaluer(`document.getElementById('q').focus(); Object.assign(__perf, {events: [], loafs: [], commits: [], keys: [], rowsRendered: 0, rowsCommitted: 0, listCommits: 0, t0: performance.now()}); true`);
  const m0 = await metriques(p);
  await p.envoyer('Emulation.setCPUThrottlingRate', { rate: taux });
  const arret = avecTrace ? await tracer(p) : null;
  await frapper(p, QUERY);
  await dormir(2500);
  const trace = arret ? await arret() : null;
  await p.envoyer('Emulation.setCPUThrottlingRate', { rate: 1 });
  await p.evaluer(deuxImages);
  const m1 = await metriques(p);
  const perf = await p.evaluer(`JSON.parse(JSON.stringify({...__perf, value: document.getElementById('q').value, rows: document.querySelectorAll('li').length}))`);
  await p.fermer();
  const attendues = mode === 'temoin' ? initial : lignes(sc, QUERY);
  const delta = (k) => Math.round((m1[k] - m0[k]) * 1000 * 10) / 10;   // secondes → ms
  return {
    build, taux, scenario: nomSc, mode, attendues, ...perf,
    scriptMs: delta('ScriptDuration'), tacheMs: delta('TaskDuration'), layoutMs: delta('LayoutDuration'), styleMs: delta('RecalcStyleDuration'),
    complet: perf.value === QUERY && perf.rows === attendues, trace,
  };
}

function casListe(build) {
  const scs = build === 'prod' ? ['cpu', 'dom', 'domcap'] : ['cpu', 'dom'];
  const cas = [{ scenario: 'cpu', mode: 'temoin' }];
  for (const s of scs) for (const m of MODES) cas.push({ scenario: s, mode: m });
  return cas;
}
const tourner = (liste, k) => liste.map((_, i) => liste[(i + k) % liste.length]);

// Pistes de React et événements d'entrée extraits d'une trace (même lecture que scripts/react-tracks.mjs de l'auteur).
function extraire(evts) {
  const main = evts.find((e) => e.name === 'thread_name' && e.args?.name === 'CrRendererMain');
  const pistes = evts.filter((e) => e.name === 'TimeStamp' && e.args?.data?.track && e.args.data.start !== e.args.data.end)
    .map((e) => ({ piste: e.args.data.track, nom: e.args.data.name, debut: Number(e.args.data.start), fin: Number(e.args.data.end) }));
  const entrees = main ? evts.filter((e) => e.pid === main.pid && e.tid === main.tid && e.name === 'EventDispatch' && ['keydown', 'keypress', 'input'].includes(e.args?.data?.type))
    .map((e) => ({ type: e.args.data.type, debut: e.ts, fin: e.ts + e.dur })) : [];
  return { fil: !!main, pistes, entrees };
}

// Tâches du fil principal de la page d'au moins 30 ms (RunTask) et, pour chacune, ses événements enfants les plus longs.
function tachesDuFil(evts) {
  const fils = evts.filter((e) => e.name === 'thread_name' && e.args?.name === 'CrRendererMain');
  const out = [];
  for (const main of fils) {
    const du = evts.filter((e) => e.pid === main.pid && e.tid === main.tid && e.ph === 'X' && e.dur);
    const nav = evts.find((e) => e.pid === main.pid && e.name === 'navigationStart');
    const t0 = nav ? nav.ts : 0;
    for (const t of du.filter((e) => e.name === 'RunTask' && e.dur >= 30000)) {
      const enfants = {};
      for (const e of du) if (e !== t && e.ts >= t.ts && e.ts + e.dur <= t.ts + t.dur && e.name !== 'RunTask') enfants[e.name] = (enfants[e.name] || 0) + e.dur / 1000;
      const evalue = du.filter((e) => e.ts >= t.ts && e.ts + e.dur <= t.ts + t.dur && ['EvaluateScript', 'v8.evaluateModule', 'FunctionCall', 'ParseHTML'].includes(e.name))
        .map((e) => `${e.name}${e.args?.data?.url ? ' ' + e.args.data.url.split('/').slice(-2).join('/') : ''}${e.args?.data?.functionName ? ' ' + e.args.data.functionName : ''}`);
      out.push({ pid: main.pid, debut: Math.round((t.ts - t0) / 1000), duree: Math.round(t.dur / 1000), haut: Object.entries(enfants).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([n, d]) => `${n} ${Math.round(d)}`), scripts: [...new Set(evalue)] });
    }
  }
  return out;
}

const sortieJson = (f, objet) => fs.writeFileSync(f, JSON.stringify(objet, null, 1));

if (phase === 'serie') {
  const [build, taux, passages, sortie] = [args[0], Number(args[1]), Number(args[2]), args[3]];
  const res = [];
  // Échauffement non enregistré (série du 2026-12-14 09:39 : première frappe du premier cas à 160 ms, témoin hors bornes).
  const ech = await passageListe(build, taux, 'cpu', 'temoin', false);
  console.log(`échauffement ${build} cpu/temoin complet=${ech.complet} (non enregistré)`);
  for (let k = 0; k < passages; k++) {
    for (const c of tourner(casListe(build), k)) {
      const r = await passageListe(build, taux, c.scenario, c.mode, false);
      delete r.trace;
      res.push({ passage: k + 1, ...r });
      const inter = new Set((r.events || []).filter((e) => e.interactionId).map((e) => e.interactionId)).size;
      console.log(`${build} p${k + 1} ${c.scenario}/${c.mode}  ${r.erreur ? 'ERREUR ' + r.erreur : `complet=${r.complet} interactions=${inter} loafs=${r.loafs.length} rendues=${r.rowsRendered} commitées=${r.rowsCommitted} script=${r.scriptMs}`}`);
      sortieJson(sortie, { chrome: nav.version, userAgent: nav.userAgent, build, taux, gap: GAP, query: QUERY, scenarios: SCENARIOS, res });
    }
  }
} else if (phase === 'traces') {
  const [taux, passages, dossier] = [Number(args[0]), Number(args[1]), args[2]];
  fs.mkdirSync(dossier, { recursive: true });
  const resume = [];
  for (let k = 0; k < passages; k++) {
    for (const c of tourner(casListe('profiling').filter((x) => x.mode !== 'temoin'), k)) {
      const r = await passageListe('profiling', taux, c.scenario, c.mode, true);
      const nom = `trace-${c.scenario}-${c.mode}-p${k + 1}.json.gz`;
      if (r.trace) fs.writeFileSync(`${dossier}/${nom}`, zlib.gzipSync(JSON.stringify({ traceEvents: r.trace })));
      const ex = r.trace ? extraire(r.trace) : null;
      resume.push({ passage: k + 1, scenario: c.scenario, mode: c.mode, fichier: nom, complet: r.complet, attendues: r.attendues, rows: r.rows, ...ex });
      console.log(`trace p${k + 1} ${c.scenario}/${c.mode}  complet=${r.complet} pistes=${ex?.pistes.length} entrées=${ex?.entrees.length}`);
      sortieJson(`${dossier}/pistes.json`, { chrome: nav.version, taux, resume });
    }
  }
} else if (phase === 'chargement') {
  const [taux, passages, sortie] = [Number(args[0]), Number(args[1]), args[2]];
  const res = [];
  for (let k = 0; k < passages; k++) {
    for (const v of tourner(['react', 'flushsync'], k)) {
      const p = await nav.nouvellePage();
      // Émulation du banc composant-interactif-frameworks : 412 × 823, DPR 1,75, mobile, tactile, processeur bridé dès la navigation.
      await p.envoyer('Emulation.setDeviceMetricsOverride', { width: 412, height: 823, deviceScaleFactor: 1.75, mobile: true });
      await p.envoyer('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 });
      await p.envoyer('Emulation.setCPUThrottlingRate', { rate: taux });
      const arret = process.env.TRACE_CHARGEMENT && k < Number(process.env.TRACE_CHARGEMENT) ? await tracer(p) : null;
      await p.envoyer('Page.navigate', { url: `${BASE}/chargement/${v}` });
      const ok = await attendre(p, 'window.__pret && __pret.n > 0');
      await dormir(1000);
      const r = ok ? await p.evaluer('JSON.parse(JSON.stringify({pret: window.__pret, lt: __lt, loaf: __loaf, lignes: document.querySelectorAll("#liste .ligne").length, largeur: innerWidth, origine: performance.timeOrigin}))') : { erreur: 'jamais prêt' };
      if (arret) {
        const evts = await arret();
        const dossier = sortie.replace(/\.json$/, '-traces');
        fs.mkdirSync(dossier, { recursive: true });
        fs.writeFileSync(`${dossier}/trace-${v}-p${k + 1}.json.gz`, zlib.gzipSync(JSON.stringify({ traceEvents: evts })));
        r.taches = tachesDuFil(evts);
      }
      await p.fermer();
      res.push({ passage: k + 1, variante: v, taux, ...r, complet: ok && r.lignes === 1000 && r.pret?.n === 1000 });
      console.log(`chargement p${k + 1} ${v}  lignes=${r.lignes} prêt=${Math.round(r.pret?.t)} tâches longues=${(r.lt || []).map((x) => Math.round(x.d)).join(',')}`);
      sortieJson(sortie, { chrome: nav.version, taux, res });
    }
  }
} else {
  console.error('phase inconnue : serie | traces | chargement'); process.exitCode = 2;
}
await nav.fermer();
srv.kill();
