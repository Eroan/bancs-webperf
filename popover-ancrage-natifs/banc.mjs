// Banc : chaque fichier tests-*.mjs exporte run(page, base, { cdp }) ; il est joué dans Chrome stable, Firefox et WebKit
// de Playwright, sur les pages de www/ servies en local. Écrit brut/serie.json (un objet par moteur et par test).
import { chromium, firefox, webkit } from 'playwright';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';

const TESTS = ['popover', 'imbrique', 'ancrage', 'repli'];
const serveur = createServer((req, res) => {
  const f = new URL(`./www${req.url.split('?')[0]}`, import.meta.url);
  if (!existsSync(f)) { res.writeHead(404); return res.end('absent'); }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); res.end(readFileSync(f));
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${serveur.address().port}`;
if (!(await (await fetch(`${base}/popover.html`)).text()).includes('popover')) { console.error('BANC ABSENT'); process.exit(1); }

const resultats = { date: new Date().toISOString(), playwright: '1.65.0', moteurs: {}, tests: {} };
for (const [nom, lancer] of [['chrome', () => chromium.launch({ channel: 'chrome', headless: true })], ['firefox', () => firefox.launch({ headless: true })], ['webkit', () => webkit.launch({ headless: true })]]) {
  const navigateur = await lancer();
  resultats.moteurs[nom] = navigateur.version();
  for (const test of TESTS) {
    const { run } = await import(`./tests-${test}.mjs`);
    const contexte = await navigateur.newContext({ viewport: { width: 1000, height: 800 } });
    const page = await contexte.newPage();
    let cdp;
    if (nom === 'chrome') { cdp = await contexte.newCDPSession(page); await cdp.send('Accessibility.enable'); await cdp.send('DOM.enable'); }
    const garde = setTimeout(() => { console.error('DÉLAI DÉPASSÉ', nom, test); process.exit(3); }, 120000);
    try { (resultats.tests[test] ||= {})[nom] = await run(page, base, { cdp, nom }); }
    catch (e) { (resultats.tests[test] ||= {})[nom] = { erreur: String(e).slice(0, 300) }; }
    clearTimeout(garde);
    await contexte.close();
  }
  await navigateur.close();
  console.log(`${nom} ${resultats.moteurs[nom]} : ${TESTS.length} tests`);
}
serveur.close();
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify(resultats, null, 1));
