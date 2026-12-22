// Poids réel de modèles publics de constructeurs de sites, page d'accueil, premier affichage à froid, sans défilement ni clic.
// F=wix, squarespace, webflow ou framer. Sortie 1, sans rien écrire, si un témoin échoue (page locale aux octets connus, ou page non servie par le constructeur).
import { chromium } from 'playwright'; import fs from 'node:fs'; import http from 'node:http';
const F = process.env.F, M = JSON.parse(fs.readFileSync('modeles.json'));
const HOTE = { wix: 'parastorage.com', squarespace: 'sqspcdn.com', webflow: 'website-files.com', framer: 'framerusercontent.com' }[F];
if (!M[F] || !HOTE) { console.error('F inconnu'); process.exit(2); }
const nav = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const V = nav.version().split('.')[0];
const VUES = { mobile: { viewport: { width: 412, height: 823 }, deviceScaleFactor: 1.75, isMobile: true, hasTouch: true, userAgent: `Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/${V}.0.0.0 Mobile Safari/537.36` },
  bureau: { viewport: { width: 1350, height: 940 }, userAgent: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/${V}.0.0.0 Safari/537.36` } };

async function mesure(u, vue) {
  const c = await nav.newContext(VUES[vue]), p = await c.newPage(), cdp = await c.newCDPSession(p); await cdp.send('Network.enable');
  const T = {}, H = {}, N = {}, hotes = new Set(); let err = null, code = null;
  cdp.on('Network.responseReceived', (e) => { T[e.requestId] = e.type; try { hotes.add(new URL(e.response.url).hostname); } catch {} });
  cdp.on('Network.loadingFinished', (e) => { const t = T[e.requestId]; if (!t) return; H[t] = (H[t] || 0) + e.encodedDataLength; N[t] = (N[t] || 0) + 1; });
  await p.coverage.startJSCoverage();
  try { code = (await p.goto(u, { waitUntil: 'load', timeout: 60000 }))?.status(); } catch (e) { err = String(e).slice(0, 120); }
  await p.waitForTimeout(5000);
  const cov = await p.coverage.stopJSCoverage(); let tot = 0, uti = 0;
  for (const s of cov) { const n = (s.source || '').length, a = new Uint8Array(n); for (const fn of s.functions) for (const r of fn.ranges) a.fill(r.count ? 1 : 0, r.startOffset, r.endOffset); tot += n; uti += a.reduce((x, y) => x + y, 0); }
  const d = await p.evaluate(() => { const haut = [...document.images].filter((i) => { const r = i.getBoundingClientRect(); return r.width * r.height > 20000 && r.top < innerHeight && r.bottom > 0 && r.left < innerWidth && r.right > 0; });
    return { noeuds: document.querySelectorAll('*').length, img: document.images.length, lazy: document.querySelectorAll('img[loading=lazy]').length, hautImg: haut.length, hautLazy: haut.filter((i) => i.loading === 'lazy').length, titre: document.title.slice(0, 40) }; });
  await c.close();
  return { u, vue, err, code, octets: H, nombre: N, hotes: [...hotes].sort(), jsUtilisePct: tot ? Math.round(100 * uti / tot) : null, ...d };
}
const refus = []; const exige = (ok, quoi) => { if (!ok) refus.push(quoi); console.log(ok ? 'témoin ok' : 'TÉMOIN EN ÉCHEC', ':', quoi); };

// Témoin de l'instrument : 200 000 octets de JavaScript dont une moitié jamais exécutée, 80 000 octets d'image en lazy dans le premier écran.
const moitie = (debut, fin) => debut + '/*' + 'x'.repeat(100000 - debut.length - fin.length - 4) + '*/' + fin;
const JS = moitie('window.a=1;', '') + moitie('function jamais(){', '}');
const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="teal"/>'; const SVG = svg + '<!--' + 'x'.repeat(80000 - svg.length - 13) + '--></svg>';
const srv = http.createServer((q, r) => { const [t, b] = q.url === '/t.js' ? ['text/javascript', JS] : q.url === '/t.svg' ? ['image/svg+xml', SVG] : ['text/html', '<!doctype html><title>t</title><script src="/t.js"></script><img src="/t.svg" loading="lazy" width="400" height="300">']; r.writeHead(200, { 'content-type': t }); r.end(b); });
await new Promise((ok) => srv.listen(0, '127.0.0.1', ok)); const temoins = [];
for (const vue of Object.keys(VUES)) { const t = await mesure(`http://127.0.0.1:${srv.address().port}/`, vue), s = t.octets.Script || 0, i = t.octets.Image || 0; temoins.push({ vue, script: s, image: i, jsUtilisePct: t.jsUtilisePct, hautLazy: t.hautLazy, hautImg: t.hautImg });
  exige(JS.length === 200000 && s >= 200000 && s < 201000, `${vue}, 200 000 octets de JavaScript servis, ${s} comptés`); exige(SVG.length === 80000 && i >= 80000 && i < 81000, `${vue}, 80 000 octets d'image servis, ${i} comptés`);
  exige(t.jsUtilisePct >= 49 && t.jsUtilisePct <= 51, `${vue}, moitié du JavaScript exécutée, ${t.jsUtilisePct} % relevés`); exige(t.hautLazy === 1 && t.hautImg === 1, `${vue}, une image en lazy au premier écran, ${t.hautLazy} sur ${t.hautImg}`); }
srv.close();

const R = [];
if (!refus.length) for (const u of M[F]) for (const vue of Object.keys(VUES)) { const r = { f: F, ...await mesure(u, vue) }; R.push(r);
  exige(!r.err && r.code === 200 && r.octets.Script > 0 && r.hotes.some((h) => h === HOTE || h.endsWith('.' + HOTE)), `${F}, ${vue}, ${u} : HTTP ${r.code}, ${HOTE} ${r.hotes.some((h) => h.endsWith(HOTE)) ? 'présent' : 'absent'}, ${Math.round((r.octets.Script || 0) / 1000)} Ko de JavaScript${r.err ? ', ' + r.err : ''}`); }
const version = nav.version(); await nav.close();
if (refus.length) { console.error(`${refus.length} témoin(s) en échec : série refusée`); process.exit(1); }
fs.writeFileSync(`brut/serie-${F}.json`, JSON.stringify({ date: new Date().toISOString().slice(0, 10), chromium: version, temoins, R }, null, 1));
