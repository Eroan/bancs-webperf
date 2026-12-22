// Trois écritures d'un middleware de cache devant un gestionnaire qui interroge l'origine (300 ms) ; écrit RESULTATS.md.
// Hono tourne ici sous Node : seul l'enchaînement des middlewares est en cause, le même que dans un Worker.
import { Hono } from 'hono';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';

const DELAI = 300;
let appels = 0;
const origine = createServer((q, r) => { appels++; setTimeout(() => r.end(`origine ${appels}`), DELAI); });
await new Promise((ok) => origine.listen(0, '127.0.0.1', ok));
const url = `http://127.0.0.1:${origine.address().port}/`;

const VARIANTES = {
  'pose `c.res`, puis `await next()`': async (c, next, copie) => { if (copie) { c.res = new Response(copie, { headers: { 'x-cache': 'HIT' } }); } await next(); },
  'pose `c.res`, puis `return` sans `next()`': async (c, next, copie) => { if (copie) { c.res = new Response(copie, { headers: { 'x-cache': 'HIT' } }); return; } await next(); },
  'rend la `Response`': async (c, next, copie) => { if (copie) return new Response(copie, { headers: { 'x-cache': 'HIT' } }); await next(); },
};
const lignes = [];
for (const [nom, mw] of Object.entries(VARIANTES)) {
  for (const copie of [null, 'copie en cache']) {
    const app = new Hono();
    app.use('*', (c, next) => mw(c, next, copie));
    app.get('*', async (c) => { const r = await fetch(url); return c.body(await r.text()); });
    appels = 0;
    const t = performance.now();
    let corps, entete, statut;
    const rep = await app.request('/'); corps = await rep.text(); entete = rep.headers.get('x-cache'); statut = rep.status;
    lignes.push({ nom, cache: copie ? 'succès' : 'absent (témoin)', appels, attendu: performance.now() - t >= DELAI - 5 ? 'oui' : 'non', corps, entete, statut });
  }
}
origine.close();
if (lignes.filter((l) => l.cache !== 'succès').some((l) => l.appels !== 1)) { console.error('TÉMOIN EN ÉCHEC', lignes); process.exit(1); }
const v = JSON.parse(readFileSync(new URL('./node_modules/hono/package.json', import.meta.url))).version;
const md = [`# Résultats : middleware de cache Hono et appel à \`next()\``, '', `Hono ${v}, Node ${process.versions.node}, origine simulée à ${DELAI} ms, ${new Date().toISOString().slice(0, 10)}.`, '',
  '| Middleware | Copie en cache | Appels à l\'origine | Réponse retenue par l\'origine | Corps rendu | `x-cache` | Statut |', '|---|---|---|---|---|---|---|',
  ...lignes.map((l) => `| ${l.nom} | ${l.cache} | ${l.appels} | ${l.attendu} | ${l.corps} | ${l.entete ?? 'absent'} | ${l.statut} |`), ''].join('\n');
writeFileSync(new URL('./RESULTATS.md', import.meta.url), md);
console.log(md);
