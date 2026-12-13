// Banc : une page lance un XHR synchrone vers une API de 300 ms, un fetch de 1,2 s, un 404, un fetch annulé, une
// erreur réseau, trois GET identiques et un fetch dont le corps n'est jamais lu. Relevés : problèmes (Audits.issueAdded), console et journal du navigateur,
// Resource Timing, Long Animation Frames, puis l'extrait de console de la fiche du wiki.
import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const PAGE = `<!doctype html><meta charset="utf-8"><title>banc xhr</title><script>
window.__loaf = [];
new PerformanceObserver((l) => window.__loaf.push(...l.getEntries())).observe({ type: 'long-animation-frame', buffered: true });
addEventListener('load', () => setTimeout(async function appels() {
  const x = new XMLHttpRequest(); x.open('GET', '/api/lente?ms=300', false); x.send();           // synchrone
  const lente = fetch('/api/lente?ms=1200');
  const absente = fetch('/api/absente').catch(() => {});
  const c = new AbortController(); const annulee = fetch('/api/lente?ms=2000', { signal: c.signal }).catch(() => {}); setTimeout(() => c.abort(), 100);
  const reseau = fetch('http://127.0.0.1:9/ferme').catch(() => {});
  for (let i = 0; i < 3; i++) await (await fetch('/api/repetee')).text();          // corps lu, comme le fait un code réel
  await fetch('/api/non-lue');                                                       // réponse no-store dont le corps n'est jamais lu
  await Promise.all([lente, absente, annulee, reseau]);
  window.__fini = true;
}, 0));
</script>`;
const serveur = createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/') { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return res.end(PAGE); }
  if (u.pathname === '/favicon.ico') { res.writeHead(204); return res.end(); }   // sans quoi un 404 de favicon se mêle à la console
  if (u.pathname === '/api/lente') return setTimeout(() => { res.writeHead(200, { 'Content-Type': 'application/json' }); res.end('{}'); }, +u.searchParams.get('ms'));
  if (u.pathname === '/api/repetee' || u.pathname === '/api/non-lue') { res.writeHead(200, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); return res.end('{}'); }
  res.writeHead(404, { 'Content-Type': 'application/json' }); res.end('{}');
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const O = `http://127.0.0.1:${serveur.address().port}`;
const navigateur = await chromium.launch({ channel: 'chrome', headless: true });
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', chrome: navigateur.version(), mesures: [] };
for (let passage = 1; passage <= PASSAGES; passage++) {
  const contexte = await navigateur.newContext();
  const page = await contexte.newPage();
  const cdp = await contexte.newCDPSession(page);
  const problemes = [], console_ = [], journal = [];
  cdp.on('Audits.issueAdded', (e) => problemes.push({ code: e.issue.code, type: e.issue.details?.deprecationIssueDetails?.type || null }));
  cdp.on('Log.entryAdded', (e) => journal.push({ source: e.entry.source, niveau: e.entry.level, texte: e.entry.text.replace(O, '').slice(0, 160) }));
  page.on('console', (m) => console_.push({ type: m.type(), texte: m.text().replace(O, '').slice(0, 160) }));
  await cdp.send('Audits.enable'); await cdp.send('Log.enable');
  await page.goto(`${O}/`, { waitUntil: 'load' });
  await page.waitForFunction(() => window.__fini === true, null, { timeout: 15000 });
  await page.waitForTimeout(500);
  const r = await page.evaluate(() => {
    const api = performance.getEntriesByType('resource').filter((e) => ['fetch', 'xmlhttprequest'].includes(e.initiatorType));
    const n = {}; api.forEach((e) => n[e.name] = (n[e.name] || 0) + 1);
    const trame = window.__loaf.find((f) => f.scripts.some((s) => s.pauseDuration > 0));
    return { ressources: api.map((e) => ({ url: e.name.replace(location.origin, ''), type: e.initiatorType, statut: e.responseStatus, plusDUneSeconde: e.duration > 1000 })),
      repetes: Object.entries(n).filter(([, c]) => c >= 3).map(([u, c]) => `${u.replace(location.origin, '')} × ${c}`),
      pauseDuration: trame ? 'non nul dans un script de la trame' : 'aucune trame avec pauseDuration non nul' };
  });
  resultats.mesures.push({ passage, problemes, console: console_, journal, ...r });
  await contexte.close();
}
await navigateur.close(); serveur.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; Chrome ${resultats.chrome}`);
