// Tailles (questions 1 à 3) et durées (question 4) de compression du HTML avec et sans dictionnaire.
// Usage : node compresser.mjs tailles   → brut/tailles.tsv
//         node compresser.mjs durees    → brut/durees-<horodatage>.tsv (à lancer après garde_repos)
import { createHash, randomBytes } from 'node:crypto';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import zlib from 'node:zlib';

const C = zlib.constants;
const DIR = new URL('./corpus/', import.meta.url);
const lignes = readFileSync(new URL('./brut/corpus.tsv', import.meta.url), 'utf8').trim().split('\n').slice(1).map((l) => l.split('\t'));
const corpus = lignes.map(([fichier, site, role, url, finale]) => ({ fichier, site, role, url, finale, octets: readFileSync(new URL(fichier, DIR)) }));
const sites = [...new Set(corpus.map((p) => p.site))];

// ---- dictionnaires ----
function commun(pages, seuil) {
  const vus = new Map(); const ordre = [];
  for (const p of pages) {
    for (const l of new Set(p.octets.toString('utf8').split('\n'))) {
      if (!vus.has(l)) { vus.set(l, 0); ordre.push(l); }
      vus.set(l, vus.get(l) + 1);
    }
  }
  return Buffer.from(ordre.filter((l) => vus.get(l) >= seuil && l.trim() !== '').join('\n'), 'utf8');
}
function graine(n) { // octets pseudo-aléatoires reproductibles (SHA-256 en chaîne, graine fixe)
  const out = []; let h = Buffer.from('banc-dictionnaire-compression-html');
  let total = 0; while (total < n) { h = createHash('sha256').update(h).digest(); out.push(h); total += h.length; }
  return Buffer.concat(out).subarray(0, n);
}
export function dictionnaires(site) {
  const p = corpus.filter((x) => x.site === site);
  const ent = p.filter((x) => x.role === 'entrainement');
  const d = {
    article: ent[ent.length - 1].octets,
    commun: commun(ent, 3),
    accueil: p.find((x) => x.role === 'accueil').octets,
  };
  for (const r of ['accueil-1m', 'accueil-6m']) { const x = p.find((y) => y.role === r); if (x) d[r] = x.octets; }
  d.aleatoire = graine(d.article.length);
  return d;
}

// ---- compresseurs ----
const br = (q) => (buf, dict) => zlib.brotliCompressSync(buf, { params: { [C.BROTLI_PARAM_MODE]: C.BROTLI_MODE_TEXT, [C.BROTLI_PARAM_QUALITY]: q, [C.BROTLI_PARAM_SIZE_HINT]: buf.length }, ...(dict ? { dictionary: dict } : {}) });
const zs = (l) => (buf, dict) => zlib.zstdCompressSync(buf, { params: { [C.ZSTD_c_compressionLevel]: l }, ...(dict ? { dictionary: dict } : {}) });
const dbr = (buf, dict) => zlib.brotliDecompressSync(buf, dict ? { dictionary: dict } : {});
const dzs = (buf, dict) => zlib.zstdDecompressSync(buf, dict ? { dictionary: dict } : {});
const SANS = { 'br5': [br(5), dbr, 0], 'br11': [br(11), dbr, 0], 'zstd3': [zs(3), dzs, 0] };
const AVEC = { 'dcb5': [br(5), dbr, 36], 'dcb3': [br(3), dbr, 36], 'dcz3': [zs(3), dzs, 40] };

function tailles() {
  const out = [['site', 'page', 'variante', 'dictionnaire', 'taille_dict', 'octets', 'brut'].join('\t')];
  let attendu = 0, obtenu = 0, allerRetourKo = 0;
  for (const site of sites) {
    const dicts = dictionnaires(site);
    for (const p of corpus.filter((x) => x.site === site && x.role === 'test')) {
      for (const [v, [f, d]] of Object.entries(SANS)) {
        attendu++; const z = f(p.octets); if (!d(z).equals(p.octets)) allerRetourKo++;
        out.push([site, p.fichier, v, '-', 0, z.length, p.octets.length].join('\t')); obtenu++;
      }
      for (const [nom, dict] of [...Object.entries(dicts), ['soi-meme', p.octets]]) {
        for (const [v, [f, d, entete]] of Object.entries(AVEC)) {
          attendu++; const z = f(p.octets, dict); if (!d(z, dict).equals(p.octets)) allerRetourKo++;
          out.push([site, p.fichier, v, nom, dict.length, z.length + entete, p.octets.length].join('\t')); obtenu++;
        }
      }
    }
  }
  writeFileSync(new URL('./brut/tailles.tsv', import.meta.url), out.join('\n') + '\n');
  console.log(`tailles : ${obtenu}/${attendu} mesures, allers-retours en échec : ${allerRetourKo}`);
  if (allerRetourKo || obtenu !== attendu) process.exit(1);
}

function durees() {
  const REP = 15;
  const med = (a) => { const s = [...a].sort((x, y) => x - y); return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2; };
  const chrono = (f) => { const t = []; for (let i = 0; i < REP; i++) { const t0 = process.hrtime.bigint(); f(); t.push(Number(process.hrtime.bigint() - t0)); } return med(t); };
  const out = [['site', 'page', 'mesure', 'dictionnaire', 'mediane_ns'].join('\t')];
  for (const site of sites) {
    const dicts = dictionnaires(site);
    for (const p of corpus.filter((x) => x.site === site && x.role === 'test')) {
      // échauffement non enregistré
      br(5)(p.octets); br(5)(p.octets, dicts.commun);
      const plan = [
        ['br5', '-', () => br(5)(p.octets)], ['br5-bis', '-', () => br(5)(p.octets)],
        ['br3', '-', () => br(3)(p.octets)], ['zstd3', '-', () => zs(3)(p.octets)],
      ];
      for (const n of ['article', 'commun']) {
        plan.push(['dcb5', n, () => br(5)(p.octets, dicts[n])], ['dcb3', n, () => br(3)(p.octets, dicts[n])], ['dcz3', n, () => zs(3)(p.octets, dicts[n])]);
      }
      for (const [m, n, f] of plan) out.push([site, p.fichier, m, n, chrono(f)].join('\t'));
    }
  }
  const nom = `./brut/durees-rep${REP}-${new Date().toISOString().replace(/[:.]/g, '-')}.tsv`;
  writeFileSync(new URL(nom, import.meta.url), out.join('\n') + '\n');
  console.log(`durées : ${out.length - 1} mesures → ${nom}`);
}

function qualites() { // effet du dictionnaire selon la qualité Brotli et le niveau Zstandard (dictionnaire `commun`)
  const out = [['site', 'page', 'algo', 'niveau', 'sans', 'avec'].join('\t')];
  for (const site of sites) {
    const d = dictionnaires(site).commun;
    for (const p of corpus.filter((x) => x.site === site && x.role === 'test')) {
      for (let q = 0; q <= 11; q++) out.push([site, p.fichier, 'brotli', q, br(q)(p.octets).length, br(q)(p.octets, d).length + 36].join('\t'));
      for (const l of [1, 3, 6, 9, 19]) out.push([site, p.fichier, 'zstd', l, zs(l)(p.octets).length, zs(l)(p.octets, d).length + 40].join('\t'));
    }
  }
  writeFileSync(new URL('./brut/qualites.tsv', import.meta.url), out.join('\n') + '\n');
  console.log(`qualités : ${out.length - 1} mesures (Node ${process.versions.node}, brotli ${process.versions.brotli}, zstd ${process.versions.zstd})`);
}

const principal = process.argv[1] && new URL(import.meta.url).pathname === (await import('node:fs')).realpathSync(process.argv[1]);
const cmd = principal ? process.argv[2] : undefined;
if (cmd) writeFileSync(new URL('./brut/versions.txt', import.meta.url), `node ${process.versions.node}\nbrotli ${process.versions.brotli}\nzstd ${process.versions.zstd}\n`);
if (cmd === 'tailles') tailles();
else if (cmd === 'durees') durees();
else if (cmd === 'qualites') qualites();
else if (cmd !== undefined) { console.log('usage : node compresser.mjs tailles|durees|qualites'); process.exit(2); }
