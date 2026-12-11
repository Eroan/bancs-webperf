// Partie A : combien de fois une variable « JavaScript personnalisée » s'exécute-t-elle ?
// Chrome stable sans bridage ; résultat binaire, un passage par cas suffit (déterministe), trois passages
// pour le constater. Réseau externe coupé : aucun appel ne sort de la machine.
// Usage : node comptes.mjs [passages=3] → <SORTIE>/comptes.json
import fs from 'node:fs';
import { chromium } from 'playwright';
import { COMPTES, gtmJs, page } from './conteneurs.mjs';

const PASSAGES = Number(process.argv[2] || 3);
const SORTIE = process.env.SORTIE || 'brut';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const version = browser.version();
console.log('Chrome', version);
const res = [];
for (let n = 1; n <= PASSAGES; n++) {
  for (const [cas, resource] of Object.entries(COMPTES)) {
    const ctx = await browser.newContext();
    const p = await ctx.newPage();
    const bloque = [];
    const corps = gtmJs(resource);
    await p.route('**/*', r => {
      const u = new URL(r.request().url());
      if (u.host !== 'banc.test') { bloque.push(u.host); return r.abort(); }
      if (u.pathname === '/gtm.js') return r.fulfill({ contentType: 'text/javascript', body: corps });
      return r.fulfill({ contentType: 'text/html', body: page({ liens: 10 }) });
    });
    await p.goto('http://banc.test/', { waitUntil: 'load' });
    await p.waitForFunction(() => window.dataLayer.some(e => e.event === 'gtm.load'), null, { timeout: 10000 });
    await p.waitForTimeout(1000);
    const lire = () => p.evaluate(() => ({ n: { ...(window.__n || {}) }, t: window.__t || 0, lu: window.__lu || null, ev: window.__ev || null,
      evenements: window.dataLayer.map(e => e.event).filter(Boolean) }));
    const r0 = await lire();
    await p.evaluate(() => window.dataLayer.push({ event: 'e1' })); await p.waitForTimeout(300);
    const r1 = await lire();
    await p.evaluate(() => window.dataLayer.push({ event: 'e2' })); await p.waitForTimeout(300);
    const r2 = await lire();
    const ligne = { passage: n, cas, apres_chargement: r0, apres_e1: r1, apres_e2: r2, hotes_bloques: [...new Set(bloque)] };
    res.push(ligne);
    console.log(JSON.stringify({ cas, n, chargement: r0.n, t0: r0.t, lu: r0.lu, ev: r2.ev, e1: r1.n, e2: r2.n, evts: r2.evenements.join(',') }));
    await ctx.close();
  }
}
await browser.close();
fs.writeFileSync(`${SORTIE}/comptes.json`, JSON.stringify({ chrome: version, date: new Date().toISOString(), res }, null, 1));
