import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
import { chromium, firefox, webkit } from 'playwright';
const ICI = import.meta.dirname;
const LIGNES = 5000; const PASSES = 7; const RECALCULS = 20; // 5 000 lignes de 4 éléments = 20 000 éléments
const corps = '<div class="l"><span class="a">x</span><b class="b">y</b><i>z</i></div>'.repeat(LIGNES);
const base = '.l{display:block}.a{color:#111}.b{color:#222}.t .a{color:#333}';
const lourd = Array.from({ length: 200 }, (_, i) => `.l:nth-child(${i + 2}n) ~ .l *{--t${i}:1}`).join('');
const VARIANTES = {
  'aucune règle sur *': '',
  '* : margin et padding à 0': '*{margin:0;padding:0}',
  '*, *::before, *::after : box-sizing': '*,*::before,*::after{box-sizing:border-box}',
  'les deux': '*,*::before,*::after{box-sizing:border-box}*{margin:0;padding:0}',
  'témoin positif : 200 règles à combinateur ~ et sujet *': lourd,
};
const mediane = (a) => { const t = [...a].sort((x, y) => x - y); return t[t.length >> 1]; };
const repos = () => { try { return execFileSync('bash', [path.join(ICI, 'attendre-repos.sh')], { encoding: 'utf8' }).trim(); } catch (e) { return 'machine non au repos : ' + String(e.stdout ?? '').trim(); } };
const res = { date: new Date().toISOString().slice(0, 10), parametres: { elements: LIGNES * 4, passes: PASSES, recalculs: RECALCULS }, repos: {}, moteurs: {}, medianes: {} };
for (const [nom, type, opt] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  res.repos[nom] = repos();
  const nav = await type.launch(opt); res.moteurs[nom] = nav.version(); const m = (res.medianes[nom] = {});
  for (let passe = 0; passe < PASSES; passe++) for (const [k, css] of Object.entries(VARIANTES)) {
    if (k.startsWith('témoin') && passe > 2) continue;
    const p = await nav.newPage(); await p.setContent(`<!doctype html><style>${base}${css}</style><body>${corps}</body>`);
    const t = await p.evaluate((n) => { const o = []; const b = document.body; for (let i = 0; i < n; i++) {
      b.remove(); document.documentElement.offsetHeight; document.documentElement.append(b); // body réinséré : styles de tous les éléments calculés depuis zéro
      const t0 = performance.now(); document.body.offsetHeight; getComputedStyle(document.body.lastElementChild.lastElementChild).color; o.push(performance.now() - t0); } return o.slice(2); }, k.startsWith('témoin') ? 5 : RECALCULS);
    (m[k] ??= []).push(+mediane(t).toFixed(2)); await p.close();
  }
  await nav.close();
}
fs.writeFileSync(path.join(ICI, 'brut', 'serie.json'), JSON.stringify(res, null, 1)); console.log('brut/serie.json écrit');
