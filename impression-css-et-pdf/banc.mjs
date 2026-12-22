// Banc fonctionnel : aucune durée mesurée. node banc.mjs brut/<série>.json (pdftotext et pdfinfo requis)
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
import { chromium, firefox, webkit } from 'playwright';
const css = fs.readFileSync(new URL('./pages/impression.css', import.meta.url), 'utf8');
const para = (n, t = 'Texte de remplissage pour faire défiler plusieurs pages imprimées. ') => Array.from({ length: n }, () => `<p>${t.repeat(6)}</p>`).join('');
const lignes = Array.from({ length: 70 }, (_, i) => `<tr><td>LIGNE${i + 1}</td><td>valeur</td></tr>`).join('');
const page = (feuille) => `<!doctype html><html lang="fr"><meta charset="utf-8"><title>Fiche</title><style>
header{position:fixed;top:0;background:#fff} .defilant{max-height:120px;overflow:auto} .apparition{opacity:0} body{background:#111;color:#eee;margin:60px 0 0} .pastille{background:#c00;color:#fff}</style>${feuille ? `<style>${css}</style>` : ''}
<header>ENTETE-FIXE</header><nav>MENU-SITE</nav><main><h1>Fiche</h1><p><a href="https://exemple.com/doc">Documentation</a> <a href="#x">ancre</a></p>
<details><summary>Question</summary><p>REPONSE-REPLIEE</p></details><div class="defilant">${para(8)}<p>FIN-DU-CADRE</p></div><p class="apparition">BLOC-ANIME</p>
<p class="pastille garder-couleurs">PASTILLE</p>${para(26)}<table><thead><tr><th>COLONNE-A</th><th>B</th></tr></thead><tbody>${lignes}</tbody></table><img loading="lazy" src="https://banc.test/loin.svg" alt="" width="200" height="100"></main></html>`;
const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="200" height="100"><text y="50">IMAGE-DIFFEREE</text></svg>';
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'impression-'));
async function moteur([nom, type, options]) {
  const nav = await type.launch({ headless: true, ...options }), r = { moteur: nom, version: nav.version() };
  for (const [cas, feuille] of [['sans_feuille', false], ['avec_feuille', true]]) {
    const c = await nav.newContext(); let images = 0;
    await c.route('**/*', (x) => { if (x.request().url().endsWith('.svg')) { images++; return x.fulfill({ contentType: 'image/svg+xml', body: svg }); } return x.fulfill({ contentType: 'text/html', body: page(feuille) }); });
    const p = await c.newPage(); await p.goto('https://banc.test/'); await p.waitForTimeout(300);
    const avant = images; await p.emulateMedia({ media: 'print' });
    r['styles_' + cas] = await p.evaluate(() => { const s = (q) => getComputedStyle(document.querySelector(q)); return { menu: s('nav').display, entete: s('header').position, cadre: s('.defilant').overflowY, anime: s('.apparition').opacity, url: getComputedStyle(document.querySelector('main a'), '::after').content, reponse: document.querySelector('details p').checkVisibility({ contentVisibilityAuto: true }) }; });
    if (nom === 'Chrome') {
      const f = path.join(tmp, cas + '.pdf'); await p.pdf({ path: f, preferCSSPageSize: true, tagged: true, outline: true });
      const t = execFileSync('pdftotext', ['-layout', f, '-'], { encoding: 'utf8' }), info = execFileSync('pdfinfo', [f], { encoding: 'utf8' }), n = (m) => t.split(m).length - 1;
      r['pdf_' + cas] = { pages: +info.match(/Pages:\s+(\d+)/)[1], format: info.match(/Page size:\s+(.*)/)[1], balise: /Tagged:\s+yes/.test(info), entete_fixe: n('ENTETE-FIXE'), menu: n('MENU-SITE'), adresse_du_lien: n('(https://exemple.com/doc)'), reponse_repliee: n('REPONSE-REPLIEE'), fin_du_cadre: n('FIN-DU-CADRE'), bloc_anime: n('BLOC-ANIME'), entete_de_tableau: n('COLONNE-A'), derniere_ligne: n('LIGNE70'), numero_de_page: /\b1\s*\/\s*\d+/.test(t), image_differee_demandee_avant_impression: avant, image_differee_dans_le_pdf: n('IMAGE-DIFFEREE') };
    }
    await c.close();
  }
  await nav.close(); return r;
}
const M = await Promise.all([['Chrome', chromium, { channel: 'chrome' }], ['Firefox', firefox, {}], ['WebKit', webkit, {}]].map(moteur));
fs.rmSync(tmp, { recursive: true }); fs.mkdirSync('brut', { recursive: true }); fs.writeFileSync(process.argv[2], JSON.stringify({ date: new Date().toISOString().slice(0, 10), moteurs: M }, null, 1));
