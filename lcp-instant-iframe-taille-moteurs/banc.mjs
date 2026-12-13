// Banc : pour chaque moteur, chaque passage et chaque cas, un contexte neuf, la page chargée, les entrées LCP relevées.
import { chromium, firefox, webkit } from 'playwright';
import { writeFileSync } from 'node:fs';
import { demarrer, CAS } from './serveur.mjs';

const PASSAGES = +(process.env.PASSAGES || 10);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const SEULS = process.env.MOTEURS ? process.env.MOTEURS.split(',') : null;
const MOTEURS = [
  ['chrome', () => chromium.launch({ channel: 'chrome', headless: true, args: ['--site-per-process'] })],
  ['firefox', () => firefox.launch({ headless: true })],
  ['webkit', () => webkit.launch({ headless: true })],
].filter(([m]) => !SEULS || SEULS.includes(m));

const { a, b, poids } = await demarrer();
for (const o of [a.origine, b.origine]) {
  if (await (await fetch(`${o}/__banc`)).text() !== 'banc-lcp-instant-iframe-taille') { console.error(`BANC ABSENT ${o}`); process.exit(1); }
}
console.log(`témoins : marqueur relu sur ${a.origine} et ${b.origine} ; image unie ${poids.uni} o, bruit 400x300 ${poids.bruit} o, vecteur ${poids.vecteur} o`);

const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const relever = () => ({
  lcp: window.__lcp, paint: window.__paint, erreurs: window.__erreurs, wv: window.__wv || null,
  iw: innerWidth, ih: innerHeight, cw: document.documentElement.clientWidth, dpr: devicePixelRatio,
  boites: [...document.querySelectorAll('#grand, #image')].map((e) => { const r = e.getBoundingClientRect(); return { id: e.id, haut: r.top, bas: r.bottom, largeur: r.width }; }),
  images: [...document.images].map((i) => ({ id: i.id, nw: i.naturalWidth, nh: i.naturalHeight })),
});

const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', webVitals: '6.2.3', poids, moteurs: {}, mesures: [] };
for (const [moteur, lancer] of MOTEURS) {
  const navigateur = await lancer();
  resultats.moteurs[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    for (const cas of CAS) {
      const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 }, deviceScaleFactor: 1 });
      const page = await contexte.newPage();
      const erreursPage = [];
      page.on('pageerror', (e) => erreursPage.push(String(e)));
      const mesure = { moteur, passage, cas, erreursPage };
      try {
        await page.goto(`${a.origine}/p/${cas}.html`, { waitUntil: 'load', timeout: 15000 });
        await pause(700);
        Object.assign(mesure, await page.evaluate(relever));
        if (cas.startsWith('iframe-') && cas !== 'iframe-temoin') {
          const cadre = page.frames().find((f) => /\/p\/cadre(-retard)?\.html$/.test(f.url()));
          mesure.cadre = cadre ? { url: cadre.url(), ...(await cadre.evaluate(relever)) } : null;
        }
      } catch (e) { mesure.echec = String(e); }
      resultats.mesures.push(mesure);
      await contexte.close();
    }
  }
  await navigateur.close();
  const dernier = (c) => { const m = resultats.mesures.filter((x) => x.moteur === moteur && x.cas === c).at(-1); const e = m && m.lcp && m.lcp.at(-1); return e ? `${e.el} ${e.size}` : 'aucune entrée'; };
  console.log(`${moteur} ${resultats.moteurs[moteur]} : ${resultats.mesures.filter((x) => x.moteur === moteur).length} chargements ; iframe-temoin → ${dernier('iframe-temoin')} ; presque-plein → ${dernier('presque-plein')}`);
}
a.serveur.close(); b.serveur.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json (${resultats.mesures.length} chargements)`);
