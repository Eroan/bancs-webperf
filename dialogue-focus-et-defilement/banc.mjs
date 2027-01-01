// Banc fonctionnel : aucune durée mesurée. Usage : node banc.mjs <série>
import fs from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';
const html = (css) => `<!doctype html><html lang="fr"><title>dialogue</title><style>body{margin:0;height:4000px}${css}</style>
<button id="ouvre">Ouvrir</button>
<dialog id="d" aria-labelledby="t"><h2 id="t">Titre</h2><button id="ferme">Fermer</button></dialog>
<script>const d=document.getElementById('d'),o=document.getElementById('ouvre');
o.addEventListener('click',()=>d.showModal());document.getElementById('ferme').addEventListener('click',()=>d.close());
if(location.hash==='#script')d.addEventListener('close',()=>o.focus());</script></html>`;
const REGLE = 'html:has(dialog:modal){overflow:hidden}';
const lignes = [];
for (const [moteur, type, options] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch({ headless: true, ...options });
  const ctx = await nav.newContext({ viewport: { width: 1000, height: 800 } });
  await ctx.route('http://banc.test/**', (x) => x.fulfill({ contentType: 'text/html', body: html(x.request().url().includes('regle') ? REGLE : '') }));
  const r = { moteur, version: nav.version(), focus: {}, defilement: {} };
  const actif = (p) => p.evaluate(() => document.activeElement.id || document.activeElement.tagName.toLowerCase());
  for (const script of [false, true]) for (const mode of ['clic', 'clavier']) for (const fin of ['echap', 'bouton']) {
    const p = await ctx.newPage();
    await p.goto('http://banc.test/temoin' + (script ? '#script' : ''));
    if (mode === 'clic') await p.click('#ouvre'); else { await p.locator('#ouvre').focus(); await p.keyboard.press('Enter'); }
    await p.waitForTimeout(100);
    const dedans = await actif(p);
    if (fin === 'echap') await p.keyboard.press('Escape');
    else if (mode === 'clic') await p.click('#ferme'); else { await p.locator('#ferme').focus(); await p.keyboard.press('Enter'); }
    await p.waitForTimeout(150);
    r.focus[`${script ? 'script, ' : ''}${mode}, ${fin}`] = { dedans, ferme: await p.evaluate(() => !document.getElementById('d').open), apres: await actif(p) };
    await p.close();
  }
  for (const v of ['temoin', 'regle']) {
    const p = await ctx.newPage();
    await p.goto('http://banc.test/' + v);
    await p.click('#ouvre'); await p.waitForTimeout(100);
    await p.mouse.move(50, 700); await p.mouse.wheel(0, 600); await p.waitForTimeout(600);
    const molette = await p.evaluate(() => scrollY);
    await p.keyboard.press('PageDown'); await p.waitForTimeout(600);
    r.defilement[v] = { molette, clavier: await p.evaluate(() => scrollY) };
    await p.close();
  }
  lignes.push(r); await nav.close();
}
fs.writeFileSync(`brut/${process.argv[2]}.json`, JSON.stringify(lignes, null, 1));
