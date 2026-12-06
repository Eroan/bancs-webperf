// Banc xpath-interception-console : l'extrait publié (extrait.js) relève-t-il le XPath évalué par un SDK de placement,
// selon l'API qu'il emploie ? Chrome for Testing sans affichage, CDP brut, extrait rejoué en mode console (replMode).
import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const PASSAGES = Number(process.env.PASSAGES || 5);
const [pose, releve] = readFileSync('extrait.js', 'utf8').split('// quelques secondes plus tard :').map(x => x.trim());
const XPATH = "//div[@id='zone']";
const SDK = {
  evaluate: `document.evaluate(${JSON.stringify(XPATH)}, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue`,
  XPathEvaluator: `new XPathEvaluator().evaluate(${JSON.stringify(XPATH)}, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue`,
  createExpression: `document.createExpression(${JSON.stringify(XPATH)}).evaluate(document, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue`,
};
const page = mode => `<!doctype html><title>banc</title><main><div id="zone">contenu</div></main>
<script>setTimeout(() => { const n = ${SDK[mode]}; if (n) { const p = document.createElement('p'); p.id = 'insere'; n.after(p); } }, 1500);</script>`;

const srv = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end('xpath-interception-console');
  res.setHeader('Content-Type', 'text/html'); res.end(page(u.searchParams.get('mode')));
});
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const port = srv.address().port;
if (await (await fetch(`http://127.0.0.1:${port}/__banc`)).text() !== 'xpath-interception-console') throw new Error('BANC ABSENT');

const nav = await lancer(CHROME);
const attendre = ms => new Promise(ok => setTimeout(ok, ms));
const cas = [
  ['evaluate', 'evaluate', 'avant'],
  ['XPathEvaluator', 'XPathEvaluator', 'avant'],
  ['createExpression', 'createExpression', 'avant'],
  ['evaluate-pose-tardive', 'evaluate', 'apres'],
];
const mesures = [];
for (let n = 1; n <= PASSAGES; n++) {
  for (const [nom, mode, moment] of (n % 2 ? cas : [...cas].reverse())) {
    const o = await nav.onglet();
    await o.s('Page.enable');
    const charge = o.attendre('Page.loadEventFired');
    await o.s('Page.navigate', { url: `http://127.0.0.1:${port}/?mode=${mode}` });
    await charge;
    if (moment === 'avant') await o.console(pose);
    await attendre(3000);
    if (moment === 'apres') await o.console(pose);
    const r = await o.console(releve);
    const place = (await o.console(`!!document.querySelector('#zone + #insere')`)).result.value;
    mesures.push({ passage: n, cas: nom, api: mode, pose: moment, xpath_releves: r.result.value ?? null, erreur: r.exceptionDetails?.text ?? null, place });
    await o.fermer();
  }
}
const sortie = { date: new Date().toISOString(), navigateur: nav.version, charge: process.env.CHARGE || null, passages: PASSAGES, xpath: XPATH, mesures };
const f = `brut/serie-${sortie.date.slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify(sortie, null, 1));
await nav.fermer(); srv.closeAllConnections(); srv.close();
console.log(f);
