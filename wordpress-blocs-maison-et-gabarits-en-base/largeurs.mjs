// Géométrie des titres et du bouton d'une page enregistrée, à deux largeurs (feuilles externes lues sur le banc encore en marche)
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
const nav = await chromium.launch({ channel: 'chrome' }); const s = [];
for (const f of process.argv.slice(2)) for (const w of [1280, 900, 375]) {
  const p = await nav.newPage({ viewport: { width: w, height: 900 } }); await p.setContent(readFileSync(f, 'utf8'), { waitUntil: 'load' });
  s.push(`${w} px [` + await p.evaluate(() => [...document.querySelectorAll('h3, a')].filter(e => /GRILLE|BOUTON/.test(e.textContent)).map(e => { const b = e.getBoundingClientRect(), c = getComputedStyle(e); return `${e.textContent.trim()} x ${Math.round(b.x)} y ${Math.round(b.y)} l ${Math.round(b.width)} taille ${c.fontSize}`; }).join(', ')) + ']'); await p.close();
}
console.log(s.join(' ; ')); await nav.close();
