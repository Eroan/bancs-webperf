// Banc fonctionnel : aucune durée publiée. node banc.mjs brut/<série>.json
import fs from 'node:fs'; import http from 'node:http'; import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
import { chromium, firefox, webkit } from 'playwright';
const lire = (n) => fs.readFileSync(new URL(`./pages/${n}`, import.meta.url), 'utf8');
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
const VP = '<meta name="viewport" content="width=device-width, initial-scale=1">';
const doc = (corps, tete = '', vp = VP) => `<!doctype html><html lang="fr"><head><meta charset="utf-8">${vp}<title>Banc</title>${tete}</head><body>${corps}</body></html>`;
async function arbre(p) {
  const s = await p.context().newCDPSession(p); await s.send('Accessibility.enable'); const { nodes } = await s.send('Accessibility.getFullAXTree');
  return nodes.filter((n) => !n.ignored).map((n) => ({ role: n.role?.value, nom: n.name?.value ?? '', valeur: n.value?.value }));
}
async function violations(p) { await p.addScriptTag({ content: axe }); return p.evaluate(async () => (await axe.run('body', { resultTypes: ['violations'] })).violations.map((v) => v.id).filter((i) => !['region', 'page-has-heading-one', 'landmark-one-main'].includes(i))); }
const compte = (a, roles) => Object.fromEntries(roles.map((r) => [r, a.filter((n) => n.role === r).length]));
const ROLES = ['table', 'row', 'columnheader', 'rowheader', 'cell'];
const LECTEUR = '<style>.lecteur{position:absolute;inline-size:1px;block-size:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}</style>';

async function moteur([nom, type, options]) {
let courant = '', journal = [];
const serveur = http.createServer((q, r) => {
  const u = q.url.split('?')[0], fin = (t, b) => { r.writeHead(200, { 'content-type': t, 'cache-control': 'no-store' }); r.end(b); };
  if (u === '/favicon.ico') { r.writeHead(204); return r.end(); }
  if (u !== '/') journal.push([u, Date.now()]);
  if (u === '/') return fin('text/html; charset=utf-8', courant);
  if (u === '/visuel.png') return fin('image/png', PNG);
  if (u === '/lent.js') return setTimeout(() => { journal.push(['fin-lent', Date.now()]); fin('text/javascript', ''); }, 600);
  if (u === '/a.js') return fin('text/javascript', 'export default "a"');
  if (u === '/b.js') return fin('text/javascript', 'export default "b"');
  r.writeHead(404); r.end();
});
await new Promise((f) => serveur.listen(0, '127.0.0.1', f));
const BASE = `http://127.0.0.1:${serveur.address().port}/`;
async function page(nav, html, options = {}) { courant = html; journal = []; const c = await nav.newContext(options), p = await c.newPage(); p.erreurs = []; p.on('pageerror', (e) => p.erreurs.push(e.message)); p.on('console', (m) => /error|warning/.test(m.type()) && p.erreurs.push(m.text())); await p.goto(BASE); return p; }
  const nav = await type.launch({ headless: true, ...options }), r = { moteur: nom, version: nav.version() }; let p;
  // 6. image absente sur mobile
  const IMG = { display_none_seul: '<img class="grand-ecran" src="/visuel.png" alt="" width="600" height="400">', lazy_et_display_none: '<img loading="lazy" class="grand-ecran" src="/visuel.png" alt="" width="600" height="400">', picture_source_vide: lire('image-absente.html') };
  for (const [cas, h] of Object.entries(IMG)) for (const l of [375, 1280]) {
    p = await page(nav, doc(`<script src="/lent.js"></script>${h}`, `<style>${lire('image-absente.css')}</style>`), { viewport: { width: l, height: 800 } }); await p.waitForTimeout(500);
    const d = journal.filter((j) => j[0] === '/visuel.png'), f = journal.find((j) => j[0] === 'fin-lent');
    r[`image ${cas} ${l}`] = { demandes: d.length, avant_la_fin_du_script: d.length ? d[0][1] < f[1] : null, boite: await p.evaluate(() => Math.round(document.querySelector('img').getBoundingClientRect().height)) }; await p.context().close();
  }
  // 8. deux import maps
  const carte = (o) => `<script type="importmap">${JSON.stringify({ imports: o })}</script>`;
  const lance = '<script type="module">window.r={};for(const n of ["a","b"]){try{r[n]=(await import(n)).default}catch(e){r[n]="erreur"}}window.fini=1</script>';
  for (const [cas, h] of Object.entries({ une_carte: carte({ a: '/a.js', b: '/b.js' }), deux_cartes: carte({ a: '/a.js' }) + carte({ b: '/b.js' }), meme_nom_deux_fois: carte({ a: '/a.js', b: '/b.js' }) + carte({ a: '/b.js' }) })) {
    p = await page(nav, doc(h + lance)); await p.waitForFunction('window.fini'); r[`importmap ${cas}`] = await p.evaluate('r'); r[`importmap ${cas}`].message = p.erreurs.length > 0; await p.context().close();
  }
  // 9. datalist
  for (const [cas, js] of [['sans_script', ''], ['avec_script', `<script>${lire('datalist.js')}</script>`]]) {
    p = await page(nav, doc(`<form>${lire('datalist.html')}</form>${js}`)); const v = {};
    for (const t of ['Nice', 'Lyon', '']) { await p.fill('#ville', t); v[t || 'vide'] = await p.evaluate(() => document.querySelector('form').checkValidity()); }
    r[`datalist ${cas}`] = v; await p.context().close();
  }
  // 5. until-found : visibilité réelle du texte
  const PAN = '<h3><button type="button" aria-expanded="false" aria-controls="r1">Question</button></h3><div id="r1" hidden="until-found"><p>REPONSECACHEE</p></div>';
  for (const [cas, css] of [['sans_regle', ''], ['avec_regle', lire('until-found.css')]]) {
    const h = doc(PAN, `<style>${css}</style>`), voit = (x) => x.locator('#r1 p').evaluate((e) => e.checkVisibility());
    p = await page(nav, h); const o = { ecran: await voit(p) }; await p.emulateMedia({ media: 'print' }); o.media_print = await voit(p); await p.context().close();
    p = await page(nav, h, { javaScriptEnabled: false }); o.sans_javascript = await voit(p); await p.context().close();
    if (nom === 'Chrome') { p = await page(nav, h); fs.writeFileSync('brut/tmp.pdf', await p.pdf()); o.dans_le_pdf = execFileSync('pdftotext', ['brut/tmp.pdf', '-']).toString().includes('REPONSECACHEE'); fs.unlinkSync('brut/tmp.pdf'); await p.context().close(); }
    r[`until-found ${cas}`] = o;
  }
  // 10. text-box
  p = await page(nav, doc('<button class="bouton">Écrire</button><br><button class="repli">Écrire</button>', `<style>button{font:16px Arial;border:0}${lire('bouton.css')}.repli{padding:.6em 1.2em;line-height:1.2}</style>`));
  r['text-box'] = await p.evaluate(() => ({ applique: CSS.supports('text-box: trim-both cap alphabetic'), rogne: Math.round(document.querySelector('.bouton').getBoundingClientRect().height * 10) / 10, repli: Math.round(document.querySelector('.repli').getBoundingClientRect().height * 10) / 10 })); r[':heading'] = await p.evaluate(() => CSS.supports('selector(:heading)')); await p.context().close();
  // extrait de console des tableaux
  p = await page(nav, doc(lire('tableau-simple.html') + lire('tableau-deux-niveaux.html') + '<table><tr><td>a</td></tr></table>' + lire('wp-bloc-tableau.html') + lire('wp-rendu.html') + '<table role="presentation"><tr><td>a</td></tr></table>', LECTEUR));
  r['controle tableaux'] = await p.evaluate(lire('controle-tableaux.js')); r['axe tableaux'] = await violations(p); await p.context().close();
  // 7. viewport (Chrome et WebKit : isMobile n'existe pas sous Firefox)
  if (nom !== 'Firefox') for (const [cas, vp] of [['avec_initial_scale', VP], ['sans_initial_scale', '<meta name="viewport" content="width=device-width">']]) for (const l of [0, 600, 1000]) {
    p = await page(nav, doc(`<p>Texte</p>${l ? `<div style="width:${l}px;height:20px;background:red"></div>` : ''}`, '<style>body{margin:0}</style>', vp), { viewport: { width: 390, height: 800 }, isMobile: true, hasTouch: true, deviceScaleFactor: 3 }); await p.waitForTimeout(300);
    r[`viewport ${cas} ${l}`] = await p.evaluate(() => ({ echelle: Math.round(visualViewport.scale * 100) / 100, largeur_vue: Math.round(visualViewport.width), mise_en_page: document.documentElement.clientWidth })); await p.context().close();
  }
  if (nom === 'Chrome') {
    // 1 et 2. tableaux
    const g = (roles) => { const a = (x) => roles ? ` role="${x}"` : ''; return `<div style="display:grid;grid-template-columns:1fr 1fr"${a('table')}>${['Mode', 'Prix'].map((t) => `<div${a('columnheader')}>${t}</div>`).join('')}${['Relais', '3,90'].map((t) => `<div${a('cell')}>${t}</div>`).join('')}</div>`; };
    const T = { simple: lire('tableau-simple.html'), libelles_complets: lire('tableau-deux-niveaux.html'), wordpress_bloc_d_origine: lire('wp-bloc-tableau.html'), wordpress_bloc_filtre: lire('wp-rendu.html'), grille_sans_role: g(0), grille_avec_roles: g(1), table_display_grid: '<style>table{display:grid}</style>' + lire('tableau-simple.html'), table_tout_en_block: '<style>table,caption,thead,tbody,tr,th,td{display:block}</style>' + lire('tableau-simple.html') };
    for (const [cas, h] of Object.entries(T)) { p = await page(nav, doc(h, LECTEUR)); const a = await arbre(p); r[`tableau ${cas}`] = { ...compte(a, ROLES), nom: a.find((n) => n.role === 'table')?.nom ?? null, axe: await violations(p) }; await p.context().close(); }
    // 3. noms
    for (const ext of ['button', 'a']) for (const e of ['div', 'section', 'figure', 'article', 'aside', 'blockquote', 'nav']) {
      const o = ext === 'a' ? 'a href="/x"' : 'button';
      p = await page(nav, doc(`<${o}><${e}>Offre exemple</${e}></${ext}>`)); const a = await arbre(p); const n = a.find((x) => x.role === (ext === 'a' ? 'link' : 'button')); r[`nom ${ext} > ${e}`] = { nom: n?.nom ?? null, axe: await violations(p) }; await p.context().close();
    }
    const FIG = '<figure><img src="/visuel.png" alt="Atelier" width="60" height="40"><figcaption>Offre exemple</figcaption></figure>';
    for (const [cas, h, role] of [['temoin bouton vide', '<button></button>', 'button'], ['temoin lien vide', '<a href="/x"></a>', 'link'], ['button > figure, image et legende', `<button>${FIG}</button>`, 'button'], ['a > figure, image et legende', `<a href="/x">${FIG}</a>`, 'link'], ['a > article, titre et texte', '<a href="/x"><article><h3>Offre exemple</h3><p>10 %</p></article></a>', 'link'], ['lien dans la legende', FIG.replace('Offre exemple', '<a href="/x">Offre exemple</a>'), 'link']]) {
      p = await page(nav, doc(h)); const a = await arbre(p); r[`nom ${cas}`] = { nom: a.find((x) => x.role === role)?.nom ?? null, axe: await violations(p) }; await p.context().close();
    }
    // 4. header, footer
    for (const e of ['body', 'main', 'section', 'article', 'aside', 'nav', 'div']) { const i = '<header>Haut</header><footer>Bas</footer>'; p = await page(nav, doc(e === 'body' ? i : `<${e}>${i}</${e}>`)); r[`zones ${e}`] = compte(await arbre(p), ['banner', 'contentinfo', 'sectionheader', 'sectionfooter']); await p.context().close(); }
    // 11. select personnalisable
    p = await page(nav, doc('<label for="c">Coupe</label><select id="c"><button><selectedcontent></selectedcontent></button><option value="d"><span class="n">Droite</span><span class="lecteur">, </span><span class="d">près du corps</span></option><option value="l"><span class="n">Large</span></option></select>', `<style>select,::picker(select){appearance:base-select}selectedcontent :not(.n){display:none}</style>${LECTEUR}`));
    let a = await arbre(p); const ferme = a.find((n) => n.role === 'combobox'); await p.focus('#c'); await p.keyboard.press('Space'); await p.waitForTimeout(200); a = await arbre(p);
    r['select personnalisable'] = { nom: ferme?.nom, valeur_ferme: ferme?.valeur, options: a.filter((n) => n.role === 'option').map((n) => n.nom) }; await p.context().close();
  }
  await nav.close(); serveur.close(); return r;
}
const t0 = Date.now(), M = await Promise.all([['Chrome', chromium, { channel: 'chrome' }], ['Firefox', firefox, {}], ['WebKit', webkit, {}]].map(moteur));   // un serveur par moteur
fs.writeFileSync(process.argv[2], JSON.stringify({ date: new Date().toISOString().slice(0, 10), moteurs: M }, null, 1)); console.error(`banc : ${Math.round((Date.now() - t0) / 1000)} s`);
