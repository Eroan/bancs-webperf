// Fenêtre ouverte puis retirée 50 fois : nœuds, écouteurs et tas après ramasse-miettes forcé (protocole DevTools).
import { chromium } from 'playwright'; import { writeFileSync, readFileSync } from 'node:fs';
const P = 5, FOIS = 50, n = await chromium.launch({ channel: 'chrome' }), R = { date: new Date().toISOString(), version: n.version(), passages: P, fois: FOIS, mesures: [] };
const PAGE = `<title>banc-fuite</title><body><script>
const replacer = (d) => d.offsetWidth, actualiser = (d) => d.isConnected;
${readFileSync('extrait.js', 'utf8')}
const creer = () => { const d = document.createElement('div'); d.innerHTML = '<p>ligne</p>'.repeat(100); document.body.append(d); return d; };
const V = {
  'ecouteur-oublie': () => { const d = creer(); addEventListener('resize', () => d.offsetWidth); return () => d.remove(); },
  'minuteur-oublie': () => { const d = creer(); setInterval(() => d.isConnected, 1000); return () => d.remove(); },
  'ecouteur-sur-le-noeud': () => { const d = creer(); d.addEventListener('click', () => d.offsetWidth); return () => d.remove(); },
  'abort-controller': () => { const d = creer(), c = new AbortController(); addEventListener('resize', () => d.offsetWidth, { signal: c.signal }); return () => { c.abort(); d.remove(); }; },
  'correctif-publie': () => ouvrirFenetre(creer()),
};
window.jouer = (v, n) => { for (let i = 0; i < n; i++) V[v]()(); };
</script>`;
for (let p = 0; p < P; p++) for (const v of ['ecouteur-oublie', 'minuteur-oublie', 'ecouteur-sur-le-noeud', 'abort-controller', 'correctif-publie']) {
  const c = await n.newContext(), g = await c.newPage(); await g.setContent(PAGE); const k = await c.newCDPSession(g); await k.send('Performance.enable');
  const lire = async () => { for (let i = 0; i < 3; i++) await k.send('HeapProfiler.collectGarbage'); const m = Object.fromEntries((await k.send('Performance.getMetrics')).metrics.map((x) => [x.name, x.value])); return { noeuds: m.Nodes, ecouteurs: m.JSEventListeners, tas: m.JSHeapUsedSize }; };
  await g.evaluate((v) => jouer(v, 1), v); const a = await lire(); await g.evaluate(([v, f]) => jouer(v, f), [v, FOIS]); const b = await lire();
  const dom = await g.evaluate(() => document.querySelectorAll('*').length); R.mesures.push({ p, v, noeuds: b.noeuds - a.noeuds, ecouteurs: b.ecouteurs - a.ecouteurs, tas: Math.round((b.tas - a.tas) / 1024), dom }); await c.close(); }
await n.close(); writeFileSync('brut/serie.json', JSON.stringify(R)); console.log(R.mesures.length);
