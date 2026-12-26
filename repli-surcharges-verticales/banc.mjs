// Banc : surcharges verticales d'un repli calibré, reprises du bureau ou tirées de la police. Écrit brut/releves.json.
import http from 'node:http';
import fs from 'node:fs';
import { chromium } from 'playwright';

const FICHIERS = {
  '/poppins.woff2': 'node_modules/@fontsource/poppins/files/poppins-latin-400-normal.woff2',
  '/roboto.woff2': 'node_modules/@fontsource-variable/roboto/files/roboto-latin-wght-normal.woff2',
};
const r2 = (x) => Math.round(x * 100) / 100;
const POLICE = { as: 105, de: 35, lg: 10 };   // contrôlé plus bas contre le fichier servi
const b = { sa: 113, as: 96, de: 34.2, lg: 8.85 }, a = { sa: 112.54, as: 97.24, de: 35.78, lg: 8.89 }, k = b.sa / a.sa;
const tiree = (sa) => ({ sa, as: r2(POLICE.as * 100 / sa), de: r2(POLICE.de * 100 / sa), lg: r2(POLICE.lg * 100 / sa) });
const ARIAL = "local('Arial')", ROBOTO = 'url(/roboto.woff2)';
const JEUX = {
  'bureau, size-adjust seul': { src: ARIAL, sa: b.sa },
  'bureau, fiche': { src: ARIAL, ...b },
  'bureau, tirées de la police': { src: ARIAL, ...tiree(b.sa) },
  'android, size-adjust seul': { src: ROBOTO, sa: a.sa },
  'android, fiche': { src: ROBOTO, ...a },
  'android, reprises du bureau': { src: ROBOTO, sa: a.sa, as: r2(b.as * k), de: r2(b.de * k), lg: r2(b.lg * k) },
  'android, tirées de la police': { src: ROBOTO, ...tiree(a.sa) },
};
const css = (nom, j) => `@font-face{font-family:'${nom}';src:${j.src};size-adjust:${j.sa}%` +
  (j.as === undefined ? '' : `;ascent-override:${j.as}%;descent-override:${j.de}%;line-gap-override:${j.lg}%`) + '}';

const P = [
  "Un bon repli ne se remarque pas. Il occupe le même espace que la vraie police et, quand la fonte finale arrive, rien ne bouge : pas de saut, pas de recalcul, juste la lecture qui continue.",
  "La mise en page d'un article tient à peu de chose. Quelques pixels de trop par ligne, répétés sur un paragraphe entier, suffisent à pousser un bouton hors de l'écran au moment où le doigt se pose.",
  "Les équipes qui publient chaque semaine le savent : la vitesse perçue compte autant que la vitesse mesurée. Un texte stable inspire confiance, un texte qui glisse donne envie de partir.",
  "Avant de livrer, on vérifie donc les titres, les listes, les menus et les boutons, puis on recommence sur un téléphone, avec une connexion lente et un cache vide.",
];
// Le script force la face Roboto par url() : Chrome ne la demande pas tant que Poppins est en attente (il rendait Times).
const page = (jeu, lh, delai) => `<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>banc</title><style>
${css('Repli', JEUX[jeu])}
@font-face{font-family:'Poppins-banc';src:url(/poppins.woff2?d=${delai}&n=${Math.random()});font-display:swap}
*{box-sizing:border-box}body{margin:0;padding:16px;font:400 16px 'Poppins-banc','Repli';line-height:${lh};max-width:760px}
h1{font-size:32px;font-weight:400;margin:0 0 16px}h2{font-size:24px;font-weight:400;margin:24px 0 12px}p,ul{margin:0 0 16px}nav a{display:inline-block;margin-right:16px;font-size:14px}
button{font:inherit;padding:12px 20px;border:0}</style>
<nav><a>Accueil</a><a>Services</a><a>Blog</a></nav><h1>Stabiliser la page pendant le chargement</h1><p>${P[0]}</p><button>Demander un audit</button>
<h2>Ce qui bouge vraiment</h2><p>${P[1]}</p><ul><li>Les titres sur deux lignes</li><li>Les listes à puces</li><li>Les boutons du menu</li></ul>
<h2>Ce que voit le lecteur</h2><p>${P[2]}</p><p>${P[3]}</p><h2>Pour finir</h2><p>${P[0]}</p><p>${P[1]}</p><script>document.fonts.load("400 16px 'Repli'")</script></html>`;

const srv = http.createServer((q, s) => {
  const u = new URL(q.url, 'http://x');
  if (FICHIERS[u.pathname]) setTimeout(() => { s.writeHead(200, { 'content-type': 'font/woff2', 'cache-control': 'no-store' }); s.end(fs.readFileSync(FICHIERS[u.pathname])); }, +(u.searchParams.get('d') || 0));
  else { s.writeHead(200, { 'content-type': 'text/html' }); s.end(u.pathname === '/page' ? page(u.searchParams.get('jeu'), u.searchParams.get('lh'), 1500) : '<!doctype html><meta charset=utf-8><body style="margin:0">'); }
}).listen(0);
const base = `http://localhost:${srv.address().port}`;
const nav = await chromium.launch({ channel: 'chrome' });
const out = { date: new Date().toLocaleDateString('sv'), chrome: nav.version(), police: POLICE, jeux: JEUX, lignes: {}, pages: [] };

// 1. Hauteur de ligne à 1 000 px de corps, line-height normal, et métriques du fichier servi.
{
  const pg = await (await nav.newContext()).newPage(); await pg.goto(base + '/');
  const noms = Object.keys(JEUX);
  const r = await pg.evaluate(async ({ feuille, noms }) => {
    const st = document.createElement('style'); st.textContent = feuille; document.head.append(st);
    const h = {};
    for (const f of ['Poppins-banc', ...noms]) {
      const c = await document.fonts.load(`400 16px '${f}'`); if (!c.length || c[0].status !== 'loaded') throw new Error('face non chargée : ' + f);
      const d = document.createElement('div'); d.style.cssText = `position:absolute;white-space:nowrap;font:400 1000px '${f}';line-height:normal`;
      d.innerHTML = 'Hgx' + '<br>Hgx'.repeat(9); document.body.append(d); h[f] = d.getBoundingClientRect().height / 10; d.remove();
    }
    const ctx = document.createElement('canvas').getContext('2d'); ctx.font = "1000px 'Poppins-banc'"; const m = ctx.measureText('Hg');
    return { h, as: m.fontBoundingBoxAscent / 10, de: m.fontBoundingBoxDescent / 10 };
  }, { noms, feuille: "@font-face{font-family:'Poppins-banc';src:url(/poppins.woff2)}" + noms.map((n) => css(n, JEUX[n])).join('') });
  const lg = r.h['Poppins-banc'] / 10 - r.as - r.de;
  if ([r.as - POLICE.as, r.de - POLICE.de, lg - POLICE.lg].some((e) => Math.abs(e) > 0.1)) throw new Error('métriques du fichier différentes : ' + JSON.stringify([r.as, r.de, lg]));
  out.lignes = r.h;
}

// 2. Passage réel du repli à Poppins.
for (const lh of ['normal', '1.5']) for (const jeu of Object.keys(JEUX)) {
  const mob = jeu.startsWith('android');
  for (const largeur of mob ? [344, 360, 375, 384, 393, 400, 412, 430] : [768, 1024, 1280, 1440]) for (let passage = 1; passage <= 2; passage++) {
    const ctx = await nav.newContext(mob ? { viewport: { width: largeur, height: 915 }, deviceScaleFactor: 2.625, isMobile: true } : { viewport: { width: largeur, height: 900 } });
    const pg = await ctx.newPage();
    await pg.addInitScript(() => { window.ls = []; new PerformanceObserver((l) => l.getEntries().forEach((e) => ls.push({ t: e.startTime, v: e.value }))).observe({ type: 'layout-shift', buffered: true }); });
    await pg.goto(`${base}/page?lh=${lh}&jeu=${encodeURIComponent(jeu)}`, { waitUntil: 'domcontentloaded' });
    await pg.waitForTimeout(900);
    const releve = () => pg.evaluate(() => {
      const els = [...document.querySelectorAll('nav,h1,h2,p,li,button')];
      // Lignes comptées sur les seuls nœuds texte : la boîte d'un lien du menu n'a pas le même haut que son texte.
      const lignes = (e) => { const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), hauts = new Set(); while (w.nextNode()) { const g = document.createRange(); g.selectNodeContents(w.currentNode); for (const c of g.getClientRects()) hauts.add(Math.round(c.top)); } return hauts.size; };
      return { poppins: [...document.fonts].find((f) => f.family.includes('Poppins')).status, repli: [...document.fonts].find((f) => f.family.includes('Repli')).status, t: performance.now(),
        page: document.body.getBoundingClientRect().height, els: els.map((e) => { const r = e.getBoundingClientRect(); return { top: r.top, h: r.height, n: lignes(e) }; }) };
    });
    // Police réellement rendue avant l'arrivée de Poppins (le statut FontFace d'une face local() reste « unloaded » dans Chrome).
    const cdp = await ctx.newCDPSession(pg); await cdp.send('DOM.enable'); await cdp.send('CSS.enable');
    const { root } = await cdp.send('DOM.getDocument'); const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector: 'p' });
    const rendue = async () => (await cdp.send('CSS.getPlatformFontsForNode', { nodeId })).fonts.map((f) => f.familyName + (f.isCustomFont ? ' (web)' : ' (système)')).join('+');
    const fAv = await rendue();
    const av = await releve(); await pg.waitForTimeout(1500); const ap = await releve(); const fAp = await rendue();
    if (av.poppins !== 'loading' || !fAv.startsWith(mob ? 'Roboto' : 'Arial') || ap.poppins !== 'loaded' || !fAp.startsWith('Poppins')) throw new Error('états inattendus ' + JSON.stringify([jeu, av.poppins, av.repli, fAv, ap.poppins, fAp]));
    const cls = await pg.evaluate((t) => ls.filter((e) => e.t > t).reduce((s, e) => s + e.v, 0), av.t);
    out.pages.push({ lh, jeu, largeur, passage, cls: Math.round(cls * 1e4) / 1e4, ecartPage: r2(ap.page - av.page), blocs: av.els.length,
      deplMax: r2(Math.max(...av.els.map((e, i) => Math.abs(ap.els[i].top - e.top)))), cesures: av.els.filter((e, i) => ap.els[i].n !== e.n).length });
    await ctx.close();
  }
}
await nav.close(); srv.close();
fs.writeFileSync('brut/releves.json', JSON.stringify(out, null, 1));
console.log('Chrome', out.chrome, out.pages.length, 'relevés');
