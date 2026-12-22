import { Miniflare, convertV4MiniflareOptions } from 'miniflare';
import { writeFileSync, readFileSync, mkdirSync } from 'node:fs';
import os from 'node:os';
import { construireIndex, lireIndex, CLE_INDEX } from './index-des-cles.js';

const versions = { workerd: JSON.parse(readFileSync('node_modules/workerd/package.json')).version, miniflare: JSON.parse(readFileSync('node_modules/miniflare/package.json')).version, node: process.version };
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
const cles = (prefixe, n) => Array.from({ length: n }, (_, i) => `${prefixe}:fr:page:${i}`);
const PRESENTES = cles('site', 1000), ABSENTES = cles('inconnu', 1000);

async function instance(liaisons = {}) {
  const mf = new Miniflare(convertV4MiniflareOptions({ name: 'banc', modules: [{ type: 'ESModule', path: 'worker.js' }, { type: 'ESModule', path: 'index-des-cles.js' }], compatibilityDate: '2026-12-01', kvNamespaces: ['ESPACE'], bindings: { RAFRAICHIR: 1, AGE_MAX: 86400, ...liaisons } }));
  const kv = await mf.getKVNamespace('ESPACE');
  const appel = async (chemin, cle = '') => { const r = await mf.dispatchFetch(`http://banc${chemin}?cle=${encodeURIComponent(cle)}`); const t = await r.text(); if (!r.ok) return { erreur: `${r.status} ${t.split('\n')[0].slice(0, 160)}` }; return JSON.parse(t); };
  return { mf, kv, appel, compte: () => appel('/compte') };
}
const remplir = async (kv, l) => { for (const c of l) await kv.put(c, `v-${c}`); };
const juste = (l, r) => r.filter((x, i) => x.v === `v-${l[i]}`).length;
const enSerie = async (appel, chemin, l) => { const r = []; for (const c of l) r.push(await appel(chemin, c)); return r; };

const cas = {
  async temoinSansIndex() {
    const { mf, appel, compte } = await instance();
    const r = await enSerie(appel, '/direct', ABSENTES); const c = await compte(); await mf.dispose();
    return { nulls: r.filter((x) => x.v === null).length, ...c };
  },
  async absentesAvecIndex() {
    const { mf, kv, appel, compte } = await instance({ RAFRAICHIR: 60 });
    await kv.put(CLE_INDEX, construireIndex(PRESENTES));
    const r = await enSerie(appel, '/index', ABSENTES); const c = await compte(); await mf.dispose();
    const f = lireIndex(construireIndex(PRESENTES));
    return { nulls: r.filter((x) => x.v === null).length, fauxPositifsAttendus: ABSENTES.filter((x) => f.contient(x)).length, ...c };
  },
  async presentesAvecIndex() {
    const { mf, kv, appel, compte } = await instance({ RAFRAICHIR: 60 });
    await remplir(kv, PRESENTES); await kv.put(CLE_INDEX, construireIndex(PRESENTES));
    const r = await enSerie(appel, '/index', PRESENTES); const c = await compte(); await mf.dispose();
    return { valeursJustes: juste(PRESENTES, r), ...c };
  },
  async cleAjouteeEtSupprimee() {
    const { mf, kv, appel } = await instance();
    await remplir(kv, PRESENTES); await kv.put(CLE_INDEX, construireIndex(PRESENTES));
    await appel('/index', PRESENTES[0]); await attendre(200);
    const nouvelle = 'site:fr:page:été-2026'; await kv.put(nouvelle, 'v'); await attendre(1200);
    await appel('/index', nouvelle); await attendre(200);
    const sansMiseAJour = (await appel('/index', nouvelle)).v;
    await kv.put(CLE_INDEX, construireIndex([...PRESENTES, nouvelle])); await attendre(1200);
    await appel('/index', nouvelle); await attendre(200);
    const apresReecriture = (await appel('/index', nouvelle)).v;
    await kv.delete(PRESENTES[1]); const avant = await appel('/compte'); const supprimee = (await appel('/index', PRESENTES[1])).v; const apres = await appel('/compte');
    // Retour arrière : index supprimé, une clé qu'il ignorait redevient visible au rechargement suivant.
    const tardive = 'site:fr:page:tardive'; await kv.put(tardive, 'v'); const avantRetrait = (await appel('/index', tardive)).v;
    await kv.delete(CLE_INDEX); await attendre(1200); await appel('/index', tardive); await attendre(200);
    const apresRetrait = (await appel('/index', tardive)).v;
    await mf.dispose();
    return { avantRetrait, apresRetrait, sansMiseAJour, apresReecriture, supprimee, lecturesPourSupprimee: apres.cles - avant.cles };
  },
  async indexInutilisable() {
    const s = {};
    for (const [nom, ecrire, liaisons] of [
      ['absent', async () => {}, {}],
      ['tronqué', async (kv) => kv.put(CLE_INDEX, construireIndex(PRESENTES).slice(0, 500)), {}],
      ['autre contenu', async (kv) => kv.put(CLE_INDEX, JSON.stringify(PRESENTES)), {}],
      ['trop ancien', async (kv) => kv.put(CLE_INDEX, construireIndex([], { maintenant: Date.now() - 7200e3 })), { AGE_MAX: 3600 }],
      ['trop ancien, témoin sans limite d’âge', async (kv) => kv.put(CLE_INDEX, construireIndex([], { maintenant: Date.now() - 7200e3 })), {}],
    ]) {
      const { mf, kv, appel, compte } = await instance(liaisons); const l = PRESENTES.slice(0, 50);
      await remplir(kv, l); await ecrire(kv); await appel('/index', l[0]); await attendre(200);
      const r = await enSerie(appel, '/index', l); s[nom] = { valeursJustes: juste(l, r), sur: l.length, erreurs: r.filter((x) => x.erreur).length, lecturesIndex: (await compte()).index }; await mf.dispose();
    }
    return s;
  },
  async simultaneesIsolatNeuf() {
    const s = {};
    for (const chemin of ['/index', '/partagee']) {
      const { mf, kv, appel, compte } = await instance({ RAFRAICHIR: 60 }); const l = PRESENTES.slice(0, 50);
      await remplir(kv, l); await kv.put(CLE_INDEX, construireIndex(PRESENTES));
      const r = await Promise.all(l.map((c) => appel(chemin, c)));
      s[chemin] = { reponses: r.length, erreurs: r.filter((x) => x.erreur).length, exemple: r.find((x) => x.erreur)?.erreur ?? null, justes: chemin === '/index' ? juste(l, r) : r.filter((x) => x.octets > 0).length, lecturesIndex: (await compte()).index };
      await mf.dispose();
    }
    return s;
  },
  async verificationALaConstruction() { // la garde doit se déclencher sur l'empreinte signée du premier jet
    const source = readFileSync('index-des-cles.js', 'utf8'), fautive = source.replace('(b | 1) >>> 0', '(b >>> 0) | 1');
    const module = await import('data:text/javascript,' + encodeURIComponent(fautive));
    let garde = 'muette'; try { module.construireIndex(PRESENTES); } catch (e) { garde = e.message; }
    const accents = ['été', 'brève/à-la-une', '日本', '']; const f = lireIndex(construireIndex(accents));
    return { sourceModifiee: fautive !== source, garde, accentsTrouves: accents.filter((c) => f.contient(c)).length, surAccents: accents.length, listeVide: lireIndex(construireIndex([])).contient('x') };
  },
  async tailleEtFauxPositifs() {
    const n = 158000, l = Array.from({ length: n }, (_, i) => `site-${i % 400}:fr:page:/rubrique-${i % 37}/article-${i}`);
    const s = { n };
    const autres = Array.from({ length: 200000 }, (_, i) => `site-${i % 400}:fr:page:/rubrique-${i % 37}/absent-${i}`);
    for (const fp of [0.01, 0.001]) { const t = construireIndex(l, { fauxPositifs: fp }); const f = lireIndex(t); s[`filtre ${fp}`] = { octets: t.byteLength, presentesTrouvees: l.filter((c) => f.contient(c)).length, fauxPositifsPct: +(100 * autres.filter((c) => f.contient(c)).length / autres.length).toFixed(3) }; }
    const json = JSON.stringify(l), bloom = construireIndex(l); s.jsonOctets = Buffer.byteLength(json);
    const mediane = (fn) => { const d = []; for (let i = 0; i < 16; i++) { const t = performance.now(); fn(); d.push(performance.now() - t); } d.shift(); d.sort((a, b) => a - b); return +d[7].toFixed(3); };
    s.decodageMs = { filtre: mediane(() => lireIndex(bloom)), json: mediane(() => new Set(JSON.parse(json))) };
    global.gc(); const m0 = process.memoryUsage().heapUsed; const garde = new Set(JSON.parse(json)); global.gc(); s.memoireSetOctets = process.memoryUsage().heapUsed - m0; s.garde = garde.size;
    return s;
  },
};
const passages = Number(process.env.PASSAGES || 3), sortie = { date: new Date().toISOString(), versions, charge: { debut: os.loadavg() }, passages: [] };
for (let p = 0; p < passages; p++) { const r = {}; for (const [nom, f] of Object.entries(cas)) r[nom] = await f(); sortie.passages.push(r); console.error(`passage ${p + 1} terminé`); }
sortie.charge.fin = os.loadavg();
mkdirSync('brut', { recursive: true });
const nom = `brut/${process.env.NOM || 'essai'}-${sortie.date.slice(0, 16).replace(/[:T]/g, '-')}.json`;
writeFileSync(nom, JSON.stringify(sortie, null, 1)); console.log(nom);
