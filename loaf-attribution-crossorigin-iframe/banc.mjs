// Banc loaf-attribution-crossorigin-iframe : clic réel sur un bouton dont l'écouteur occupe 150 ms le thread principal ;
// entrées long-animation-frame lues dans la page, et dans l'iframe d'un autre site par sa propre session CDP.
import http from 'node:http';
import { writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const PASSAGES = Number(process.env.PASSAGES || 5);
const ISOLATION = process.env.ISOLATION !== '0'; // --site-per-process : chaque site dans son processus, comme Chrome de bureau
const TACHE = `var clics = 0;
function traiterClic() { clics++; var t = performance.now(); while (performance.now() - t < 150) {} }
document.getElementById('bouton').addEventListener('click', traiterClic);`;
const BOUTON = '<button id="bouton" style="position:absolute;left:0;top:0;width:300px;height:200px">clic</button>';
const serveur = (nom) => http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end('loaf-attribution-crossorigin-iframe');
  res.setHeader('Cache-Control', 'no-store');
  if (nom !== 'A') res.setHeader('Access-Control-Allow-Origin', '*');
  if (u.pathname.endsWith('.js')) { res.setHeader('Content-Type', 'text/javascript'); return res.end(TACHE); }
  res.setHeader('Content-Type', 'text/html');
  const corps = {
    '/sans': `${BOUTON}<script src="${OB}/tiers.js"></script>`,
    '/avec': `${BOUTON}<script src="${OB}/tiers.js" crossorigin="anonymous"></script>`,
    '/meme-origine': `${BOUTON}<script src="/tiers.js"></script>`,
    '/parent': `<iframe src="${OB}/iframe" style="position:absolute;left:0;top:0;width:300px;height:200px;border:0"></iframe>`,
    '/parent-meme-site': `<iframe src="${OC}/iframe" style="position:absolute;left:0;top:0;width:300px;height:200px;border:0"></iframe>`,
    '/iframe': `${BOUTON}<script src="/iframe.js"></script>`,
  }[u.pathname];
  if (!corps) { res.statusCode = 404; return res.end(); }
  res.end(`<!doctype html><html><head><title>banc</title><style>body{margin:0}</style></head><body>${corps}</body></html>`);
});
const A = serveur('A'), B = serveur('B'), C = serveur('C');
await Promise.all([A, B, C].map(s => new Promise(ok => s.listen(0, '127.0.0.1', ok))));
// A et C : même site (même hôte, ports différents), origines distinctes ; B : autre site.
const OA = `http://127.0.0.1:${A.address().port}`, OB = `http://localhost:${B.address().port}`, OC = `http://127.0.0.1:${C.address().port}`;
for (const o of [OA, OB, OC]) if (await (await fetch(`${o}/__banc`)).text() !== 'loaf-attribution-crossorigin-iframe') throw new Error('BANC ABSENT');

const attendre = ms => new Promise(ok => setTimeout(ok, ms));
// Entrées LoAF de 100 ms ou plus (la tâche dure 150 ms), réduites à ce que le dossier de preuve lit.
const LIRE = `await new Promise(ok => {
  new PerformanceObserver(l => ok(l.getEntries())).observe({ type: 'long-animation-frame', buffered: true });
  setTimeout(() => ok([]), 1000);
}).then(es => ({ clics: typeof clics === 'number' ? clics : null,
  frames: es.filter(e => e.duration >= 100).map(e => ({ duree: Math.round(e.duration),
    scripts: e.scripts.map(s => ({ sourceURL: s.sourceURL, sourceFunctionName: s.sourceFunctionName,
      sourceCharPosition: s.sourceCharPosition, invoker: s.invoker, invokerType: s.invokerType, duree: Math.round(s.duration) })) })) }))`;
const cliquer = async (o, x, y) => {
  for (const type of ['mousePressed', 'mouseReleased'])
    await o.s('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 });
};

const passages = [];
let version;
for (let n = 1; n <= PASSAGES; n++) {
  const nav = await lancer(CHROME, ISOLATION ? ['--site-per-process'] : []); version = nav.version;
  const r = { passage: n };
  for (const page of ['/sans', '/avec', '/meme-origine', '/parent', '/parent-meme-site']) {
    const o = await nav.onglet();
    await o.s('Emulation.setDeviceMetricsOverride', { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
    await o.s('Page.enable'); await o.s('Runtime.enable');
    await o.s('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: false, flatten: true });
    const charge = o.attendre('Page.loadEventFired');
    await o.s('Page.navigate', { url: `${OA}${page}` });
    await charge;
    await attendre(1500);
    await cliquer(o, 150, 100);
    await attendre(1500);
    const lu = (await o.console(LIRE)).result.value;
    const sortie = { page: lu };
    if (page.startsWith('/parent')) {
      const OI = page === '/parent' ? OB : OC;
      const att = o.evenements.find(e => e.method === 'Target.attachedToTarget' && e.params.targetInfo.type === 'iframe');
      // Iframe d'un autre site : cible séparée si le navigateur l'isole dans son processus, sinon contexte
      // d'exécution de la même page (chrome-headless-shell n'isole pas forcément les sites).
      const ctx = o.evenements.find(e => e.method === 'Runtime.executionContextCreated' && e.params.context.origin === OI && e.params.context.auxData?.isDefault);
      const v = att
        ? await nav.envoyer('Runtime.evaluate', { expression: LIRE, replMode: true, awaitPromise: true, returnByValue: true }, att.params.sessionId)
        : ctx ? await o.s('Runtime.evaluate', { expression: LIRE, replMode: true, awaitPromise: true, returnByValue: true, contextId: ctx.params.context.id }) : null;
      sortie.iframe_lue_par = att ? 'cible séparée (Target.setAutoAttach)' : ctx ? 'contexte de la même page (Runtime.executionContextCreated)' : 'non lue';
      sortie.iframe = v?.result?.value ?? null;
    }
    r[page] = sortie;
    await o.fermer();
  }
  passages.push(r);
  await nav.fermer();
}
const sortie = { date: new Date().toISOString(), navigateur: version, isolation: ISOLATION ? '--site-per-process' : 'défaut de chrome-headless-shell', charge: process.env.CHARGE || null, origines: { A: 'http://127.0.0.1:<port A>', B: 'http://localhost:<port B>', C: 'http://127.0.0.1:<port C>' }, passages };
const remplace = x => JSON.parse(JSON.stringify(x).replaceAll(OA, 'http://127.0.0.1:<port A>').replaceAll(OB, 'http://localhost:<port B>').replaceAll(OC, 'http://127.0.0.1:<port C>'));
const f = `brut/serie-${sortie.date.slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify(remplace(sortie), null, 1));
for (const s of [A, B, C]) { s.closeAllConnections(); s.close(); }
console.log(f);
