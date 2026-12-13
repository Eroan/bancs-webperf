// Banc : compteur LayoutCount du protocole DevTools autour de chaque variante (page neuve à chaque fois), puis
// lecture de l'entrée long-animation-frame produite par la même variante dans une tâche de plus de 50 ms.
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const PAGE = readFileSync(new URL('./page.html', import.meta.url));
const serveur = createServer((req, res) => { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(PAGE); });
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const URL_PAGE = `http://127.0.0.1:${serveur.address().port}/`;
const pause = (ms) => new Promise((r) => setTimeout(r, ms));
const VARIANTES = ['aucune', 'melee', 'lecturesAvant', 'ecrituresAvant'];
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', elements: 500, moteurs: {}, mesures: [] };

{ // Chrome : compteur de mises en page, puis Long Animation Frames
  const navigateur = await chromium.launch({ channel: 'chrome', headless: true });
  resultats.moteurs.chrome = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    for (const variante of VARIANTES) {
      const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 } });
      const page = await contexte.newPage();
      const cdp = await contexte.newCDPSession(page);
      await cdp.send('Performance.enable');
      await page.goto(URL_PAGE, { waitUntil: 'load' }); await pause(300);
      const compteur = async () => (await cdp.send('Performance.getMetrics')).metrics.find((m) => m.name === 'LayoutCount').value;
      const avant = await compteur();
      // Le compteur est relu après l'image suivante : il additionne les mises en page forcées dans le script et celle,
      // ordinaire, de l'image qui suit (lu aussitôt, il dépendrait de l'instant où cette image est produite).
      const total = await page.evaluate(async (v) => { const t = window.variantes[v](); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); return t; }, variante);
      const apres = await compteur();
      resultats.mesures.push({ moteur: 'chrome', passage, famille: 'compteur', cas: variante, valeur: `${apres - avant} mise(s) en page après l'image suivante, somme des hauteurs lues ${total}` });
      await contexte.close();
    }
    for (const variante of VARIANTES.slice(1)) {
      const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 } });
      const page = await contexte.newPage();
      await page.goto(URL_PAGE, { waitUntil: 'load' }); await pause(300);
      await page.evaluate(() => { window.__loaf.length = 0; });
      await page.evaluate((v) => window.dansUneTrameLongue(v), variante);
      await pause(500);
      const r = await page.evaluate(() => {
        const trame = window.__loaf.find((e) => e.scripts.some((s) => /tacheDuBanc/.test(s.sourceFunctionName || '') || s.invokerType === 'user-callback'));
        if (!trame) return null;
        const script = trame.scripts.find((s) => /tacheDuBanc/.test(s.sourceFunctionName || '')) || trame.scripts[0];
        return { champsTrame: ['styleDuration', 'layoutDuration', 'styleAndLayoutStart', 'blockingDuration'].filter((c) => c in trame),
          champsScript: ['forcedStyleAndLayoutDuration', 'forcedStyleDuration', 'forcedLayoutDuration'].filter((c) => c in script),
          force: script.forcedStyleAndLayoutDuration > 0, fonction: script.sourceFunctionName, duree: trame.duration };
      });
      const noter = (cas, valeur) => resultats.mesures.push({ moteur: 'chrome', passage, famille: 'loaf', cas, valeur });
      if (!r) { noter(`${variante} : entrée`, 'aucune entrée long-animation-frame'); } else {
        noter(`${variante} : entrée`, `trame de plus de 50 ms rapportée (${r.duree > 50}), script ${r.fonction}`);
        noter(`${variante} : forcedStyleAndLayoutDuration du script`, r.force ? 'non nul' : 'nul');
        noter('champs de la trame', r.champsTrame.join(', '));
        noter('champs du script', r.champsScript.join(', '));
      }
      await contexte.close();
    }
  }
  await navigateur.close();
}
for (const [moteur, type] of [['firefox', firefox], ['webkit', webkit]]) { // Prise en charge de l'API hors Chromium
  const navigateur = await type.launch({ headless: true });
  resultats.moteurs[moteur] = navigateur.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    const page = await navigateur.newPage();
    await page.goto(URL_PAGE, { waitUntil: 'load' });
    const v = await page.evaluate(() => `long-animation-frame dans supportedEntryTypes : ${PerformanceObserver.supportedEntryTypes.includes('long-animation-frame')}`);
    resultats.mesures.push({ moteur, passage, famille: 'prise-en-charge', cas: 'API Long Animation Frames', valeur: v });
    await page.close();
  }
  await navigateur.close();
}
serveur.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json (${resultats.mesures.length} relevés) ; ${Object.entries(resultats.moteurs).map(([m, v]) => `${m} ${v}`).join(', ')}`);
