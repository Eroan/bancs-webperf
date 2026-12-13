// Banc : pour chaque moteur et chaque passage, chaque page chargée dans un contexte neuf ; relevés par styles calculés,
// par pixels (capture de la boîte, décodée dans la page) et par le journal du serveur (répertoire où l'icône est demandée).
import { chromium, firefox, webkit } from 'playwright';
import { writeFileSync } from 'node:fs';
import { demarrer, URLS } from './serveur.mjs';

const PASSAGES = +(process.env.PASSAGES || 3);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const SEULS = process.env.MOTEURS ? process.env.MOTEURS.split(',') : null;
const MOTEURS = [
  ['chrome', () => chromium.launch({ channel: 'chrome', headless: true })],
  ['firefox', () => firefox.launch({ headless: true })],
  ['webkit', () => webkit.launch({ headless: true })],
].filter(([m]) => !SEULS || SEULS.includes(m));

const { a, b, journal } = await demarrer();
if (await (await fetch(`${a.origine}/__banc`)).text() !== 'banc-icone-masque') { console.error('BANC ABSENT'); process.exit(1); }
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

// Part de pixels sombres dans la boîte d'un élément : capture PNG de la boîte, décodée par la page elle-même.
async function sombre(page, selecteur) {
  const boite = await page.locator(selecteur).boundingBox();
  const png = (await page.screenshot({ clip: boite })).toString('base64');
  return page.evaluate(async (b64) => {
    const octets = Uint8Array.from(atob(b64), (c) => c.charCodeAt(0));
    const image = await createImageBitmap(new Blob([octets], { type: 'image/png' }));
    const toile = Object.assign(document.createElement('canvas'), { width: image.width, height: image.height });
    const ctx = toile.getContext('2d'); ctx.drawImage(image, 0, 0);
    const d = ctx.getImageData(0, 0, image.width, image.height).data; let n = 0;
    for (let i = 0; i < d.length; i += 4) if ((d[i] + d[i + 1] + d[i + 2]) / 3 < 128) n++;
    return Math.round(1000 * n / (d.length / 4)) / 1000;
  }, png);
}

const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', moteurs: {}, mesures: [] };
for (const [moteur, lancer] of MOTEURS) {
  const navigateur = await lancer();
  resultats.moteurs[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    const ouvrir = async (chemin, options = {}) => {
      const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 }, deviceScaleFactor: 1, ...options });
      const page = await contexte.newPage();
      await page.goto(`${a.origine}${chemin}`, { waitUntil: 'load', timeout: 15000 });
      await pause(500);
      return { contexte, page };
    };
    const noter = (famille, cas, valeur) => resultats.mesures.push({ moteur, passage, famille, cas, valeur });

    { // Taille du pseudo-élément dans un bouton flex, une grille, un bloc
      const { contexte, page } = await ouvrir('/p/flex.html');
      const tailles = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll('[id]')].map((e) => {
        const s = getComputedStyle(e, '::before'); return [e.id, `${parseFloat(s.width).toFixed(1)} × ${parseFloat(s.height).toFixed(1)}`]; })));
      for (const [cas, v] of Object.entries(tailles)) noter('flex', cas, v);
      await contexte.close();
    }
    { // Peinture : part de pixels sombres dans la boîte de 40 px
      journal.length = 0;
      const { contexte, page } = await ouvrir('/p/peinture.html');
      for (const id of await page.evaluate(() => [...document.querySelectorAll('i')].map((e) => e.id))) noter('peinture', id, await sombre(page, `#${id}`));
      for (const j of journal.filter((x) => x.origine === 'B')) noter('cors-requete', j.chemin, `mode ${j.mode}, Origin ${j.origin ? 'présent' : 'absent'}`);
      await contexte.close();
    }
    { // ::marker
      const { contexte, page } = await ouvrir('/p/marker.html');
      for (const id of ['temoin', 'masque', 'vide', 'avant']) noter('marker', id, await sombre(page, `#${id} summary`));
      noter('marker', 'styles-calcules-masque', await page.evaluate(() => { const s = getComputedStyle(document.querySelector('#masque summary'), '::marker');
        return `width ${s.width}, background-color ${s.backgroundColor}, mask-image ${(s.maskImage || s.webkitMaskImage || '').slice(0, 4) || 'vide'}`; }));
      await contexte.close();
    }
    for (const cas of Object.keys(URLS)) { // Résolution de l'URL relative
      journal.length = 0;
      const { contexte, page } = await ouvrir(`/p/url-${cas}.html`);
      const demandes = journal.filter((x) => x.chemin.endsWith(`/i-${cas}.svg`)).map((x) => x.chemin.replace(/[^/]+$/, ''));
      noter('url', cas, demandes.length ? [...new Set(demandes)].join(' + ') : 'aucune requête');
      noter('url-peinture', cas, await sombre(page, '#cible'));
      await contexte.close();
    }
    for (const forcees of ['none', 'active']) { // Couleurs forcées émulées par le pilote
      const { contexte, page } = await ouvrir('/p/couleurs.html', { forcedColors: forcees });
      const r = await page.evaluate(() => ({
        media: matchMedia('(forced-colors: active)').matches,
        prise: { none: CSS.supports('forced-color-adjust', 'none'), ppc: CSS.supports('forced-color-adjust', 'preserve-parent-color') },
        page: getComputedStyle(document.body).backgroundColor, texte: getComputedStyle(document.body).color,
        boutons: Object.fromEntries([...document.querySelectorAll('button')].map((e) => [e.id, { texte: getComputedStyle(e).color, icone: getComputedStyle(e, '::before').backgroundColor }])),
      }));
      noter(`couleurs-${forcees}`, 'media forced-colors: active', String(r.media));
      noter(`couleurs-${forcees}`, 'CSS.supports none / preserve-parent-color', `${r.prise.none} / ${r.prise.ppc}`);
      noter(`couleurs-${forcees}`, 'page (fond / texte)', `${r.page} / ${r.texte}`);
      for (const [id, v] of Object.entries(r.boutons)) noter(`couleurs-${forcees}`, id, `texte du bouton ${v.texte}, fond de l'icône ${v.icone}`);
      await contexte.close();
    }
  }
  await navigateur.close();
  console.log(`${moteur} ${resultats.moteurs[moteur]} : ${resultats.mesures.filter((x) => x.moteur === moteur).length} relevés`);
}
a.serveur.close(); b.serveur.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json (${resultats.mesures.length} relevés)`);
