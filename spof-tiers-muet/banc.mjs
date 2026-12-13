// Banc : un serveur « muet » accepte les connexions et ne répond jamais. Chaque cas est une page qui appelle une
// ressource de ce serveur ; on relève, FENETRE secondes après la navigation, si le premier rendu, DOMContentLoaded
// et load ont eu lieu, et quand. Tous les cas d'un moteur tournent en parallèle, chacun dans son contexte.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import net from 'node:net';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 2);
const FENETRE = +(process.env.FENETRE || 100);       // secondes d'observation
const FENETRE_DNS = +(process.env.FENETRE_DNS || 170);
const prises = [];
const muet = net.createServer((s) => { prises.push(s); s.on('error', () => {}); });   // accepte, ne répond jamais
await new Promise((ok) => muet.listen(0, '127.0.0.1', ok));
const M = `http://127.0.0.1:${muet.address().port}`;
const page = (tete, corps = '') => `<!doctype html><html><head><meta charset="utf-8"><title>banc</title>${tete}</head><body><p id="avant">contenu avant</p>${corps}<p id="fin">fin du document</p></body></html>`;
const CAS = {
  'temoin sans tiers': () => page(''),
  'script synchrone muet dans head': (m) => page(`<script src="${m}/tiers.js"></script>`),
  'script async blocking=render muet': (m) => page(`<script async blocking="render" src="${m}/tiers.js"></script>`),
  'feuille de style muette': (m) => page(`<link rel="stylesheet" href="${m}/tiers.css">`),
  'script async muet': (m) => page(`<script async src="${m}/tiers.js"></script>`),
  'script async fetchpriority=high muet': (m) => page(`<script async fetchpriority="high" src="${m}/tiers.js"></script>`),
  'script defer muet': (m) => page(`<script defer src="${m}/tiers.js"></script>`),
  'script module muet': (m) => page(`<script type="module" src="${m}/tiers.js"></script>`),
  'script synchrone muet en milieu de body': (m) => page('', `<script src="${m}/tiers.js"></script><p>contenu après</p>`),
  'script synchrone muet en fin de body': (m) => page('', `<p>contenu après</p><script src="${m}/tiers.js"></script>`),
  'script synchrone muet en milieu de body, quarante paragraphes avant': (m) => page('', `${'<p>Un paragraphe de contenu placé avant le script, assez long pour occuper une ligne entière de la page.</p>'.repeat(40)}<script src="${m}/tiers.js"></script><p>contenu après</p>`),
  'script synchrone dans head, requête mise en échec par le pilote': (m) => page(`<script src="${m}/tiers.js"></script>`),
};
const serveur = createServer((req, res) => {
  const cas = decodeURIComponent(new URL(req.url, 'http://x').searchParams.get('cas') || '');
  if (!CAS[cas] && cas !== 'dns') { res.writeHead(204); return res.end(); }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(cas === 'dns' ? page('<script src="http://tiers-muet.test/tiers.js"></script>') : CAS[cas](M));
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const O = `http://127.0.0.1:${serveur.address().port}`;
const SONDE = () => {
  window.__t = {};
  document.addEventListener('DOMContentLoaded', () => { window.__t.dcl = performance.now(); });
  window.addEventListener('load', () => { window.__t.load = performance.now(); });
  try { new PerformanceObserver((l) => { for (const e of l.getEntries()) if (e.name === 'first-contentful-paint') window.__t.fcp = e.startTime; }).observe({ type: 'paint', buffered: true }); } catch (e) { window.__t.erreur = String(e); }
};
const lire = (p) => p.evaluate(() => ({ fcp: window.__t?.fcp ?? null, dcl: window.__t?.dcl ?? null, load: window.__t?.load ?? null,
  finAnalysee: !!document.getElementById('fin'), avantPresent: !!document.getElementById('avant') })).catch((e) => ({ erreur: String(e).slice(0, 200) }));
async function unCas(navigateur, cas, fenetre) {
  const contexte = await navigateur.newContext();
  const p = await contexte.newPage();
  await p.addInitScript(SONDE);
  if (cas.includes('mise en échec')) await contexte.route('**/tiers.js', (r) => r.abort());
  const debut = Date.now();
  await p.goto(`${O}/?cas=${encodeURIComponent(cas)}`, { waitUntil: 'commit', timeout: 30000 });
  await new Promise((ok) => setTimeout(ok, fenetre * 1000 - (Date.now() - debut)));
  const r = await lire(p);
  await contexte.close().catch(() => {});
  return { cas, fenetre, ...r };
}
const MOTEURS = { chrome: () => chromium.launch({ channel: 'chrome', headless: true }), firefox: () => firefox.launch({ headless: true }), webkit: () => webkit.launch({ headless: true }) };
const resultats = { date: new Date().toISOString(), passages: PASSAGES, fenetre: FENETRE, fenetreDns: FENETRE_DNS, playwright: '1.65.0', versions: {}, mesures: [] };
for (let passage = 1; passage <= PASSAGES; passage++) {
  const lots = Object.entries(MOTEURS).map(async ([moteur, lancer]) => {
    const navigateur = await lancer();
    resultats.versions[moteur] = navigateur.version();
    const r = await Promise.all(Object.keys(CAS).map((cas) => unCas(navigateur, cas, FENETRE)));
    await navigateur.close();
    return r.map((x) => ({ moteur, passage, ...x }));
  });
  // Chrome seul : le domaine du tiers résolu vers une adresse non routable, la connexion pend jusqu'à l'expiration.
  lots.push((async () => {
    const navigateur = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP tiers-muet.test 10.255.255.1'] });
    const r = await unCas(navigateur, 'dns', FENETRE_DNS);
    await navigateur.close();
    return [{ moteur: 'chrome', passage, ...r, cas: 'script synchrone dans head, domaine résolu vers une adresse non routable (--host-resolver-rules)' }];
  })());
  resultats.mesures.push(...(await Promise.all(lots)).flat());
  console.log(`passage ${passage} terminé`);
}
for (const s of prises) s.destroy();
muet.close(); serveur.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; ${JSON.stringify(resultats.versions)}`);
