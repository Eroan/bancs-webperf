// Banc ICP : pour chaque passage et chaque cas, un contexte neuf, un clic sur #bouton, le journal relevé 2 s après.
import { chromium } from 'playwright';
import { writeFileSync } from 'node:fs';
import os from 'node:os';
import { demarrer, CAS } from './serveur.mjs';

const PASSAGES = +(process.env.PASSAGES || 10);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const SEULS = process.env.CAS ? process.env.CAS.split(',') : Object.keys(CAS);
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

const { serveur, origine } = await demarrer();
if (await (await fetch(`${origine}/__banc`)).text() !== 'banc-interaction-contentful-paint') { console.error('BANC ABSENT'); process.exit(1); }
console.log(`témoin : marqueur relu sur ${origine}`);

const navigateur = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-mock-keychain', '--password-store=basic'] });
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', chrome: navigateur.version(), charge: { debut: os.loadavg() }, support: null, mesures: [] };

// Témoin de support, page neuve
{
  const c = await navigateur.newContext(); const p = await c.newPage();
  await p.goto(`${origine}/cas/synchrone.html`);
  resultats.support = await p.evaluate(() => PerformanceObserver.supportedEntryTypes);
  await c.close();
}
console.log(`Chrome ${resultats.chrome} ; types : ${resultats.support.filter((t) => /contentful|soft/.test(t)).join(', ')}`);

for (let passage = 1; passage <= PASSAGES; passage++) {
  for (const cas of SEULS) {
    const contexte = await navigateur.newContext({ viewport: { width: 800, height: 600 }, deviceScaleFactor: 1 });
    const page = await contexte.newPage();
    const erreursPage = [];
    page.on('pageerror', (e) => erreursPage.push(String(e)));
    const mesure = { passage, cas, erreursPage };
    try {
      await page.goto(`${origine}/cas/${cas}.html`, { waitUntil: 'load', timeout: 15000 });
      await pause(800);
      await page.click('#bouton');
      const geste = CAS[cas].geste;
      if (geste) {
        await pause(150);
        if (geste === 'clic-inerte') await page.mouse.click(675, 450);
        else if (geste === 'molette') { await page.mouse.move(400, 300); await page.mouse.wheel(0, 100); }
        else if (geste === 'scrollTo') await page.evaluate(() => scrollTo(0, 100));
      }
      await pause(2000);
      Object.assign(mesure, await page.evaluate(() => {
        const g = document.getElementById('grand'); const r = g ? g.getBoundingClientRect() : null;
        return { j: window.__j, chemin: location.pathname, scrollY,
          grand: r ? { haut: r.top, hauteur: r.height, visible: getComputedStyle(g).display !== 'none' && !g.hidden } : null,
          image: document.getElementById('image') ? document.getElementById('image').naturalWidth : null,
          affichages: typeof affichages !== 'undefined' ? [...affichages] : 'ABSENT' };
      }));
    } catch (e) { mesure.echec = String(e); }
    resultats.mesures.push(mesure);
    await contexte.close();
  }
  process.stdout.write(`passage ${passage}/${PASSAGES} `);
}
console.log();
resultats.charge.fin = os.loadavg();
await navigateur.close();
serveur.close();
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json (${resultats.mesures.length} chargements)`);
