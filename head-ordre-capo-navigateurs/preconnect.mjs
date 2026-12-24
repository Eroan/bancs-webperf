// preconnect.mjs <passages> : le preconnect part-il pendant qu'un script synchrone d'une seconde bloque l'analyse ? Serveurs locaux sans bridage, aucune requête vers le tiers.
// Un profil neuf sur disque par page, page chargée 3 s après le lancement : dans un contexte Playwright isolé, preconnect reste sans effet sous Chrome.
import http from 'node:http'; import { mkdtempSync, rmSync } from 'node:fs'; import { tmpdir } from 'node:os';
import { chromium, firefox, webkit } from 'playwright';
let t0 = 0, cnx = null; const N = +process.argv[2] || 5;
const tiers = http.createServer((q, r) => r.end()); tiers.on('connection', () => { cnx ??= Date.now() - t0; }); tiers.listen(18792, '127.0.0.1');
const PC = '<link rel="preconnect" href="http://localhost:18792">', S = '<script src="/lent.js"></script>', PAGES = { seul: PC, avant: PC + S, apres: S + PC, aucun: S };
const site = http.createServer((q, r) => { if (q.url === '/lent.js') return setTimeout(() => r.end(''), 1000); const c = q.url.slice(1); if (PAGES[c]) t0 = Date.now(); r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); r.end('<!doctype html><title>x</title>' + (PAGES[c] ?? '') + '<body><p>texte'); }).listen(18791, '127.0.0.1');
const M = { chrome: [chromium, { channel: 'chrome' }], firefox: [firefox, { firefoxUserPrefs: { 'network.http.speculative-parallel-limit': 20 } }], webkit: [webkit, {}] };
for (const [moteur, [type, opt]] of Object.entries(M)) for (let i = 0; i < N; i++) for (const cas of Object.keys(PAGES).toSorted(() => Math.random() - .5)) {
  const profil = mkdtempSync(`${tmpdir()}/banc-capo-`); const c = await type.launchPersistentContext(profil, { headless: true, ...opt }); const p = await c.newPage(); await p.waitForTimeout(3000); cnx = null;
  await p.goto('http://localhost:18791/' + cas, { waitUntil: 'load' }); await p.waitForTimeout(500); console.log(JSON.stringify({ moteur, cas, cnx })); await c.close(); rmSync(profil, { recursive: true, force: true }); }
site.close(); tiers.close(); process.exit(0);
