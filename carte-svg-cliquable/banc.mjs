import { chromium, firefox, webkit } from 'playwright';
import fs from 'node:fs';
const carte = fs.readFileSync('carte.html', 'utf8'), css = fs.readFileSync('carte.css', 'utf8');
const svgSeul = carte.replace(/<ul>[\s\S]*<\/ul>/, '');
const chemins = [...carte.matchAll(/<path d="([^"]+)"/g)].map((x) => x[1]);
const img = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 200">${chemins.map((d) => `<a href="/x"><path d="${d}"/></a>`).join('')}</svg>`);
const F = {
  liens: svgSeul, 'liens et liste': carte,
  'role-img': svgSeul.replace('<svg ', '<svg role="img" aria-label="Carte" '),
  onclick: `<svg viewBox="0 0 300 200">${chemins.map((d) => `<path d="${d}" onclick="location='/x'"><title>Région</title></path>`).join('')}</svg>`,
  image: `<img alt="Carte" width="600" src="${img}">`,
  'image-map': `<img alt="Carte" width="600" height="400" usemap="#m" src="${img}"><map name="m"><area href="/nord" alt="Nord" coords="20,20,280,180" shape="rect"><area href="/est" alt="Est" coords="300,20,580,180" shape="rect"><area href="/sud" alt="Sud" coords="20,200,580,380" shape="rect"><area href="/ile" alt="Île" coords="560,370,588,390" shape="rect"></map>`,
};
const R = {};
for (const m of [chromium, firefox, webkit]) {
  const b = await m.launch((m === firefox && process.env.BANC_FIREFOX ? { executablePath: process.env.BANC_FIREFOX } : {})), o = R[m.name()] = { version: b.version() }, p = await b.newPage({ viewport: { width: 640, height: 700 } });
  for (const [n, h] of Object.entries(F)) {
    await p.setContent(`<!doctype html><html lang="fr"><title>Carte</title><style>${css}</style><main><h1>Agences</h1>${h}<button>Fin</button></main></html>`);
    const arbre = await p.locator('main').ariaSnapshot(), liens = [...arbre.matchAll(/link "([^"]+)"/g)].map((x) => x[1]);
    const tab = []; let contour = null;
    for (let i = 0; i < 12; i++) {
      await p.keyboard.press(m === webkit ? 'Alt+Tab' : 'Tab');
      const e = await p.evaluate(() => { const a = document.activeElement, t = a.querySelector?.('path'); return [a.tagName.toLowerCase(), a.getAttribute('aria-label') || a.getAttribute('alt') || a.textContent.trim().slice(0, 12), t ? getComputedStyle(t).strokeWidth : null]; });
      if (e[0] === 'button' || e[0] === 'body') break; tab.push(e[1]); contour ??= e[2];
    }
    await p.addScriptTag({ path: 'node_modules/axe-core/axe.min.js' });
    const axe = await p.evaluate(async () => (await axe.run({ runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'], rules: { 'target-size': { enabled: true } } })).violations.map((v) => `${v.id} (${v.nodes.length})`));
    const clic = n.startsWith('image-map') ? await p.evaluate(() => { const i = document.querySelector('img'); i.style.width = '300px'; i.style.height = '200px'; const r = i.getBoundingClientRect(); return document.elementFromPoint(r.left + 215, r.top + 50)?.alt; }) : undefined;
    let navigateur;
    if (m === chromium) { const cdp = await p.context().newCDPSession(p); const { nodes } = await cdp.send('Accessibility.getFullAXTree'); navigateur = nodes.filter((x) => !x.ignored && x.role?.value === 'link').map((x) => x.name.value); }
    let etroit;
    if (n.startsWith('liens')) { await p.setViewportSize({ width: 320, height: 700 }); etroit = await p.evaluate(async () => (await axe.run({ runOnly: ['wcag22aa'], rules: { 'target-size': { enabled: true } } })).violations.map((v) => `${v.id} : ${v.nodes.map((x) => x.target).join(' ')}`)); await p.setViewportSize({ width: 640, height: 700 }); }
    o[n] = { liens, tab, axe, contour, clic, navigateur, etroit };
  }
  await b.close();
}
fs.writeFileSync('brut/serie.json', JSON.stringify(R, null, 1));
