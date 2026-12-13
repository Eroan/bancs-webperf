// Banc : une page par cas (contenu recouvert ou masqué par un préchargeur retiré 1,5 s après load), LCP relevé après
// la sortie ; un cas où le script du préchargeur échoue ; le relevé des indicateurs par profondeur dans le DOM.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const SORTIE = 1500; // délai entre load et le retrait du préchargeur, en ms
const MASQUES = { recouvert: '', opacity: 'opacity:0', visibility: 'visibility:hidden', display: 'display:none' };
const page = (cas) => `<!doctype html><meta charset="utf-8"><title>${cas}</title>
<style>body{margin:0;font:16px sans-serif}#splash{position:fixed;inset:0;background:#fff;display:grid;place-items:center}
.spinner{width:40px;height:40px;border:4px solid #ccc;border-top-color:#333;border-radius:50%}
#contenu.masque{${MASQUES[cas] ?? ''}}</style>
<div id="splash" class="preloader"><div class="spinner"></div></div>
<main id="contenu" class="${MASQUES[cas] ? 'masque' : ''}"><h1 id="titre">Titre de la page, assez long pour être le plus grand texte</h1>
<p>Un paragraphe court.</p>
<section><div><div><div><div><form><button type="button">Envoyer <span class="spinner-bouton"></span></button></form></div></div></div></div></section>
<svg class="icone-loading" width="10" height="10"><rect width="10" height="10"/></svg></main>
<script>
  window.__lcp = []; window.__sortie = null;
  try { new PerformanceObserver((l) => window.__lcp.push(...l.getEntries().map((e) => ({ t: e.startTime, el: e.element ? e.element.tagName + '#' + e.element.id : null })))).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (e) { window.__lcp = null; }
  addEventListener('load', () => setTimeout(() => {
    ${cas === 'script-en-echec' ? 'fonctionAbsente();' : ''}
    document.getElementById('splash').remove(); document.getElementById('contenu').classList.remove('masque');
    window.__sortie = performance.now();
  }, ${SORTIE}));
</script>`;
// Extrait de console de la fiche du wiki : indicateurs repérés par classe ou id, avec leur profondeur sous <body>.
const RELEVE = `(() => { const m = /loader|loading|spinner|skeleton|preloader|splash|progress-bar|placeholder|shimmer|pulse/i;
  return [...document.body.querySelectorAll('*')]
    .filter(e => m.test((e.getAttribute('class') || '') + ' ' + e.id))
    .map(e => { let d = 0, p = e.parentElement; while (p && p !== document.body) { d++; p = p.parentElement; } return [e, d]; })
    .map(([e, d]) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + '.' + (e.getAttribute('class') || '').split(' ')[0] + ' : ' + d).join(' ; '); })()`;

const serveur = createServer((req, res) => { const cas = req.url.slice(1); res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(page(cas)); });
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const origine = `http://127.0.0.1:${serveur.address().port}`;
const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', sortieMs: SORTIE, moteurs: {}, mesures: [] };
for (const [moteur, lancer] of [['chrome', () => chromium.launch({ channel: 'chrome', headless: true })], ['firefox', () => firefox.launch({ headless: true })], ['webkit', () => webkit.launch({ headless: true })]]) {
  const navigateur = await lancer();
  resultats.moteurs[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    const noter = (famille, cas, valeur) => resultats.mesures.push({ moteur, passage, famille, cas, valeur });
    for (const cas of [...Object.keys(MASQUES), 'script-en-echec']) {
      const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 } });
      const p = await contexte.newPage();
      const erreurs = []; p.on('pageerror', (e) => erreurs.push(e.message));
      await p.goto(`${origine}/${cas}`, { waitUntil: 'load' });
      if (cas === 'recouvert') noter('releve', 'indicateurs et profondeur pendant le splash', await p.evaluate(RELEVE));
      await pause(SORTIE + 1500);
      const r = await p.evaluate(() => ({ lcp: window.__lcp, sortie: window.__sortie, splash: !!document.getElementById('splash') }));
      if (cas === 'script-en-echec') {
        noter('echec', 'splash encore présent 1,5 s après l\'instant prévu de sa sortie', `${r.splash} (erreur de page : ${erreurs.length ? 'oui' : 'non'})`);
      } else if (r.lcp === null) {
        noter('lcp', cas, 'API largest-contentful-paint absente');
      } else {
        const d = r.lcp.at(-1);
        noter('lcp', cas, d ? `${d.el}, ${d.t < r.sortie ? 'avant' : 'après'} la sortie du splash` : 'aucune entrée');
      }
      await contexte.close();
    }
  }
  await navigateur.close();
  console.log(`${moteur} ${resultats.moteurs[moteur]} : ${resultats.mesures.filter((x) => x.moteur === moteur).length} relevés`);
}
serveur.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json`);
