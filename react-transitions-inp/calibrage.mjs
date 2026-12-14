// Calibrage du bridage processeur, méthode de composant-interactif-frameworks/calibrage.mjs : indice de
// Lighthouse (computeBenchmarkIndex, Lighthouse 13.5.0) calculé DANS la page sous Emulation.setCPUThrottlingRate.
// Différence : Chrome SANS FENÊTRE par CDP brut (cdp.mjs), le mode de la série.
// Usage : SORTIE=<dossier> CIBLES=460 node calibrage.mjs [taux…]
//   imprime « BI_X1 <indice> » et, par cible, « TAUX <cible> <taux> (indice <n>) » ; écrit <SORTIE>/calibrage.json
import fs from 'node:fs';
import { lancer } from './cdp.mjs';

const TAUX = process.argv.slice(2).map(Number).filter(Boolean);
const LISTE = TAUX.length ? TAUX : [1, 4, 6, 7, 8, 9, 10, 12];
const REPET = 3;

function computeBenchmarkIndex() {   // copie de lighthouse/core/lib/page-functions.js (13.5.0)
  function benchmarkIndexGC() {
    const start = Date.now(); let iterations = 0;
    while (Date.now() - start < 500) {
      let s = ''; for (let j = 0; j < 10000; j++) s += 'a';
      if (s.length === 1) throw new Error('never'); iterations++;
    }
    return Math.round(iterations / 10 / ((Date.now() - start) / 1000));
  }
  function benchmarkIndexNoGC() {
    const arrA = [], arrB = []; for (let i = 0; i < 100000; i++) arrA[i] = arrB[i] = i;
    const start = Date.now(); let iterations = 0;
    while (iterations % 10 !== 0 || Date.now() - start < 500) {
      const src = iterations % 2 === 0 ? arrA : arrB, tgt = iterations % 2 === 0 ? arrB : arrA;
      for (let j = 0; j < src.length; j++) tgt[j] = src[j]; iterations++;
    }
    return Math.round(iterations / 10 / ((Date.now() - start) / 1000));
  }
  return (benchmarkIndexGC() + benchmarkIndexNoGC()) / 2;
}

const nav = await lancer();
const res = [];
for (let r = 0; r < REPET; r++) {
  for (const taux of LISTE) {
    const p = await nav.nouvellePage();
    await p.envoyer('Emulation.setCPUThrottlingRate', { rate: taux });
    const bi = await p.evaluer(`(${computeBenchmarkIndex.toString()})()`);
    res.push({ taux, repet: r + 1, bi });
    console.log(`x${taux}  BI ${bi}`);
    await p.fermer();
  }
}
await nav.fermer();
const SORTIE = process.env.SORTIE || 'brut';
fs.writeFileSync(`${SORTIE}/calibrage.json`, JSON.stringify({ chrome: nav.version, sansFenetre: true, date: new Date().toISOString(), res }, null, 1));
const med = (t) => { const v = res.filter((x) => x.taux === t).map((x) => x.bi).sort((a, b) => a - b); return v[Math.floor(v.length / 2)]; };
for (const taux of LISTE) {
  const v = res.filter((x) => x.taux === taux).map((x) => x.bi).sort((a, b) => a - b);
  console.log(`x${String(taux).padEnd(3)} médiane ${v[Math.floor(v.length / 2)]} [${v[0]}, ${v.at(-1)}]`);
}
console.log(`CHROME ${nav.version}`);
console.log(`BI_X1 ${med(1)}`);
for (const c of (process.env.CIBLES || '').split(',').map(Number).filter(Boolean)) {
  const t = LISTE.reduce((best, x) => (Math.abs(Math.log(med(x) / c)) < Math.abs(Math.log(med(best) / c)) ? x : best), LISTE[0]);
  console.log(`TAUX ${c} ${t} (indice ${med(t)})`);
}
