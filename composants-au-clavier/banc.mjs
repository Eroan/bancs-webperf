// Banc fonctionnel : aucune durée mesurée. Une ligne JSON par moteur dans brut/<série>.json.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { chromium, firefox, webkit } from 'playwright';
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const page = (n) => fs.readFileSync(new URL(`./pages/${n}.html`, import.meta.url), 'utf8');
const PAGES = Object.fromEntries(['carte', 'radio-dialogue', 'evitement', 'tiroir', 'contour', 'statut'].map((n) => [n, page(n)]));
const serie = process.argv[2];
const sortie = [];
for (const [moteur, type, options] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch({ headless: true, ...options });
  const r = { moteur, version: nav.version() };
  // Sous WebKit (réglage par défaut de Safari), Tab saute les liens : Option+Tab les parcourt.
  const TAB = moteur === 'webkit' ? 'Alt+Tab' : 'Tab';
  const ctx = await nav.newContext({ viewport: { width: 1000, height: 900 } });
  await ctx.route('http://banc.test/**', (x) => {
    const n = new URL(x.request().url()).pathname.slice(1);
    return x.fulfill({ contentType: 'text/html', body: PAGES[n] ?? '<title>autre</title>' });
  });
  const p = await ctx.newPage();
  const va = (n, v = '') => p.goto(`http://banc.test/${n}${v && `?v=${v}`}`);
  const actif = () => p.evaluate(() => document.activeElement.id || document.activeElement.tagName.toLowerCase());
  const regles = async () => { await p.addScriptTag({ content: axe }); return p.evaluate(async () => (await axe.run()).violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(', ')}`)); };
  const parcours = async (n, touche = TAB) => { const s = []; for (let i = 0; i < n; i++) { await p.keyboard.press(touche); s.push(await actif()); } return s; };

  // 1. Carte cliquable
  r.carte = {};
  await va('carte');
  const clic = async (s) => {
    await p.evaluate(() => { history.replaceState(0, '', '/carte'); clics.length = 0; });
    const b = await p.locator(s).boundingBox();
    await p.mouse.click(b.x + b.width / 2, b.y + b.height / 2); await p.waitForTimeout(80);
    return p.evaluate(() => ({ ancre: location.hash, boutons: clics.join() }));
  };
  for (const s of ['p1', 'c1', 'p2', 'c2', 'p3']) r.carte[s] = await clic('#' + s);
  const milieu = async (s) => {
    const b = await p.locator(s).boundingBox();
    const onglet = ctx.waitForEvent('page', { timeout: 2500 }).then((q) => { q.close(); return true; }, () => false);
    await p.mouse.click(b.x + 10, b.y + 5, { button: 'middle' }); return onglet;
  };
  r.carte.milieu_lien_etendu = await milieu('#p1');
  r.carte.milieu_role_link = await milieu('#s3');
  await va('carte');
  r.carte.tab = await p.evaluate(() => { document.querySelectorAll('.carte a').forEach((a, i) => { a.id = 'lien' + (i + 1); }); }).then(() => parcours(9));
  await p.locator('#temoin a').focus(); await p.keyboard.press('Enter'); r.carte.entree = await p.evaluate(() => location.hash);
  const contour = async (id, avant) => {
    await p.locator('#' + avant).focus(); let i = 0; while ((await actif()) !== id && i++ < 15) await p.keyboard.press(TAB);
    return p.evaluate((x) => { const s = getComputedStyle(document.getElementById(x)); return { actif: document.activeElement.id, contour: `${s.outlineStyle} ${s.outlineColor}`, ombre: s.boxShadow }; }, id);
  };
  r.carte.b1 = await contour('b1', 'c4'); r.carte.b2 = await contour('b2', 'c4');
  r.carte.axe = await regles();

  // 2. Groupe radio stylé et dialogue
  r.radio = {};
  await va('radio-dialogue'); await p.focus('#avant');
  r.radio.tab1 = (await parcours(1))[0];
  r.radio.contour_decor = await p.evaluate(() => getComputedStyle(document.querySelector('#s+.decor')).outlineStyle);
  await p.keyboard.press('ArrowRight'); r.radio.fleche = [await actif(), await p.evaluate(() => m.checked)];
  r.radio.tab2 = (await parcours(1))[0];
  for (const [d, id] of [['ouvre', 'd1'], ['ouvre2', 'd2']]) {
    await p.click('#' + d); r.radio[id + '_axe'] = await regles();
    if (moteur === 'chrome') {
      const s = await ctx.newCDPSession(p); await s.send('Accessibility.enable');
      const { nodes } = await s.send('Accessibility.getFullAXTree');
      r.radio[id + '_nom'] = nodes.filter((x) => x.role?.value === 'dialog').map((x) => x.name?.value);
    }
    await p.keyboard.press('Escape'); r.radio[id + '_retour'] = await actif();
  }

  // 3. Lien d'évitement
  r.evitement = {};
  for (const v of ['simple', 'tabindex', 'absente', 'cache']) {
    await va('evitement', v);
    const o = { premier: (await parcours(1))[0] };
    o.visible = await p.evaluate(() => { const b = ev.getBoundingClientRect(); return b.height > 0 && b.top >= 0; });
    if (o.premier === 'ev') { await p.keyboard.press('Enter'); await p.waitForTimeout(80); o.apres_entree = await actif(); o.tab_suivant = (await parcours(1))[0]; }
    await va('evitement', v); o.axe = await regles(); r.evitement[v] = o;
  }
  if (moteur === 'webkit') { await va('evitement', 'simple'); r.evitement.tab_nu = await parcours(1, 'Tab'); }

  // 4. Tiroir fermé
  r.tiroir = {};
  for (const v of ['transform', 'aria-hidden', 'visibility', 'inert']) { await va('tiroir', v); r.tiroir[v] = { tab: await parcours(5), axe: await regles() }; }

  // 5. Contour, ordre, piège
  r.contour = {};
  await va('contour');
  for (const id of ['defaut', 'sans', 'ombre', 'secours', 'double']) { await va('contour'); await p.evaluate(() => { const b = document.createElement('button'); b.id = 'zero'; document.querySelector('h1').after(b); }); r.contour[id] = await contour(id, 'zero'); }
  await va('contour'); r.contour.axe = await regles();
  await va('contour'); r.contour.ordre = await parcours(9);
  await p.focus('#piege'); r.contour.piege = [...await parcours(3), ...await parcours(1, 'Shift+' + TAB)];
  if (moteur !== 'webkit') {
    await p.emulateMedia({ forcedColors: 'active' });
    for (const id of ['ombre', 'secours']) { await va('contour'); await p.evaluate(() => { const b = document.createElement('button'); b.id = 'zero'; document.querySelector('h1').after(b); }); r.contour['force_' + id] = await contour(id, 'zero'); }
  }

  // 6. Messages de statut : exposition des régions (Chrome, CDP), focus gardé, message répété
  r.statut = {};
  await va('statut'); await p.focus('#ajout');
  for (let i = 0; i < 2; i++) { await p.keyboard.press('Enter'); await p.waitForTimeout(300); }
  r.statut.actif = await actif(); r.statut.mutations = await p.evaluate(() => mutations);
  if (moteur === 'chrome') {
    const s = await ctx.newCDPSession(p); await s.send('Accessibility.enable'); await s.send('DOM.enable'); const { root } = await s.send('DOM.getDocument');
    for (const id of ['annonce', 'erreur', 'poli', 'sortie', 'muet']) {
      const { nodeId } = await s.send('DOM.querySelector', { nodeId: root.nodeId, selector: '#' + id });
      const { nodes } = await s.send('Accessibility.getPartialAXTree', { nodeId, fetchRelatives: false });
      r.statut[id] = nodes[0].ignored ? 'ignoré' : { role: nodes[0].role?.value, ...Object.fromEntries((nodes[0].properties ?? []).filter((x) => /live|atomic|relevant/.test(x.name)).map((x) => [x.name, x.value.value])) };
    }
  }
  sortie.push(r); await nav.close();
}
const axeV = JSON.parse(fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/package.json'))).version;
fs.writeFileSync(`brut/${serie}.json`, JSON.stringify({ axe: axeV, moteurs: sortie }, null, 1));
