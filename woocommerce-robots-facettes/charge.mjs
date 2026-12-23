// charge.mjs <tours> <secondes> : N robots en boucle sur des combinaisons de filtres jamais demandées, un visiteur toutes les 250 ms ; ordre des cas tiré au sort
import http from 'node:http';
const [, , T, D] = process.argv; const dort = (ms) => new Promise((r) => setTimeout(r, ms)); const al = (n) => Math.floor(Math.random() * n);
const ag = new http.Agent({ keepAlive: true, maxSockets: 200 });
const get = (port, path, headers) => new Promise((ok) => { const t = performance.now(); const q = http.get({ host: 'wcrobot-nginx', port, path, agent: ag, headers }, (r) => { let n = 0, s = ''; r.on('data', (d) => { n += d.length; if (n < 400000) s += d; }); r.on('end', () => ok({ ms: performance.now() - t, code: r.statusCode, cache: r.headers['x-cache'] ?? '', juste: /<\/html>/.test(s), corps: s })); }); q.on('error', () => ok({ ms: performance.now() - t, code: 0, cache: '', juste: false })); });
const facette = () => `/?post_type=product&filter_couleur=couleur-${al(12)},couleur-${al(12)}&query_type_couleur=or&filter_matiere=matiere-${al(8)}&query_type_matiere=or&min_price=${al(150)}&max_price=${200 + al(150)}`;
const acc = await get(8080, '/?post_type=product', {}); const lien = acc.corps.match(/href="http:\/\/banc(\/\?product=[^"]+)"/)?.[1]; if (!lien) { console.error('page de catalogue', acc.code, acc.corps.slice(0, 600), [...acc.corps.matchAll(/href="([^"]+)"/g)].slice(20, 40).map((m) => m[1]).join(' ')); process.exit(1); }
const PAGES = [['page en cache', '/', {}], ['fiche produit, panier rempli', lien, { Cookie: 'woocommerce_items_in_cart=1' }], ['page filtrée', null, {}]];
const CAS = [['aucun robot', 8080, 0], ['5 robots', 8080, 5], ['20 robots', 8080, 20], ['50 robots', 8080, 50], ['50 robots, limite sur les robots déclarés', 8081, 50], ['50 robots, limite sur toutes les pages filtrées', 8082, 50], ['50 robots, processus PHP à part pour les pages filtrées', 8083, 50]];
for (let i = 0; i < 12; i++) for (const [, u, h] of PAGES) await get(8080, u ?? facette(), h);
for (let t = 0; t < +T; t++) for (const [cas, port, n] of CAS.toSorted(() => Math.random() - .5)) {
  let fini = false; const rob = []; const boucle = async () => { while (!fini) { const r = await get(port, facette(), { 'User-Agent': 'banc-crawler/1.0 (bot)' }); rob.push([r.ms, r.code]); if (r.code === 429) await dort(200); } };
  const R = Array.from({ length: n }, boucle); await dort(2000); const debut = rob.length; const V = [];
  for (let k = 0, t0 = performance.now(); k < +D * 4; k++) { const [nom, u, h] = PAGES[k % 3]; V.push(get(port, u ?? facette(), { ...h, 'User-Agent': 'Mozilla/5.0 (visiteur)' }).then((r) => console.log(JSON.stringify({ type: 'visiteur', cas, page: nom, ms: +r.ms.toFixed(1), code: r.code, cache: r.cache, juste: r.juste })))); await dort(Math.max(0, t0 + (k + 1) * 250 - performance.now())); }
  await Promise.all(V); const s = rob.slice(debut); fini = true; await Promise.all(R); console.log(JSON.stringify({ type: 'robots', cas, secondes: +D, reponses: s.filter((r) => r[1] === 200).length, refus: s.filter((r) => r[1] === 429).length, autres: s.filter((r) => ![200, 429].includes(r[1])).length })); await dort(1500); }
process.exit(0);
