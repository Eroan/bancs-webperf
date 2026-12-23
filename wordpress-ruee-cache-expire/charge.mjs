// charge.mjs <hôte> <mode> <clients> <secondes> : boucle fermée, 100 ms entre deux demandes d'un client
import http from 'node:http'; const [, , h, m, n, s] = process.argv; const ag = new http.Agent({ keepAlive: false }); const fin = Date.now() + s * 1000; const L = [];
const un = (mode) => new Promise((ok) => { const a = performance.now(); http.get({ host: h, path: '/?m=' + mode, agent: ag, timeout: 60000 }, (r) => { let c = ''; r.on('data', (d) => c += d); r.on('end', () => ok([performance.now() - a, r.statusCode, +c])); }).on('error', () => ok([performance.now() - a, 0, -1])); });
if (m !== 'froid') await un(m === 'tache' ? 'rafraichir' : m); const t = m === 'tache' ? setInterval(() => un('rafraichir'), 3000) : 0;
await Promise.all(Array.from({ length: +n }, async (_, i) => { await new Promise((r) => setTimeout(r, i * 7)); while (Date.now() < fin) { L.push(await un(m)); await new Promise((r) => setTimeout(r, 100)); } })); clearInterval(t);
console.log(JSON.stringify({ m, L }));
