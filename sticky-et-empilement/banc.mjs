import fs from 'node:fs'; import path from 'node:path';
import { chromium, firefox, webkit } from 'playwright';
const ICI = import.meta.dirname;
// Chaque cas : une page de 4 000 px, un élément .s collant (top: 0) à 200 px du haut, défilement de 600 px ; « colle » = bord haut à 0.
const S = (css, html) => `<!doctype html><meta name="viewport" content="width=device-width"><style>*{box-sizing:border-box}body{margin:0}.haut{height:200px}.s{position:sticky;top:0;height:50px;background:gold}.corps{height:3500px}${css}</style>${html}`;
const SIMPLE = '<div class="p"><div class="haut"></div><div class="s">S</div><div class="corps"></div></div>';
const COLONNES = '<div class="haut"></div><div class="g"><aside class="s">S</aside><div class="corps"></div></div>';
const STICKY = {
  'témoin : parent haut, aucun overflow': S('', SIMPLE),
  'parent en overflow: hidden': S('.p{overflow:hidden}', SIMPLE),
  'parent en overflow-x: hidden seul': S('.p{overflow-x:hidden}', SIMPLE),
  'parent en overflow: auto, sans hauteur limitée': S('.p{overflow:auto}', SIMPLE),
  'parent en overflow: clip': S('.p{overflow:clip}', SIMPLE),
  'parent en overflow-x: clip': S('.p{overflow-x:clip}', SIMPLE),
  'overflow-x: hidden sur body seul': S('body{overflow-x:hidden}', SIMPLE),
  'overflow-x: hidden sur html et body': S('html,body{overflow-x:hidden}', SIMPLE),
  'overflow-x: hidden sur html et body, body en height: 100%': S('html,body{overflow-x:hidden;height:100%}', SIMPLE),
  'parent pas plus haut que lui (enveloppe)': S('', '<div class="haut"></div><div class="e"><div class="s">S</div></div><div class="corps"></div>'),
  'aucun top ni inset': S('.s{top:auto}', SIMPLE),
  'colonne de grille, align-items par défaut, hauteur auto': S('.g{display:grid;grid-template-columns:200px 1fr}.s{height:auto}', COLONNES),
  'colonne de grille, align-self: start': S('.g{display:grid;grid-template-columns:200px 1fr}.s{height:auto;align-self:start}', COLONNES),
  'colonne flex, align-items par défaut, hauteur auto': S('.g{display:flex}.g>div{flex:1}.s{height:auto}', COLONNES),
  'colonne flex, align-self: flex-start': S('.g{display:flex}.g>div{flex:1}.s{height:auto;align-self:flex-start}', COLONNES),
  'parent en transform': S('.p{transform:translateZ(0)}', SIMPLE),
  'parent en contain: paint': S('.p{contain:paint}', SIMPLE),
};
// Empilement : .a contient un enfant en z-index: 9999, .b le recouvre en z-index: 1. « dessus » = l'enfant reçoit le point commun.
const Z = (css, ouvrir = '') => `<!doctype html><style>body{margin:0}.a,.b{width:200px;height:200px}.a{background:#ddd}.e{position:relative;z-index:9999;width:200px;height:200px;background:gold}.b{position:absolute;top:0;left:0;z-index:1;background:tomato}${css}</style><div class="a"><div class="e" id="e">E</div></div><div class="b" id="b">B</div>${ouvrir}`;
const DECL = ['position: relative', 'position: relative; z-index: 0', 'position: sticky', 'position: fixed; top: 0', 'opacity: 0.99', 'transform: translateZ(0)', 'translate: 0 0', 'scale: 1', 'rotate: 0deg', 'filter: brightness(1)', 'backdrop-filter: blur(0px)', 'perspective: 100px', 'clip-path: inset(0)', 'mask-image: linear-gradient(#000, #000)', 'mix-blend-mode: multiply', 'isolation: isolate', 'will-change: transform', 'will-change: opacity', 'will-change: scroll-position', 'contain: layout', 'contain: paint', 'contain: content', 'contain: size', 'container-type: inline-size', 'container-type: size', 'content-visibility: auto', 'view-transition-name: a', 'overflow: hidden', 'display: flow-root', 'z-index: 0'];
const res = { date: new Date().toISOString().slice(0, 10), moteurs: {}, sticky: {}, empilement: {}, divers: {} };
for (const [nom, type, opt] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch(opt); res.moteurs[nom] = nav.version(); const p = await nav.newPage({ viewport: { width: 1000, height: 800 } });
  res.sticky[nom] = {}; res.empilement[nom] = {}; res.divers[nom] = {};
  for (const [k, html] of Object.entries(STICKY)) { await p.setContent(html);
    res.sticky[nom][k] = await p.evaluate(async () => { scrollTo(0, 600); if (!scrollY) document.body.scrollTop = 600; await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); return Math.round(document.querySelector('.s').getBoundingClientRect().top); }); }
  const point = () => p.evaluate(() => document.elementFromPoint(100, 100)?.id || document.elementFromPoint(100, 100)?.className);
  await p.setContent(Z('')); res.empilement[nom]['témoin : aucune déclaration'] = await point();
  for (const d of DECL) { const [prop] = d.split(':'); await p.setContent(Z(`.a{${d}}`)); const ok = await p.evaluate((x) => x.split(';').every((y) => CSS.supports(y.trim())), d); res.empilement[nom][d] = ok ? await point() : 'non pris en charge'; }
  await p.setContent(Z('.a{display:block}').replace('<div class="a">', '<div style="display:flex"><div class="a" style="z-index:0">').replace('</div></div><div class="b"', '</div></div></div><div class="b"')); res.empilement[nom]['z-index: 0 sur un enfant de flex, sans position'] = await point();
  await p.setContent(Z('.a{isolation:isolate} #d{position:fixed;inset:0;margin:0;width:200px;height:200px;border:0;padding:0}').replace('E</div>', 'E<div id="d" popover>P</div></div>')); await p.evaluate(() => document.getElementById('d').showPopover()); res.divers[nom]['popover ouvert dans un parent isolé, sous un voisin en z-index: 1'] = await point();
  await nav.close();
}
fs.writeFileSync(path.join(ICI, 'brut', 'serie.json'), JSON.stringify(res, null, 1)); console.log('brut/serie.json écrit');
