// Banc fonctionnel : aucune durée mesurée. Usage : node banc.mjs <série>
import fs from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';
const f = (nom, src, pct, w = '') => `@font-face{font-family:"${nom}";src:${src};size-adjust:${pct}%;${w && `font-weight:${w};`}}`;
const T = 'local("Times New Roman"),local("TimesNewRomanPSMT")', A = 'local("Arial"),local("ArialMT")', B = 'local("Arial Bold"),local("Arial-BoldMT")', X = 'local("PoliceAbsente")';
const CAS = {
  android: [f('r', T, 110) + f('r', X, 120)], aucune: [f('r', X, 110) + f('r', 'local("PoliceAbsente2")', 120)],
  double: [f('r', T, 110) + f('r', A, 120)], inverse: [f('r', A, 120) + f('r', T, 110)], simple: [f('r', A, 120)],
  gras: [f('r', A, 120, '400') + f('r', B, 120, '700'), 700], graisse600: [f('r', A, 120, '400') + f('r', B, 120, '700'), 600], graisse500: [f('r', A, 120, '400') + f('r', B, 120, '700'), 500],
};
const REF = { times: ['Times New Roman', 400], arial: ['Arial', 400], arialgras: ['Arial', 700], courier: ['Courier New', 400] };
const txt = 'Portez ce vieux whisky au juge blond qui fume, été 2027.';
const sortie = [];
for (const [moteur, type, options] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch({ headless: true, ...options });
  const p = await nav.newPage();
  const mesure = async (css, famille, graisse) => {
    await p.setContent(`<!doctype html><meta charset="utf-8"><style>${css}span{font:${graisse} 40px ${famille};white-space:nowrap}</style><span>${txt}</span>`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    return p.evaluate(() => document.querySelector('span').getBoundingClientRect().width);
  };
  const r = { moteur, version: nav.version(), ref: {}, cas: {} };
  for (const [k, [fam, w]] of Object.entries(REF)) r.ref[k] = await mesure('', `"${fam}"`, w);
  for (const [k, [css, w = 400]] of Object.entries(CAS)) r.cas[k] = await mesure(css, 'r,"Courier New"', w);
  sortie.push(r); await nav.close();
}
fs.writeFileSync(`brut/${process.argv[2]}.json`, JSON.stringify(sortie, null, 1));
