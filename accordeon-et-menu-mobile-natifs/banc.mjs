import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
import { chromium, firefox, webkit } from 'playwright';
const ICI = import.meta.dirname;
const srv = http.createServer((q, r) => { const f = path.join(ICI, 'www', new URL(q.url, 'http://x').pathname);
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); r.end(fs.readFileSync(f)); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok)); const O = `http://127.0.0.1:${srv.address().port}`;
const res = { date: new Date().toISOString().slice(0, 10), moteurs: {}, releves: {} };
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
for (const [nom, type, opt] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch(opt); res.moteurs[nom] = nav.version(); const R = (res.releves[nom] = {});
  const TAB = nom === 'webkit' ? 'Alt+Tab' : 'Tab'; // WebKit sous macOS : Alt+Tab parcourt liens et boutons
  const page = async (u, w = 1200, h = 800) => { const c = await nav.newContext({ viewport: { width: w, height: h } }); const p = await c.newPage(); await p.goto(O + u); await attendre(250); return p; };
  const ouverts = (p) => p.evaluate(() => [...document.querySelectorAll('details')].filter((d) => d.open).map((d) => d.id).join(','));
  // --- accordéon
  let p = await page('/accordeon.html');
  R['deux open, même name : ouverts au chargement'] = await ouverts(p);
  await p.click('#q1 summary'); await attendre(100); R['clic question 1'] = await ouverts(p);
  const y = () => p.evaluate(() => Math.round(document.querySelector('#q2 summary').getBoundingClientRect().top));
  await p.evaluate(() => scrollTo(0, 900)); await attendre(200); const avant = await y();
  await p.click('#q2 summary'); await attendre(300);
  R['clic question 2 : la 1 se ferme'] = await ouverts(p); R['question cliquée, position avant puis après (px)'] = `${avant} puis ${await y()}`;
  await p.focus('#q3 summary'); await p.keyboard.press('Enter'); await attendre(100); R['Entrée ouvre'] = (await ouverts(p)).includes('q3');
  await p.keyboard.press('Space'); await attendre(100); R['Espace ferme'] = !(await ouverts(p)).includes('q3');
  R['Ctrl+F : recherche intégrée'] = 'non pilotable';
  await p.context().close();
  p = await page('/accordeon.html?recalage'); await p.click('#q1 summary'); await attendre(100); await p.evaluate(() => scrollTo(0, 900)); await attendre(200);
  { const av = await p.evaluate(() => Math.round(document.querySelector('#q2 summary').getBoundingClientRect().top)); await p.click('#q2 summary'); await attendre(300);
    R['même geste avec recalage au toggle (px)'] = `${av} puis ${await p.evaluate(() => Math.round(document.querySelector('#q2 summary').getBoundingClientRect().top))}`; }
  await p.context().close();
  for (const [cle, u, lire] of [
    ['ancre #retour dans un details fermé : ouvert', '/accordeon.html#retour', () => document.getElementById('q2').open],
    ['ancre #dansp dans hidden=until-found : révélé', '/accordeon.html#dansp', () => !document.getElementById('p').hasAttribute('hidden')],
    ['ancre #dansp : aria-expanded mis à jour par beforematch', '/accordeon.html#dansp', () => document.getElementById('b').getAttribute('aria-expanded')],
    ['ancre #danscache dans hidden simple : révélé', '/accordeon.html#danscache', () => !document.getElementById('cache').hasAttribute('hidden')],
    ['fragment de texte dans un details fermé : ouvert', '/accordeon.html#:~:text=wapiti', () => document.getElementById('q2').open],
    ['fragment de texte dans hidden=until-found : révélé', '/accordeon.html#:~:text=quetzal', () => !document.getElementById('p').hasAttribute('hidden')],
  ]) { p = await page(u); await attendre(400); R[cle] = await p.evaluate(lire); await p.context().close(); }
  p = await page('/accordeon.html'); await p.focus('#q1 summary'); const suite = [];
  for (let i = 0; i < 2; i++) { await p.keyboard.press(TAB); suite.push(await p.evaluate(() => document.activeElement.closest('details')?.id ?? document.activeElement.id)); }
  R['Tab depuis la question 1 fermée : contenu replié sauté'] = suite.join(' > ');
  if (nom === 'chrome') {
    const s = await p.context().newCDPSession(p); const { nodes } = await s.send('Accessibility.getFullAXTree');
    const v = nodes.filter((n) => !n.ignored).map((n) => ({ role: n.role?.value, nom: n.name?.value, dep: n.properties?.find((x) => x.name === 'expanded')?.value.value }));
    R['arbre : question 1'] = JSON.stringify(v.filter((n) => /délais/.test(n.nom ?? '') && n.role !== 'StaticText' && n.role !== 'InlineTextBox'));
    R['arbre : titre sous summary role=button'] = JSON.stringify(v.filter((n) => /role button/.test(n.nom ?? '') && n.role !== 'StaticText' && n.role !== 'InlineTextBox'));
    const texte = async () => { const f = path.join(ICI, 'brut', 'impression.pdf'); await p.pdf({ path: f }); const t = execFileSync('pdftotext', [f, '-'], { encoding: 'utf8' }); fs.rmSync(f); return t; };
    R['impression : réponse repliée présente'] = /ornithorynque/.test(await texte());
    await p.addStyleTag({ content: '@media print { details::details-content { content-visibility: visible; } }' });
    R['impression : avec ::details-content en content-visibility visible'] = /ornithorynque/.test(await texte());
  }
  await p.context().close();
  // --- menu mobile
  const actif = (p) => p.evaluate(() => document.activeElement.id || document.activeElement.tagName);
  const etat = (p) => p.evaluate(() => document.getElementById('menu').matches(':popover-open'));
  p = await page('/menu.html', 390, 800);
  R['menu : fermé au départ, 390 px'] = await p.evaluate(() => getComputedStyle(document.getElementById('menu')).display);
  await p.focus('#burger'); await p.keyboard.press('Enter'); await attendre(200);
  R['menu : ouvert au clavier'] = await etat(p); R['menu : focus après ouverture'] = await actif(p);
  R['menu : couvre la hauteur malgré un en-tête en transform'] = await p.evaluate(() => { const r = document.getElementById('menu').getBoundingClientRect(); return `${Math.round(r.top)} à ${Math.round(r.bottom)} sur ${innerHeight}`; });
  const t = []; for (let i = 0; i < 9; i++) { await p.keyboard.press(TAB); t.push(await actif(p)); } R['menu : neuf Tab, page inerte'] = t.join(' > ');
  R['menu : page atteinte par Tab'] = t.some((x) => /lien/.test(x));
  await p.focus('#m4'); await p.keyboard.press('Escape'); await attendre(200); R['menu : Échap ferme'] = !(await etat(p)); R['menu : focus après Échap'] = await actif(p);
  R['menu : inert retiré'] = await p.evaluate(() => !document.querySelector('main').inert);
  await p.click('#burger'); await attendre(150); await p.mouse.click(20, 500); await attendre(200); R['menu : clic sur le voile ferme'] = !(await etat(p));
  await p.click('#burger'); await attendre(150); await p.mouse.move(20, 500); await p.mouse.wheel(0, 400); await attendre(400); R['menu : page défilée sous le menu (px)'] = await p.evaluate(() => scrollY);
  await p.click('#sms'); await attendre(100); R['menu : sous-menu ouvert, menu toujours ouvert'] = (await etat(p)) && (await p.evaluate(() => document.getElementById('sm').open));
  await p.click('#m1'); await attendre(200); R["menu : clic sur un lien d'ancre ferme"] = !(await etat(p));
  await p.click('#burger'); await attendre(150); await p.setViewportSize({ width: 1200, height: 800 }); await attendre(300);
  R['menu : passage à 1200 px, popover fermé et page active'] = !(await etat(p)) && (await p.evaluate(() => !document.querySelector('main').inert));
  R['menu : visible à 1200 px sans être ouvert'] = await p.evaluate(() => { const r = document.getElementById('m1').getBoundingClientRect(); return r.width > 0 && document.getElementById('m1').checkVisibility(); });
  await p.context().close();
  p = await page('/menu.html?sans-script', 390, 800); await p.focus('#burger'); await p.keyboard.press('Enter'); await attendre(200);
  const t2 = []; for (let i = 0; i < 9; i++) { await p.keyboard.press(TAB); t2.push(await actif(p)); } R['menu sans script : neuf Tab'] = t2.join(' > ');
  if (nom === 'chrome') { const s = await p.context().newCDPSession(p); const { nodes } = await s.send('Accessibility.getFullAXTree');
    R['arbre : bouton et menu ouvert'] = JSON.stringify(nodes.filter((n) => !n.ignored && ['button', 'navigation', 'dialog', 'group'].includes(n.role?.value)).map((n) => [n.role.value, n.name?.value, n.properties?.find((x) => x.name === 'expanded')?.value.value ?? null])); }
  await p.context().close(); await nav.close();
}
srv.close(); fs.writeFileSync(path.join(ICI, 'brut', 'serie.json'), JSON.stringify(res, null, 1)); console.log('brut/serie.json écrit');
