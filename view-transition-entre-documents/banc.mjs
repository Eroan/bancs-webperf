// Banc : la page de départ porte un lien cliqué par le pilote ; la page d'arrivée note, dans un script en tête, si
// pagereveal a eu lieu, s'il porte un viewTransition, et comment se terminent ses promesses ready et finished.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const REGLE = '<style>@view-transition { navigation: auto; } h1 { view-transition-name: titre; }</style>';
const SONDE = `<script>window.__vt = { pagereveal: false };
  addEventListener('pagereveal', (e) => { window.__vt.pagereveal = true; window.__vt.viewTransition = !!e.viewTransition;
    if (e.viewTransition) { e.viewTransition.ready.then(() => { window.__vt.ready = 'tenue'; }, (x) => { window.__vt.ready = 'rejetée : ' + x.name; });
      e.viewTransition.finished.then(() => { window.__vt.finished = 'tenue'; }, (x) => { window.__vt.finished = 'rejetée : ' + x.name; }); } });</script>`;
const page = (tete, corps) => `<!doctype html><html><head><meta charset="utf-8"><title>banc</title>${tete}${SONDE}</head><body>${corps}</body></html>`;
// cas : [la page de départ est inscrite, la page d'arrivée est inscrite, corps de la page d'arrivée, arrivée sur une autre origine]
const CAS = {
  'deux pages inscrites, un nom partagé (témoin)': [true, true, '<h1>Arrivée</h1>', false],
  'départ non inscrit, arrivée inscrite': [false, true, '<h1>Arrivée</h1>', false],
  'départ inscrit, arrivée non inscrite': [true, false, '<h1>Arrivée</h1>', false],
  'aucune page inscrite': [false, false, '<h1>Arrivée</h1>', false],
  'deux pages inscrites, nom dupliqué sur la page d\'arrivée': [true, true, '<h1>Arrivée</h1><h1>Second titre du même nom</h1>', false],
  'deux pages inscrites, arrivée sur une autre origine': [true, true, '<h1>Arrivée</h1>', true],
};
const servir = (req, res) => {
  const u = new URL(req.url, 'http://x'); const c = CAS[u.searchParams.get('cas')];
  if (!c) { res.writeHead(204); return res.end(); }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
  if (u.pathname === '/depart') return res.end(page(c[0] ? REGLE : '', `<h1>Départ</h1><a id="lien" href="${c[3] ? B : ''}/arrivee?cas=${encodeURIComponent(u.searchParams.get('cas'))}">suite</a>`));
  res.end(page(c[1] ? REGLE : '', c[2]));
};
const sA = createServer(servir), sB = createServer(servir);
await new Promise((ok) => sA.listen(0, '127.0.0.1', ok)); await new Promise((ok) => sB.listen(0, '127.0.0.1', ok));
const A = `http://127.0.0.1:${sA.address().port}`, B = `http://127.0.0.1:${sB.address().port}`;
const MOTEURS = { chrome: () => chromium.launch({ channel: 'chrome', headless: true }), firefox: () => firefox.launch({ headless: true }), webkit: () => webkit.launch({ headless: true }) };
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', versions: {}, mesures: [] };
for (const [moteur, lancer] of Object.entries(MOTEURS)) {
  const navigateur = await lancer();
  resultats.versions[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) for (const cas of Object.keys(CAS)) {
    const contexte = await navigateur.newContext();
    const p = await contexte.newPage();
    await p.goto(`${A}/depart?cas=${encodeURIComponent(cas)}`, { waitUntil: 'load' });
    const regle = await p.evaluate(() => ({ atRule: CSS.supports('view-transition-name', 'titre'), pagereveal: 'onpagereveal' in window }));
    await p.waitForTimeout(300);
    await Promise.all([p.waitForURL('**/arrivee**'), p.click('#lien')]);
    await p.waitForLoadState('load'); await p.waitForTimeout(1500);
    const r = await p.evaluate(() => window.__vt);
    resultats.mesures.push({ moteur, passage, cas, nomPrisEnCharge: regle.atRule, evenementExpose: regle.pagereveal, ...r });
    await contexte.close();
  }
  await navigateur.close();
}
sA.close(); sB.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; ${JSON.stringify(resultats.versions)}`);
