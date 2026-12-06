// Banc chargeur-intersection-composant : le chargeur AwpIntersectionLoader (copie exacte du snippet du wiki) face à
// cinq cas de la fiche : marge, cible très haute, ordre d'exécution, nonce CSP, cible absente. Requêtes comptées côté serveur.
import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const PASSAGES = Number(process.env.PASSAGES || 5);
const CHARGEUR = readFileSync('awp-intersection-loader.js', 'utf8');
const NONCE = 'banc-n0nce-fixe';
const compte = {};
const DIFFERE = (cible, src, attr = '') => `<script type="delay/intersectionload" data-target="${cible}" src="/s/${src}"${attr}></script>`;
const JOURNAL = `<script${'%N'}>window.journal = []; document.addEventListener('securitypolicyviolation', e => journal.push('violation:' + (e.blockedURI || 'inline').split('/').pop()));</script>`;
const page = (chemin, q) => {
  const ent = (n = '') => JOURNAL.replace('%N', n);
  const tete = (n = '') => `<!doctype html><html><head><title>banc</title><style>body{margin:0}</style>${ent(n)}<script defer src="/awp.js"${n}></script></head><body>`;
  if (chemin === '/marge') return `${tete()}<div style="height:calc(100vh + ${q.get('e')}px)"></div><div id="cible" style="height:400px;background:#ccc"></div><div style="height:3000px"></div>${DIFFERE('#cible', `marge-${q.get('e')}.js`)}</body></html>`;
  if (chemin === '/grande') return `${tete()}<div style="height:calc(100vh + 1000px)"></div><div id="cible" style="height:20000px;background:#ccc"></div>${DIFFERE('#cible', 'grande.js')}</body></html>`;
  if (chemin === '/ordre') return `${tete()}<div id="c" style="height:300px"></div>${DIFFERE('#c', 'lent.js')}${DIFFERE('#c', 'rapide.js')}
<script type="delay/intersectionload" data-target="#c">journal.push('inline'); document.addEventListener('#c-loaded', e => journal.push('evt:' + e.detail.src.split('/').pop()));</script></body></html>`;
  if (chemin === '/nonce') {
    const n = ` nonce="${NONCE}"`;
    return `${tete(n)}<div id="c" style="height:300px"></div>${DIFFERE('#c', 'nonce.js', n)}
<script type="delay/intersectionload" data-target="#c"${n}>journal.push('inline-nonce'); journal.push('attribut:' + JSON.stringify(document.currentScript.getAttribute('nonce')));</script>
${DIFFERE('#c', 'sans-nonce.js')}
<script${n}>{ const el = document.querySelector('script[data-target][src="/s/nonce.js"]'); journal.push('attribut-origine:' + JSON.stringify(el.getAttribute('nonce')), 'propriete-origine:' + (el.nonce === '${NONCE}')); }</script></body></html>`;
  }
  if (chemin === '/absente') return `${tete()}<div id="c" style="height:300px"></div>${DIFFERE('#absente', 'absente.js')}</body></html>`;
  return null;
};
const SCRIPTS = {
  'lent.js': "journal.push('lent'); window.lib = 1;",
  'rapide.js': "journal.push('rapide:' + (window.lib ? 'lib' : 'sans-lib'));",
};
const srv = http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end('chargeur-intersection-composant');
  const cle = u.pathname + (u.pathname === '/marge' ? `?e=${u.searchParams.get('e')}` : '');
  compte[cle] = (compte[cle] || 0) + 1;
  res.setHeader('Cache-Control', 'no-store');
  if (u.pathname === '/awp.js') { res.setHeader('Content-Type', 'text/javascript'); return res.end(CHARGEUR); }
  if (u.pathname.startsWith('/s/')) {
    const nom = u.pathname.slice(3);
    if (nom === 'lent.js') await new Promise(ok => setTimeout(ok, 500));
    res.setHeader('Content-Type', 'text/javascript');
    return res.end(SCRIPTS[nom] ?? `journal.push(${JSON.stringify(nom.replace('.js', ''))});`);
  }
  const html = page(u.pathname, u.searchParams);
  if (!html) { res.statusCode = 404; return res.end(); }
  if (u.pathname === '/nonce') res.setHeader('Content-Security-Policy', `script-src 'nonce-${NONCE}'`);
  res.setHeader('Content-Type', 'text/html');
  res.end(html);
});
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const O = `http://127.0.0.1:${srv.address().port}`;
if (await (await fetch(`${O}/__banc`)).text() !== 'chargeur-intersection-composant') throw new Error('BANC ABSENT');

const attendre = ms => new Promise(ok => setTimeout(ok, ms));
const LIRE = `({ journal: window.journal, scrollY: window.scrollY, hauteur: innerHeight })`;
const passages = [];
let version;
for (let n = 1; n <= PASSAGES; n++) {
  const nav = await lancer(CHROME); version = nav.version;
  const r = { passage: n };
  for (const chemin of ['/marge?e=190', '/marge?e=210', '/grande', '/ordre', '/nonce', '/absente']) {
    for (const k of Object.keys(compte)) delete compte[k];
    const o = await nav.onglet();
    await o.s('Emulation.setDeviceMetricsOverride', { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
    await o.s('Page.enable');
    const charge = o.attendre('Page.loadEventFired');
    await o.s('Page.navigate', { url: `${O}${chemin}` });
    await charge;
    await attendre(3000);
    const lecture = { lu: (await o.console(LIRE)).result.value, requetes: { ...compte } };
    if (chemin === '/grande') {
      await o.console('window.scrollTo(0, 900)');
      await attendre(3000);
      lecture.apres_defilement = { lu: (await o.console(LIRE)).result.value, requetes: { ...compte } };
    }
    r[chemin] = lecture;
    await o.fermer();
  }
  passages.push(r);
  await nav.fermer();
}
const sortie = { date: new Date().toISOString(), navigateur: version, charge: process.env.CHARGE || null, origine: 'http://127.0.0.1:<port>', passages };
const f = `brut/serie-${sortie.date.slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify(JSON.parse(JSON.stringify(sortie).replaceAll(O, 'http://127.0.0.1:<port>')), null, 1));
srv.closeAllConnections(); srv.close();
console.log(f);
