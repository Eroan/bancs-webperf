import fs from 'node:fs'; import os from 'node:os'; import { chromium, firefox, webkit } from 'playwright';
import { serveur, CAS } from './serveur.mjs';
const PASSAGES = +(process.env.PASSAGES || 5), SEMIS = JSON.stringify([{ titre: 'Bath', url: '/b' }, { titre: 'Leeds', url: '/l' }]);
await new Promise(r => serveur.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${serveur.address().port}/`;
const lancer = { chrome: () => chromium.launch({ channel: 'chrome' }), firefox: () => firefox.launch(), webkit: () => webkit.launch() };
const S = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', charge_debut: os.loadavg()[0], moteurs: {}, mesures: [], entrees: [] };
// Entrées piégées, sur l'extrait publié en-ligne.html : [valeur stockée, liens attendus]
const PIEGES = { 'absente': [null, 0], 'JSON illisible': ['{oups', 0], 'objet au lieu de liste': ['{"a":1}', 0], 'null': ['null', 0], 'liste vide': ['[]', 0],
  'élément null': ['[null,{"titre":"ok","url":"/a"}]', 1], 'javascript:': ['[{"titre":"x","url":"javascript:alert(1)"}]', 0],
  'autre origine': ['[{"titre":"x","url":"https://exemple.com/"}]', 0], 'titre non texte': ['[{"titre":5,"url":"/a"}]', 0],
  'balises dans le titre': ['[{"titre":"<img src=x onerror=window.__xss=1>","url":"/a"}]', 1], 'six éléments': [JSON.stringify(Array(6).fill({ titre: 'a', url: '/a' })), 4] };
async function page(b, valeur, cas, init) { const x = await b.newContext({ viewport: { width: 1000, height: 700 } }), g = await x.newPage(), erreurs = [];
  await g.goto(base + 'semer'); if (valeur !== null) await g.evaluate(v => localStorage.setItem('recherches', v), valeur);
  g.on('pageerror', e => erreurs.push(e.message)); if (init) await g.addInitScript(init);
  await g.goto(base + encodeURIComponent(cas)); return { x, g, erreurs } }
for (const [m, f] of Object.entries(lancer)) { const b = await f(); S.moteurs[m] = b.version();
  { const { x } = await page(b, SEMIS, 'temoin-vide'); await x.close() } // échauffement, non enregistré
  for (let i = 0; i < PASSAGES; i++) for (const [k, c] of Object.entries(CAS)) {
    const { x, g, erreurs } = await page(b, c.neuf ? null : SEMIS, k); await g.waitForTimeout(/module|async$/.test(k) ? 900 : 450);
    const o = await g.evaluate(() => { const fcp = performance.getEntriesByName('first-contentful-paint')[0]?.startTime ?? null, h = __s.filter(s => fcp !== null && s[0] >= fcp - 20).map(s => s[1]);
      return { fcp, hauts: [...new Set(h)], images: h.length, cls: __cls, liens: document.querySelectorAll('a').length } });
    S.mesures.push({ moteur: m, cas: k, passage: i, ...o, erreurs }); await x.close() }
  for (const [nom, [v, n]] of Object.entries(PIEGES)) { const { x, g, erreurs } = await page(b, v, 'en-ligne'); await g.waitForTimeout(50);
    S.entrees.push({ moteur: m, nom, attendu: n, erreurs, ...await g.evaluate(() => ({ liens: document.querySelectorAll('a').length, cache: document.getElementById('recherches-recentes').hidden, xss: !!window.__xss })) }); await x.close() }
  { const { x, g, erreurs } = await page(b, SEMIS, 'en-ligne', () => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('refusé', 'SecurityError') } }));
    S.entrees.push({ moteur: m, nom: 'stockage bloqué (simulé)', attendu: 0, erreurs, ...await g.evaluate(() => ({ liens: document.querySelectorAll('a').length, cache: document.getElementById('recherches-recentes').hidden, xss: false })) }); await x.close() }
  await b.close() }
S.charge_fin = os.loadavg()[0]; serveur.close();
fs.writeFileSync(`brut/serie-${PASSAGES}p-${S.date.replace(/[:.]/g, '-')}.json`, JSON.stringify(S, null, 1));
