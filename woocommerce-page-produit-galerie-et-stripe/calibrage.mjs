// Taux de bridage du processeur : indice de Lighthouse (computeBenchmarkIndex, Lighthouse 13.5.0) calculé DANS la page, comme
// composant-interactif-frameworks/calibrage.mjs. Retient le taux dont l'indice médian est le plus proche de 460. Écrit brut/calibrage.json.
import { writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';
const CIBLE = 460, TAUX = [1, 4, 6, 7, 8, 9, 10, 12];
function computeBenchmarkIndex() {
  function gc() { const d = Date.now(); let n = 0; while (Date.now() - d < 500) { let s = ''; for (let j = 0; j < 10000; j++) s += 'a'; if (s.length === 1) throw new Error('jamais'); n++; } return Math.round(n / 10 / ((Date.now() - d) / 1000)); }
  function sans() { const A = [], B = []; for (let i = 0; i < 100000; i++) A[i] = B[i] = i; const d = Date.now(); let n = 0; while (n % 10 !== 0 || Date.now() - d < 500) { const s = n % 2 === 0 ? A : B, c = n % 2 === 0 ? B : A; for (let j = 0; j < s.length; j++) c[j] = s[j]; n++; } return Math.round(n / 10 / ((Date.now() - d) / 1000)); }
  return (gc() + sans()) / 2;
}
const nav = await lancer('vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell');
const res = [];
for (let r = 0; r < 3; r++) for (const taux of TAUX) {
  const o = await nav.onglet();
  await o.s('Emulation.setCPUThrottlingRate', { rate: taux });
  res.push({ taux, indice: (await o.console(`(${computeBenchmarkIndex})()`)).result.value });
  await o.fermer();
}
await nav.fermer();
const med = t => res.filter(x => x.taux === t).map(x => x.indice).sort((a, b) => a - b)[1];
const taux = TAUX.reduce((m, t) => Math.abs(Math.log(med(t) / CIBLE)) < Math.abs(Math.log(med(m) / CIBLE)) ? t : m);
if (!(med(1) > med(12) * 3)) { console.error(`TÉMOIN EN ÉCHEC : bridage sans effet (indice ${med(1)} à ×1, ${med(12)} à ×12)`); process.exit(4); }
writeFileSync('brut/calibrage.json', JSON.stringify({ date: new Date().toISOString(), navigateur: nav.version, cible: CIBLE, taux, indice: med(taux), indice_x1: med(1), res }, null, 1));
console.log(`taux ×${taux}, indice ${med(taux)} ; sans bridage ${med(1)}`);
