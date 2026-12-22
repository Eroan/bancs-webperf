// Écarts d'hydratation : ce que React et Vue font du DOM servi, en production et en développement.
import { build } from 'esbuild'; import http from 'node:http'; import fs from 'node:fs'; import { chromium } from 'playwright';
const PASSAGES = +(process.env.PASSAGES || 15), N = +(process.env.N || 1500), out = 'dist'; fs.mkdirSync(out, { recursive: true });
const def = (m) => ({ 'process.env.NODE_ENV': `"${m}"`, __VUE_OPTIONS_API__: 'true', __VUE_PROD_DEVTOOLS__: 'false', __VUE_PROD_HYDRATION_MISMATCH_DETAILS__: 'false' });
for (const m of ['production', 'development']) for (const [f, e] of [['react', 'jsx'], ['vue', 'js']])
  await build({ entryPoints: [`src/${f}-client.${e}`], bundle: true, minify: m === 'production', define: def(m), jsx: 'automatic', outfile: `${out}/${f}-${m}.js`, logLevel: 'error' });
process.env.NODE_ENV = 'production'; const S = {};
for (const [f, e] of [['react', 'jsx'], ['vue', 'js']]) { await build({ entryPoints: [`src/${f}-serveur.${e}`], bundle: true, platform: 'node', format: 'cjs', define: def('production'), jsx: 'automatic', outfile: `${out}/${f}-serveur.cjs`, logLevel: 'error' }); S[f] = (await import(`./${out}/${f}-serveur.cjs`)).default; }
const srv = http.createServer(async (q, r) => { const u = new URL(q.url, 'http://x');
  if (u.pathname.endsWith('.js')) { r.setHeader('content-type', 'text/javascript'); return r.end(fs.readFileSync(out + u.pathname)); }
  const [, f, mode, cas] = u.pathname.split('/'); if (!S[f]) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', 'text/html; charset=utf-8');
  r.end(`<!doctype html><title>x</title><div id="r">${await S[f].rendu(cas, N)}</div><script>window.__p=${JSON.stringify({ cas, n: N })};window.__n={t:document.getElementById('t'),l:document.querySelector('.l'),e:document.getElementById('e')};window.__li=0;performance.mark('pret')</script><script src="/${f}-${mode}.js" defer></script>`); }).listen(0, '127.0.0.1');
await new Promise((o) => srv.on('listening', o)); const base = `http://127.0.0.1:${srv.address().port}`;
const nav = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const lignes = [];
const CAS = { react: ['temoin', 'texte', 'suspense', 'supprime', 'attribut'], vue: ['temoin', 'texte', 'structure', 'supprime', 'attribut'] };
for (const mode of ['production', 'development']) for (let p = 0; p < (mode === 'production' ? PASSAGES : 1); p++) for (const f of ['react', 'vue']) for (const cas of CAS[f]) {
  const c = await nav.newContext(), pg = await c.newPage(), cons = [], exc = [];
  pg.on('console', (m) => ['error', 'warning'].includes(m.type()) && cons.push(m.text().slice(0, 220))); pg.on('pageerror', (e) => exc.push(String(e.message).slice(0, 220)));
  const cdp = await c.newCDPSession(pg); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  await pg.goto(`${base}/${f}/${mode}/${cas}`); await pg.waitForFunction(() => window.__fin); await pg.waitForTimeout(80);
  const r = await pg.evaluate(() => { const n = window.__n, e = document.getElementById('e'); return { ms: +(window.__fin - window.__t0).toFixed(1), titreGarde: n.t === document.getElementById('t'), listeGardee: n.l === document.querySelector('.l'), elementGarde: n.e === e, texte: e.textContent, classe: e.className, dataX: e.getAttribute('data-x'), balise: e.tagName, err: window.__err }; });
  await pg.click('#b'); r.clic = await pg.textContent('#b');
  lignes.push({ mode, f, cas, p, ...r, cons, exc }); await c.close(); }
const v = nav.version(); await nav.close(); srv.close();
fs.writeFileSync('brut/serie.json', JSON.stringify({ date: new Date().toISOString().slice(0, 10), chromium: v, N, PASSAGES, lignes }, null, 1)); console.log(v, lignes.length, 'lignes');
