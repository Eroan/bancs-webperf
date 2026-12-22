// Banc fonctionnel : aucune durée mesurée. node banc.mjs brut/<série>.json
import fs from 'node:fs'; import { createRequire } from 'node:module'; import { chromium, firefox, webkit } from 'playwright';
const lire = (n) => fs.readFileSync(new URL(`./pages/${n}`, import.meta.url), 'utf8');
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
// Remise à zéro courante (celle de Tailwind en résumé), qui efface puces, marges et tailles.
const reset = '*{box-sizing:border-box;margin:0;padding:0;border:0 solid}ol,ul{list-style:none}h1,h2,h3,h4{font-size:inherit;font-weight:inherit}img{display:block}';
const page = (f) => `<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>x</title><style>${reset}body{padding:16px;font:16px/1.5 Arial}</style>${f ? `<style>${lire('contenu.css')}</style>` : ''}<style>.composant{padding:7px}.pied{margin-top:33px}</style><main><h1>Article</h1>${lire('contenu-temoin.html')}</main>${f ? `<script>${lire('defilants.js')}</script>` : ''}</html>`;
async function moteur([nom, type, options]) {
  const nav = await type.launch({ headless: true, ...options }), r = { moteur: nom, version: nav.version() };
  for (const [cas, f] of [['sans_feuille', 0], ['avec_feuille', 1]]) {
    const c = await nav.newContext({ viewport: { width: 320, height: 700 } }); await c.route('**/*', (x) => x.fulfill({ contentType: 'text/html', body: page(f) })); const p = await c.newPage(); await p.goto('https://banc.test/');
    r[cas] = await p.evaluate(() => {
      const q = (s) => document.querySelector(s), s = (x) => getComputedStyle(q(x)), n = (v) => Math.round(parseFloat(v) * 10) / 10, C = '.contenu';
      return { drapeau_s: CSS.supports('selector([type="a" s])'), page_deborde: document.documentElement.scrollWidth > innerWidth, puce: s(C + ' > ul').listStyleType, numero: s(C + ' > ol[start]').listStyleType, lettres: s(C + ' > ol[type=a]').listStyleType, romains: s(C + ' > ol[type=I]').listStyleType, titre_taille: n(s(C + ' > h2').fontSize), premier_titre_marge_haute: n(s(C + ' > h2').marginTop),
        titre_marges: [n(s(C + ' > h3').marginTop), n(s(C + ' > h3').marginBottom)], titre_apres_titre: n(s(C + ' > h2 + h3').marginTop), tableau_defile: q(C + ' table').parentElement.scrollWidth > q(C + ' table').parentElement.clientWidth && s(C + ' table').display === 'table', code_defile: q(C + ' pre').scrollWidth > q(C + ' pre').clientWidth,
        image: [Math.round(q('img').getBoundingClientRect().width), Math.round(q('img').getBoundingClientRect().height)], composant_puce: s('.composant').listStyleType, composant_padding: n(s('.composant').paddingLeft), composant_titre_marge: n(s('.composant-titre').marginTop), classe_seule_l_emporte: n(s('.pied').marginTop), fin: n(s('.pied').marginBottom) };
    });
    if (f) { r.arbre_tableau = (await p.locator('.contenu > .defilant').ariaSnapshot()).split('\n').slice(0, 2).map((x) => x.trim()); r.arbre_liste = (await p.locator('.contenu > ul').ariaSnapshot()).split('\n')[0].trim(); await p.addScriptTag({ content: axe }); r.axe = await p.evaluate(async () => (await axe.run('main')).violations.map((v) => v.id)); }
    await c.close();
  }
  await nav.close(); return r;
}
const M = await Promise.all([['Chrome', chromium, { channel: 'chrome' }], ['Firefox', firefox, {}], ['WebKit', webkit, {}]].map(moteur));
fs.mkdirSync('brut', { recursive: true }); fs.writeFileSync(process.argv[2], JSON.stringify({ date: new Date().toISOString().slice(0, 10), moteurs: M }, null, 1));
