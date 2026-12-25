import http from 'node:http';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { chromium, firefox, webkit } from 'playwright';
const PASSAGES = +(process.env.PASSAGES || 5), DELAI = 10000;
const PW = JSON.parse(readFileSync(new URL('./node_modules/playwright/package.json', import.meta.url), 'utf8')).version;

const OUVRIR = `const ouvrir = (nom, maj) => new Promise((r, j) => {
  const q = indexedDB.open(nom, 1);
  q.onupgradeneeded = () => maj && maj(q.result); q.onsuccess = () => r(q.result); q.onerror = () => j(q.error);
});`;
const WORKER = `${OUVRIR}
onmessage = async e => {
  const { nom, copie } = e.data;
  const db = await ouvrir(nom, d => d.createObjectStore('a'));
  let morceau = new Blob(['0123456789']).slice(2, 5);
  if (copie) morceau = new Blob([await morceau.arrayBuffer()]);
  const t = db.transaction('a', 'readwrite');
  t.objectStore('a').put(morceau, 1);
  t.oncomplete = () => { db.close(); postMessage('écrit'); };
};`;
const PAGE = `<!doctype html><meta charset="utf-8"><title>Banc</title><script>${OUVRIR}
const fin = t => new Promise(r => { t.oncomplete = () => r('complete'); t.onabort = () => r('abort'); });
const lire = q => new Promise((r, j) => { q.onsuccess = () => r(q.result); q.onerror = () => j(q.error); });
const nom = () => 'b' + Math.random();
const CAS = {
  async transaction(ops, commit) {
    const db = await ouvrir(nom(), d => d.createObjectStore('a').add('un', 1));
    const t = db.transaction('a', 'readwrite'), s = t.objectStore('a'), f = fin(t);
    for (const [methode, cle] of ops) s[methode]('x', cle);
    if (commit) t.commit();
    const etat = await f;
    return etat + ' ' + JSON.stringify(await lire(db.transaction('a').objectStore('a').getAllKeys()));
  },
  async morceau(copie) {
    const n = nom(), w = new Worker('/worker.js');
    await new Promise((r, j) => { w.onmessage = r; w.onerror = j; w.postMessage({ nom: n, copie }); });
    w.terminate();
    await new Promise(r => setTimeout(r, 500));
    const db = await ouvrir(n), b = await lire(db.transaction('a').objectStore('a').get(1));
    return 'taille ' + b.size + ', contenu ' + await b.text();
  },
  async reecriture() {
    const db = await ouvrir(nom(), d => {
      const s = d.createObjectStore('a', { keyPath: 'id' }); s.createIndex('k', 'k');
      s.add({ id: 1, k: 'x' }); s.add({ id: 2, k: 'x' }); s.add({ id: 3, k: 'y' });
    });
    const vus = [], q = db.transaction('a', 'readwrite').objectStore('a').index('k').openCursor();
    return new Promise(r => q.onsuccess = () => {
      const c = q.result;
      if (!c || vus.length > 9) return r(vus.join());
      vus.push(c.primaryKey);
      if (vus.length === 1) c.update(c.value);
      c.continue();
    });
  },
  async ajoutEnFin() {
    const db = await ouvrir(nom(), d => { const s = d.createObjectStore('a'); for (let i = 1; i <= 4; i++) s.add('v', i); });
    const s = db.transaction('a', 'readwrite').objectStore('a'), vus = [], q = s.openCursor();
    return new Promise(r => q.onsuccess = () => {
      const c = q.result;
      if (!c) return r(vus.join());
      vus.push(c.key);
      if (c.key === 4) s.put('v', 5);
      c.continue();
    });
  }
};</script>`;
const CAS = {
  'doublon-puis-valide-commit': `CAS.transaction([['add', 1], ['put', 2]], true)`,
  'doublon-puis-valide-sans-commit': `CAS.transaction([['add', 1], ['put', 2]], false)`,
  'valide-puis-doublon-commit': `CAS.transaction([['put', 2], ['add', 1]], true)`,
  'morceau-de-blob': 'CAS.morceau(false)', 'morceau-copie': 'CAS.morceau(true)',
  'curseur-reecriture': 'CAS.reecriture()', 'curseur-ajout-en-fin': 'CAS.ajoutEnFin()' };
const MOTEURS = { chrome: [chromium, { channel: 'chrome', args: ['--use-mock-keychain', '--password-store=basic'] }], firefox: [firefox, {}], webkit: [webkit, {}] };

const srv = http.createServer((q, r) => {
  if (q.url === '/worker.js') { r.setHeader('content-type', 'text/javascript; charset=utf-8'); return r.end(WORKER); }
  if (q.url !== '/') { r.statusCode = 204; return r.end(); }
  r.setHeader('content-type', 'text/html; charset=utf-8'); r.end(PAGE);
}).listen(0, 'localhost');
await new Promise(r => srv.on('listening', r));
const mesures = [];
for (const profil of ['disque', 'ordinaire']) for (const [moteur, [type, opt]] of Object.entries(MOTEURS)) for (let n = 1; n <= PASSAGES; n++) {
  const dossier = mkdtempSync(join(tmpdir(), 'idb-'));
  let ctx, nav;
  if (profil === 'disque') { ctx = await type.launchPersistentContext(dossier, { headless: true, ...opt }); nav = ctx.browser(); }
  else { nav = await type.launch({ headless: true, ...opt }); ctx = await nav.newContext(); }
  const p = await ctx.newPage();
  await p.goto(`http://localhost:${srv.address().port}/`);
  const version = nav?.version() ?? await p.evaluate(() => navigator.userAgent.replace(/.*(?:Chrome|Firefox|Version)\/([\d.]+).*/, '$1'));
  for (const [cas, code] of Object.entries(CAS)) {
    const valeur = await Promise.race([p.evaluate(code).catch(e => 'ERREUR ' + e.message.split('\n')[0]), new Promise(r => setTimeout(r, DELAI, 'sans réponse'))]);
    mesures.push({ profil, moteur, version, passage: n, cas, valeur });
  }
  await ctx.close(); if (profil === 'ordinaire') await nav.close();
  rmSync(dossier, { recursive: true, force: true });
}
srv.close();
const date = new Date().toISOString();
writeFileSync(new URL(`./brut/serie-${PASSAGES}p-${date.replace(/[:.]/g, '-')}.json`, import.meta.url), JSON.stringify({ date, passages: PASSAGES, playwright: PW, mesures }, null, 1));
console.log(`${mesures.length} relevés écrits`);
