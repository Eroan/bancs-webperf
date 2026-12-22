// Banc fonctionnel : aucune durée mesurée. node banc.mjs brut/<série>.json
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { chromium, firefox, webkit } from 'playwright';
const lire = (n) => fs.readFileSync(new URL(`./pages/${n}`, import.meta.url), 'utf8');
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const page = `<!doctype html><html lang="fr"><meta charset="utf-8"><title>x</title><style>${lire('tableau.css')}</style><main><h1>Offres</h1>${lire('tableau.html')}</main><script type="module">${lire('tableau.js')}</script></html>`;
async function moteur([nom, type, options]) {
  const nav = await type.launch({ headless: true, ...options }), r = { moteur: nom, version: nav.version() };
  const ouvrir = async (js = true) => { const c = await nav.newContext({ javaScriptEnabled: js }); await c.route('**/*', (x) => x.fulfill({ contentType: 'text/html', body: page })); const p = await c.newPage(); p.erreurs = []; p.on('pageerror', (e) => p.erreurs.push(e.message)); await p.goto('https://banc.test/'); return p; };
  const etat = (p) => p.evaluate(() => ({ ordre: [...document.querySelectorAll('tbody tr')].map((l) => l.cells[0].textContent), sens: [...document.querySelectorAll('thead th')].map((t) => t.getAttribute('aria-sort')), annonce: document.querySelector('[role=status]')?.textContent ?? null, focus: document.activeElement === document.body ? 'page' : document.activeElement.textContent.trim() }));
  let p = await ouvrir();
  r.depart = await etat(p);
  await p.fill('[aria-label="Note Zénith"]', 'saisi');
  await p.evaluate(() => { window.ligne = document.querySelector('tbody').rows[1]; });
  const b = (n) => p.locator('thead th button').nth(n);
  await b(0).click(); r.offre_croissant = await etat(p);
  await b(0).click(); r.offre_decroissant = await etat(p);
  await b(1).focus(); await p.keyboard.press('Enter'); r.prix_croissant_clavier = await etat(p);
  await p.keyboard.press('Space'); r.prix_decroissant_clavier = await etat(p);
  await b(2).click(); r.date_croissant = await etat(p);
  r.saisie_conservee = await p.inputValue('[aria-label="Note Zénith"]');
  r.meme_ligne = await p.evaluate(() => ligne.isConnected && ligne.cells[0].textContent === 'Zénith');
  await p.addScriptTag({ content: axe }); r.axe = await p.evaluate(async () => (await axe.run('main')).violations.map((v) => v.id));
  r.arbre = await p.locator('table').ariaSnapshot(); r.arbre = r.arbre.split('\n').slice(0, 6).map((l) => l.trim());
  r.hauteur_bouton = await b(0).evaluate((x) => Math.round(x.getBoundingClientRect().height));
  r.erreurs = p.erreurs.length;
  p = await ouvrir(false); r.sans_javascript = { boutons: await p.locator('button').count(), lignes: await p.locator('tbody tr').count() };
  await nav.close(); return r;
}
const M = await Promise.all([['Chrome', chromium, { channel: 'chrome' }], ['Firefox', firefox, {}], ['WebKit', webkit, {}]].map(moteur));
fs.mkdirSync('brut', { recursive: true }); fs.writeFileSync(process.argv[2], JSON.stringify({ date: new Date().toISOString().slice(0, 10), moteurs: M }, null, 1));
