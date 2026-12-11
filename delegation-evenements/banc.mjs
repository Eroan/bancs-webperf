// Banc : pour chaque moteur, chaque passage et chaque cas, entrée réelle du pilote et journal des écouteurs.
import { chromium, firefox, webkit } from 'playwright';
import { writeFileSync } from 'node:fs';
import { demarrer } from './serveur.mjs';

const PASSAGES = +(process.env.PASSAGES || 10);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const MOTEURS = [
  ['chrome', () => chromium.launch({ channel: 'chrome' })],
  ['firefox', () => firefox.launch()],
  ['webkit', () => webkit.launch()],
];
const CAS = ['ordre-phases', 'ordre-inscription', 'stop-html', 'stop-immediat', 'stop-simple-meme-noeud',
  'ajout-pendant-envoi', 'annule-par-ancetre', 'temoin-navigation', 'clic-milieu', 'clic-ctrl-meta', 'clic-maj',
  'entree-lien', 'espace-lien', 'bouton-desactive', 'span-bouton-desactive', 'focus-ne-remonte-pas', 'erreur-image',
  'shadow-ouvert', 'shadow-ferme', 'lien-svg', 'lien-ajoute'];

const { serveur, port } = await demarrer();
const base = `http://127.0.0.1:${port}`;
if (await (await fetch(`${base}/__banc`)).text() !== 'banc-delegation-evenements') { console.error('BANC ABSENT'); process.exit(1); }

const pause = (ms) => new Promise((r) => setTimeout(r, ms));
// Clic souris réel au point (dx, dy) de la boîte de l'élément (centre par défaut) ; témoin : élément sous le point
async function clic(page, sel, options = {}, decalage = null) {
  const b = await page.locator(sel).first().boundingBox();
  const x = b.x + (decalage ? decalage[0] : b.width / 2), y = b.y + (decalage ? decalage[1] : b.height / 2);
  const sousLePoint = await page.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return e ? (e.id || e.nodeName.toLowerCase()) : null; }, [x, y]);
  await page.mouse.click(x, y, options);
  return sousLePoint;
}
async function avecTouche(page, touche, fn) { await page.keyboard.down(touche); try { return await fn(); } finally { await page.keyboard.up(touche); } }

const ENTREES = {
  'ordre-phases': (p) => clic(p, '#cible'),
  'ordre-inscription': (p) => clic(p, '#cible'),
  'stop-html': (p) => clic(p, '#cible'),
  'stop-immediat': (p) => clic(p, '#cible'),
  'stop-simple-meme-noeud': (p) => clic(p, '#cible'),
  'ajout-pendant-envoi': (p) => clic(p, '#cible'),
  'annule-par-ancetre': (p) => clic(p, '#lien'),
  'temoin-navigation': (p) => clic(p, '#lien'),
  'clic-milieu': (p) => clic(p, '#lien', { button: 'middle' }),
  'clic-ctrl-meta': (p) => avecTouche(p, 'ControlOrMeta', () => clic(p, '#lien')),
  'clic-maj': (p) => avecTouche(p, 'Shift', () => clic(p, '#lien')),
  'entree-lien': async (p) => { await p.focus('#lien'); const a = await p.evaluate(() => document.activeElement.id); await p.keyboard.press('Enter'); return a; },
  'espace-lien': async (p) => { await p.focus('#lien'); const a = await p.evaluate(() => document.activeElement.id); await p.keyboard.press('Space'); return a; },
  'bouton-desactive': (p) => clic(p, '#off', {}, [4, 4]),
  'span-bouton-desactive': (p) => clic(p, '#off-span'),
  'focus-ne-remonte-pas': (p) => clic(p, '#champ'),
  'erreur-image': (p) => p.evaluate(() => { const i = document.getElementById('absente'); return `complete=${i.complete} naturalWidth=${i.naturalWidth}`; }),
  'shadow-ouvert': (p) => clic(p, '#hote-ouvert', {}, [20, 10]),
  'shadow-ferme': (p) => clic(p, '#hote-ferme', {}, [20, 10]),
  'lien-svg': (p) => clic(p, '#rect'),
  'lien-ajoute': async (p) => { await p.waitForFunction(() => window.__j.includes('insere'), null, { timeout: 5000 }); return clic(p, '#lien-tardif'); },
};

const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', moteurs: {}, mesures: [] };
for (const [moteur, lancer] of MOTEURS) {
  const navigateur = await lancer();
  resultats.moteurs[moteur] = navigateur.version();
  for (let p = 1; p <= PASSAGES; p++) {
    const ordre = CAS.map((_, i) => CAS[(i + p) % CAS.length]);   // cas alternés
    for (const cas of ordre) {
      const contexte = await navigateur.newContext();
      const page = await contexte.newPage();
      const erreurs = [];
      page.on('pageerror', (e) => erreurs.push(String(e)));
      const url0 = `${base}/page.html?cas=${cas}`;
      await page.goto(url0, { waitUntil: 'load' });
      await pause(50);
      let temoin = null, journal = null, url = null;
      try {
        temoin = await ENTREES[cas](page);
        await pause(150);
        url = page.url();
        journal = url === url0 ? await page.evaluate(() => window.__j) : null;   // après une navigation, le journal de la page est perdu
      } catch (e) { erreurs.push('banc : ' + String(e).split('\n')[0]); }
      resultats.mesures.push({ moteur, passage: p, cas, temoin, url: url && url.replace(base, ''), journal, erreurs });
      const court = journal ? journal.filter((x) => !(typeof x === 'string' && x.startsWith('temoin-'))).map((x) => typeof x === 'string' ? x : JSON.stringify(x)).join(' ') : '(journal perdu)';
      console.log(`${moteur} p${p} ${cas.padEnd(24)} temoin=${temoin} url=${url && url.replace(base, '')} ${court}${erreurs.length ? ' ERREURS ' + erreurs.join(' | ') : ''}`);
      await contexte.close();
    }
  }
  await navigateur.close();
}
serveur.close();
writeFileSync(`brut/${NOM}.json`, JSON.stringify(resultats, null, 1));
console.log(`moteurs ${JSON.stringify(resultats.moteurs)} ; ${resultats.mesures.length} mesures ; brut/${NOM}.json`);
