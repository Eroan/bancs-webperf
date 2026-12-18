// Banc d2-preconnect (rejeu de l'observation 1303, 2026-12-18) : un <link rel=preconnect> avec ou sans crossorigin
// ouvre-t-il une connexion que la requête suivante réutilise, selon le binaire (chrome-headless-shell, Chrome for
// Testing complet en --headless=new, Chrome installé en --headless=new) et l'origine (locale ou CDN public en HTTPS) ?
// Relevé : timing.connectStart (-1 = connexion déjà ouverte), connectionId, connectionReused (CDP) ; en local, en plus,
// connexions TCP acceptées par le serveur B et connexion qui porte la requête. Navigateur relancé, profil neuf par cas.
import http from 'node:http';
import { writeFileSync } from 'node:fs';
import os from 'node:os';
import { lancer } from './cdp.mjs';

const MARQUEUR = 'd2-preconnect-banc';
const PW = `${os.homedir()}/Library/Caches/ms-playwright`;
const PLEIN = ['--headless=new', '--use-mock-keychain', '--password-store=basic', '--no-first-run', '--no-default-browser-check'];
const NAVS = {
  hs159: { chemin: `${os.homedir()}/Tools/bancs-webperf/resource-hints-ecarts/vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell`, args: ['--headless'] },
  hs156: { chemin: `${PW}/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell`, args: ['--headless'] },
  cft156: { chemin: `${PW}/chromium-1248/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing`, args: PLEIN },
  canary: { chemin: '/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary', args: PLEIN },
  chrome159: { chemin: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: PLEIN },
};
const choix = (process.env.NAVS || 'hs159,hs156,cft156,chrome159').split(',');
const ORIGINES = (process.env.ORIGINES || 'locale,distante').split(',');
const ATTENTE = Number(process.env.ATTENTE ?? 0);
const DELAI = Number(process.env.DELAI ?? 1500);
const N = Number(process.env.N || 10), NX = Number(process.env.NX || 5), NT = Number(process.env.NT || 3);
const DISTANT = {
  script: 'https://cdn.jsdelivr.net/npm/js-cookie@3.0.5/dist/js.cookie.min.js',
  police: 'https://cdn.jsdelivr.net/npm/@fontsource/inter@5.1.0/files/inter-latin-400-normal.woff2',
  origine: 'https://cdn.jsdelivr.net',
};

// Serveur B (origine locale de la ressource) : numérote chaque connexion acceptée.
let journalB = { connexions: [], requetes: [] }, t0 = 0, n = 0;
const B = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end(MARQUEUR);
  journalB.requetes.push({ chemin: u.pathname + u.search, connexion: req.socket.__n, ms: Date.now() - t0 });
  res.setHeader('Cache-Control', 'no-store');
  if (u.pathname === '/script.js') { res.setHeader('Content-Type', 'text/javascript'); return res.end('window.__s = (window.__s||0)+1;'); }
  res.setHeader('Access-Control-Allow-Origin', '*'); res.setHeader('Content-Type', 'font/woff2'); res.end(Buffer.alloc(64));
});
B.on('connection', s => { s.__n = ++n; const e = { connexion: s.__n, ms: Date.now() - t0, fermee_ms: null }; journalB.connexions.push(e); s.on('close', () => { e.fermee_ms = Date.now() - t0; }); });
let servies = 0;
const A = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') return res.end(MARQUEUR);
  if (u.pathname === '/favicon.ico') { res.statusCode = 204; return res.end(); }
  if (u.pathname === '/') servies++;
  res.setHeader('Cache-Control', 'no-store'); res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.end(page(u.searchParams.get('o'), u.searchParams.get('indice'), u.searchParams.get('ressource'), u.searchParams.get('double') === '1'));
});
await Promise.all([A.listen(0, '127.0.0.1'), B.listen(0, '127.0.0.1')].map(s => new Promise(ok => s.once('listening', ok))));
const OA = `http://127.0.0.1:${A.address().port}`, OB = `http://localhost:${B.address().port}`;
for (const o of [OA, OB]) if (await (await fetch(`${o}/__banc`)).text() !== MARQUEUR) { console.error('BANC ABSENT', o); process.exit(3); }
B.closeAllConnections(); n = 0;

const cible = (o, ressource) => o === 'locale' ? (ressource === 'script' ? `${OB}/script.js` : `${OB}/police.woff2`) : DISTANT[ressource];
const page = (o, indice, ressource, double) => {
  const origine = o === 'locale' ? OB : DISTANT.origine, url = cible(o, ressource);
  const lien = indice === 'sans' ? `<link rel="preconnect" href="${origine}">` : indice === 'avec' ? `<link rel="preconnect" href="${origine}" crossorigin>` : indice === 'dns' ? `<link rel="dns-prefetch" href="${origine}">` : '';
  const charger = ressource === 'script'
    ? `const ch = (u, f) => { const s = document.createElement('script'); s.src = u; s.onload = f; document.head.append(s); };
       ch('${url}', ${double ? `() => ch('${url}?b=2')` : 'null'});`
    : `new FontFace('P', 'url(${url})').load().catch(() => {})${double ? `.then(() => new FontFace('Q', 'url(${url}?b=2)').load().catch(() => {}))` : ''};`;
  return `<!doctype html><html><head><meta charset="utf-8"><title>${MARQUEUR}</title>${lien}</head><body><p id="m">${MARQUEUR}</p><script>
addEventListener('load', () => setTimeout(() => { ${charger} }, ${DELAI}));
</script></body></html>`;
};

const attendre = ms => new Promise(ok => setTimeout(ok, ms));
async function passage(nav, o, indice, ressource, double) {
  journalB = { connexions: [], requetes: [] }; n = 0; servies = 0;
  const b = await lancer(NAVS[nav].chemin, [...NAVS[nav].args, ...(process.env.EXTRA ? process.env.EXTRA.split(' ') : [])]);
  const out = { nav, version: b.version, origine: o, indice, ressource, double };
  try {
    const g = await b.onglet();
    await g.s('Page.enable'); await g.s('Network.enable');
    if (ATTENTE) await attendre(ATTENTE);
    t0 = Date.now();
    await g.s('Page.navigate', { url: `${OA}/?o=${o}&indice=${indice}&ressource=${ressource}&double=${double ? 1 : 0}` });
    await g.attendre(e => e.method === 'Page.loadEventFired');
    const base = cible(o, ressource), attendu = double ? 2 : 1;
    const rep = () => g.evenements.filter(e => e.method === 'Network.responseReceived' && e.params.response.url.startsWith(base));
    const fin = Date.now() + 12000;
    while (rep().length < attendu && Date.now() < fin) await attendre(50);
    await attendre(300);
    const titre = await g.s('Runtime.evaluate', { expression: 'document.getElementById("m")?.textContent', returnByValue: true });
    out.marqueur = titre.result.value === MARQUEUR;
    out.page_servie = servies;
    out.reponses = rep().map(e => { const r = e.params.response, t = r.timing || {};
      return { url: r.url.replace(OB, '<B>'), status: r.status, mime: r.mimeType, protocole: r.protocol, connectionId: r.connectionId, connectionReused: r.connectionReused,
        dnsStart: t.dnsStart ?? null, dnsEnd: t.dnsEnd ?? null, connectStart: t.connectStart ?? null, connectEnd: t.connectEnd ?? null, sslStart: t.sslStart ?? null, sslEnd: t.sslEnd ?? null, ms: Date.now() - t0 }; });
    if (o === 'locale') { out.connexions_B = journalB.connexions; out.requetes_B = journalB.requetes; }
  } catch (e) { out.erreur = String(e); }
  if (o === 'locale') out.connexions_B = journalB.connexions.map(x => ({ ...x }));
  await b.fermer(); B.closeAllConnections();
  return out;
}

const cas = [], debut = new Date().toISOString(), charge0 = os.loadavg();
for (const nav of choix) for (const o of ORIGINES) {
  // Témoin positif de l'instrument d'abord : sans indice, deux requêtes successives vers la même origine ; la seconde doit
  // reprendre la connexion de la première (connectStart -1). Puis la série, cas alternés à chaque passage.
  for (let p = 1; p <= NT; p++) for (const r of ['script', 'police']) {
    const c = await passage(nav, o, 'aucun', r, true); c.serie = 'temoin'; c.passage = p; cas.push(c);
    process.stderr.write(`${nav} ${o} témoin ${r} ${c.reponses?.map(x => x.connectStart).join('/')}\n`);
  }
  for (let p = 1; p <= N; p++) {
    const liste = process.env.LISTE ? process.env.LISTE.split(',').map(x => x.split('-')) : [['aucun', 'script'], ['sans', 'script'], ['avec', 'police'], ['aucun', 'police']];
    if (p <= NX) liste.push(['avec', 'script'], ['sans', 'police']);
    for (const [indice, r] of liste) {
      if (process.env.CAS && process.env.CAS !== `${indice}-${r}`) continue;
      const c = await passage(nav, o, indice, r, false); c.serie = 'cas'; c.passage = p; cas.push(c);
      process.stderr.write(`${nav} ${o} ${indice} ${r} p${p} cs=${c.reponses?.[0]?.connectStart} connB=${c.connexions_B?.length ?? '-'}\n`);
    }
  }
}
const sortie = { debut, fin: new Date().toISOString(), plateforme: `${os.platform()} ${os.release()} ${os.arch()}`, node: process.version,
  charge: { debut: charge0, fin: os.loadavg(), garde: process.env.CHARGE || null }, params: { N, NX, NT, DELAI, ATTENTE, choix, ORIGINES, DISTANT },
  origines_locales: { A: 'http://127.0.0.1:<port A>', B: 'http://localhost:<port B>' }, cas };
const f = `brut/serie-${process.env.NOM || 'serie'}-N${N}-${debut.slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify(sortie, null, 1));
for (const s of [A, B]) { s.closeAllConnections(); s.close(); }
console.log(f);
