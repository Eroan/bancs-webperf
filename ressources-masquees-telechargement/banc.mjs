// Banc : le serveur note chaque ressource demandée ; chaque cas est une page chargée dans un contexte neuf, à deux
// largeurs de fenêtre, dans trois moteurs. Une ressource est dite téléchargée quand le serveur en a reçu la requête.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==', 'base64');
const EXTRAITS = readFileSync(new URL('./extraits-console.js', import.meta.url), 'utf8');
const doc = (corps, tete = '') => `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>banc</title>${tete}</head><body>${corps}</body></html>`;
const PAGES = {
  images: doc(`<img src="/r/img-temoin-visible.png" width="10" height="10">
    <img src="/r/img-masquee.png" style="display:none" width="10" height="10">
    <div style="display:none"><img src="/r/img-parent-masque.png" width="10" height="10"></div>
    <div style="display:none"><img loading="lazy" src="/r/img-lazy-parent-masque.png" width="10" height="10"></div>
    <div id="hote" style="display:none"></div>
    <script>const i = document.createElement('img'); document.getElementById('hote').appendChild(i); i.src = '/r/img-inseree-par-script-parent-masque.png';</script>`),
  fonds: doc(`<div style="width:10px;height:10px;background-image:url(/r/fond-temoin-visible.png)"></div>
    <div style="display:none;background-image:url(/r/fond-attribut-style-element-masque.png)">x</div>
    <div class="feuille">x</div><div class="mq">x</div><div class="mq-non">x</div>
    <div style="display:none"><div style="background-image:url(/r/fond-parent-masque.png)">x</div></div>`,
    '<link rel="stylesheet" href="/css/fonds.css">'),
  police: doc(`<p style="font-family:Temoin">texte visible</p><p style="display:none;font-family:Masquee">texte masqué</p>
    <div style="display:none"><p style="font-family:ParentMasque">texte</p></div>`,
    `<style>@font-face{font-family:Temoin;src:url(/r/police-temoin-texte-visible.woff2) format("woff2")}
    @font-face{font-family:Masquee;src:url(/r/police-texte-masque.woff2) format("woff2")}
    @font-face{font-family:ParentMasque;src:url(/r/police-texte-parent-masque.woff2) format("woff2")}
    @font-face{font-family:Inutilisee;src:url(/r/police-declaree-jamais-utilisee.woff2) format("woff2")}</style>`),
  video: doc(`<video preload="metadata" poster="/r/poster-temoin-visible.png" src="/r/video-temoin-visible.mp4" width="50" height="30"></video>
    <video style="display:none" preload="none" poster="/r/poster-masquee-preload-none.png" src="/r/video-masquee-preload-none.mp4"></video>
    <video style="display:none" preload="metadata" poster="/r/poster-masquee-preload-metadata.png" src="/r/video-masquee-preload-metadata.mp4"></video>
    <video style="display:none" preload="auto" poster="/r/poster-masquee-preload-auto.png" src="/r/video-masquee-preload-auto.mp4"></video>
    <video style="display:none" loading="lazy" poster="/r/poster-masquee-loading-lazy.png" src="/r/video-masquee-loading-lazy.mp4"></video>
    <div style="height:6000px"></div>
    <video loading="lazy" poster="/r/poster-hors-ecran-loading-lazy.png" src="/r/video-hors-ecran-loading-lazy.mp4" width="50" height="30"></video>`),
  iframe: doc(`<iframe src="/f/iframe-temoin-visible" width="50" height="30"></iframe>
    <iframe style="display:none" src="/f/iframe-masquee"></iframe>
    <div style="display:none"><iframe src="/f/iframe-parent-masque"></iframe></div>
    <div style="display:none"><iframe loading="lazy" src="/f/iframe-lazy-parent-masque"></iframe></div>`),
  'feuille-media': doc('<p>texte</p>', '<link rel="stylesheet" href="/css/lente.css" media="(min-width: 5000px)">'),
  'recalcul-masque': doc(`<div style="display:none">${'<span>x</span>'.repeat(20000)}</div>`, '<style>.x span{color:red}</style>'),
  'recalcul-visible': doc(`<div>${'<span>x</span>'.repeat(20000)}</div>`, '<style>.x span{color:red}</style>'),
  console: doc(`<nav class="desktop"><ul>${'<li><a href="#">lien</a></li>'.repeat(10)}</ul></nav><nav class="mobile"><ul>${'<li><a href="#">lien</a></li>'.repeat(10)}</ul></nav>
    <img src="/r/console-img-masquee.png" style="display:none" width="10" height="10"><div style="display:none"><img src="/r/console-img-parent-masque.png" width="10" height="10"></div>
    <div style="display:none"><img loading="lazy" src="/r/console-img-lazy-masquee.png" width="10" height="10"></div>
    <div style="display:none"><iframe src="/f/console-iframe-masquee"></iframe></div><div class="elementor-hidden-mobile"><p>bloc</p><p>bloc</p></div><p>visible</p>`,
    '<style>@media (max-width:767px){.desktop,.elementor-hidden-mobile{display:none}}@media (min-width:768px){.mobile{display:none}}</style>'),
};
let journal = [];
const serveur = createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  const sans = { 'Cache-Control': 'no-store' };
  if (u.pathname.startsWith('/p/')) { res.writeHead(200, { ...sans, 'Content-Type': 'text/html; charset=utf-8' }); return res.end(PAGES[u.pathname.slice(3)]); }
  if (u.pathname === '/favicon.ico') { res.writeHead(204); return res.end(); }
  journal.push(u.pathname.replace(/^\/(r|f|css)\//, ''));
  if (u.pathname === '/css/fonds.css') { res.writeHead(200, { ...sans, 'Content-Type': 'text/css' });
    return res.end(`.feuille{display:none;background-image:url(/r/fond-feuille-externe-element-masque.png)}
      @media (min-width:1px){.mq{display:none;background-image:url(/r/fond-media-query-correspondante-element-masque.png)}}
      @media (min-width:5000px){.mq-non{width:10px;height:10px;background-image:url(/r/fond-media-query-non-correspondante-element-visible.png)}}`); }
  if (u.pathname === '/css/lente.css') { return setTimeout(() => { res.writeHead(200, { ...sans, 'Content-Type': 'text/css' }); res.end('p{color:green}'); }, 3000); }
  if (u.pathname.startsWith('/f/')) { res.writeHead(200, { ...sans, 'Content-Type': 'text/html; charset=utf-8' });
    return res.end(`<!doctype html><title>cadre</title><p>cadre</p><script>fetch('/r/${u.pathname.slice(3)}-script-execute.txt')</script>`); }
  const type = u.pathname.endsWith('.png') ? 'image/png' : u.pathname.endsWith('.woff2') ? 'font/woff2' : u.pathname.endsWith('.mp4') ? 'video/mp4' : 'text/plain';
  res.writeHead(200, { ...sans, 'Content-Type': type }); res.end(type === 'image/png' ? PNG : Buffer.alloc(64));
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const O = `http://127.0.0.1:${serveur.address().port}`;
const MOTEURS = { chrome: () => chromium.launch({ channel: 'chrome', headless: true }), firefox: () => firefox.launch({ headless: true }), webkit: () => webkit.launch({ headless: true }) };
const LARGEURS = [375, 1280];
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', versions: {}, mesures: [] };
for (const [moteur, lancer] of Object.entries(MOTEURS)) {
  const navigateur = await lancer();
  resultats.versions[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) for (const largeur of LARGEURS) for (const cas of Object.keys(PAGES)) {
    if (cas.startsWith('recalcul') && (moteur !== 'chrome' || largeur !== 1280)) continue;
    const contexte = await navigateur.newContext({ viewport: { width: largeur, height: 800 } });
    const page = await contexte.newPage();
    const m = { moteur, passage, largeur, cas };
    const messages = []; page.on('console', (x) => messages.push(Promise.all(x.args().map((v) => v.jsonValue().catch(() => x.text()))))); page.on('pageerror', (e) => messages.push(`ERREUR ${e.message}`));
    let cdp = null; const priorites = {};
    if (moteur === 'chrome') { cdp = await contexte.newCDPSession(page); await cdp.send('Network.enable');
      cdp.on('Network.requestWillBeSent', (e) => { priorites[new URL(e.request.url).pathname] = e.request.initialPriority; }); }
    journal = [];
    await page.goto(`${O}/p/${cas}`, { waitUntil: 'load' });
    await page.waitForTimeout(1200);
    m.demandees = [...new Set(journal)].sort();
    if (cas === 'feuille-media') {
      Object.assign(m, await page.evaluate(() => ({ premierRenduMs: Math.round(performance.getEntriesByName('first-contentful-paint')[0]?.startTime ?? -1),
        loadMs: Math.round(performance.getEntriesByType('navigation')[0].loadEventStart), couleur: getComputedStyle(document.querySelector('p')).color })));
      if (cdp) m.prioriteChrome = priorites['/css/lente.css'] ?? null;
    }
    if (cas.startsWith('recalcul')) {
      await navigateur.startTracing(page, { categories: ['devtools.timeline', 'blink'] });
      await page.evaluate(() => { document.body.classList.add('x'); return getComputedStyle(document.body).color + document.body.offsetWidth; });
      await page.waitForTimeout(300);
      const trace = JSON.parse((await navigateur.stopTracing()).toString());
      const evs = (trace.traceEvents || trace).filter((e) => /UpdateLayoutTree|RecalcStyle|Document::updateStyle/i.test(e.name));
      m.elementsRecalcules = evs.reduce((s, e) => s + (e.args?.elementCount ?? e.args?.endData?.elementCount ?? 0), 0);
      m.evenementsDeRecalcul = evs.length;
    }
    if (cas === 'console') { messages.length = 0; await page.addScriptTag({ content: EXTRAITS }); await page.waitForTimeout(200); m.sorties = (await Promise.all(messages)).map((x) => JSON.stringify(x.length === 1 ? x[0] : x).replaceAll(O, '')); }
    resultats.mesures.push(m);
    await contexte.close();
  }
  await navigateur.close();
}
serveur.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; ${JSON.stringify(resultats.versions)}`);
