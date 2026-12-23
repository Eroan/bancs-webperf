// Banc : ordre de jQuery ready, de l'exécution d'avance.js et de DOMContentLoaded, par variante et par moteur.
import { chromium, firefox, webkit } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { demarrer, VARIANTES, RETARD } from './serveur.mjs';

const PASSAGES = +(process.env.PASSAGES || 5);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const MOTEURS = [
  ['chrome', () => chromium.launch({ channel: 'chrome', headless: true })],
  ['firefox', () => firefox.launch({ headless: true })],
  ['webkit', () => webkit.launch({ headless: true })],
];
const { serveur, port, journal } = await demarrer();
const base = `http://127.0.0.1:${port}`;
if (await (await fetch(`${base}/__banc`)).text() !== 'banc-jquery-ready-differe') { console.error('BANC ABSENT'); process.exit(1); }
const resultats = { date: new Date().toISOString(), passages: PASSAGES, retard_ms: RETARD, playwright: '1.65.0', jquery: readFileSync(new URL(`./node_modules/${process.env.JQUERY || 'jquery'}/package.json`, import.meta.url), 'utf8').match(/"version": "([^"]+)/)[1], moteurs: {}, mesures: [] };
const noms = Object.keys(VARIANTES);
for (const [moteur, lancer] of MOTEURS) {
  const nav = await lancer();
  resultats.moteurs[moteur] = nav.version();
  for (let p = 1; p <= PASSAGES; p++) {
    for (const variante of noms.map((_, i) => noms[(i + p) % noms.length])) {
      const ctx = await nav.newContext();
      const page = await ctx.newPage();
      const erreurs = [];
      page.on('pageerror', e => erreurs.push(String(e)));
      const avant = journal.length;
      await page.goto(`${base}/v/${variante}`, { waitUntil: 'load', timeout: 20000 });
      await page.waitForTimeout(200);
      const log = await page.evaluate(() => window.__log);
      const j = journal.slice(avant);
      const dem = j.find(x => x.url && x.url.startsWith('/avance.js'));
      const fin = j.find(x => x.fin && x.fin.startsWith('/avance.js'));
      const m = { moteur, passage: p, variante, erreurs, log, avance_servi_ms: (dem && fin) ? fin.t - dem.t : null };
      resultats.mesures.push(m);
      console.log(`${moteur} p${p} ${variante.padEnd(25)} ${log.map(e => e[0] + (e[0] === 'ready' ? (e[2] ? '(avance)' : '(SANS avance)') : '') + '@' + Math.round(e[1])).join(' > ')} servi=${m.avance_servi_ms}${erreurs.length ? ' ERREURS ' + erreurs.join(' | ') : ''}`);
      await ctx.close();
    }
  }
  await nav.close();
}
serveur.close();
writeFileSync(`brut/${NOM}.json`, JSON.stringify(resultats, null, 1));
console.log(`moteurs ${JSON.stringify(resultats.moteurs)} ; brut/${NOM}.json`);
