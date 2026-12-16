// Récupère le corpus une fois dans corpus/ et écrit brut/corpus.tsv (rôle, URL, code, type, taille, empreinte).
// Usage : node recuperer.mjs            → télécharge ce qui manque, réécrit brut/corpus.tsv
//         node recuperer.mjs --verifier → contrôle corpus/ contre brut/corpus.tsv (sortie 1 sur écart)
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const DIR = new URL('./corpus/', import.meta.url);
const TSV = new URL('./brut/corpus.tsv', import.meta.url);
const UA = 'Mozilla/5.0 (banc-webperf; github.com/Eroan/bancs-webperf)';
const N = 30, N_ENTRAINEMENT = 5;
const sha = (b) => createHash('sha256').update(b).digest('hex');

const SITES = {
  wporg: {
    accueil: 'https://wordpress.org/news/',
    sitemaps: async () => {
      // wp-sitemap-posts-post-N.xml : URL datées /news/AAAA/MM/ ; on prend toutes les pages du sitemap
      const urls = [];
      for (let i = 1; i < 10; i++) {
        const r = await fetch(`https://wordpress.org/news/wp-sitemap-posts-post-${i}.xml`, { headers: { 'user-agent': UA } });
        if (r.status !== 200) break;
        const x = await r.text();
        for (const m of x.matchAll(/<loc>([^<]+)<\/loc>/g)) urls.push({ url: m[1], cle: m[1].match(/\/news\/(\d{4})\/(\d{2})\//)?.slice(1).join('-') ?? '' });
      }
      // ordre stable : date de l'URL puis position dans le sitemap
      return urls.map((u, i) => ({ ...u, i })).sort((a, b) => (a.cle === b.cle ? a.i - b.i : a.cle < b.cle ? -1 : 1));
    },
  },
  wpmarmite: {
    accueil: 'https://wpmarmite.com/',
    sitemaps: async () => {
      const r = await fetch('https://wpmarmite.com/post-sitemap.xml', { headers: { 'user-agent': UA } });
      const x = await r.text();
      const urls = [];
      for (const m of x.matchAll(/<url>\s*<loc>([^<]+)<\/loc>(?:[\s\S]*?<lastmod>([^<]+)<\/lastmod>)?/g)) urls.push({ url: m[1], cle: m[2] ?? '' });
      return urls.map((u, i) => ({ ...u, i })).sort((a, b) => (a.cle === b.cle ? a.i - b.i : a.cle < b.cle ? -1 : 1));
    },
  },
};

async function telecharger(url) {
  if (url.includes('web.archive.org')) {
    // fetch de Node reçoit 429 en continu de la Wayback Machine (constaté le 2026-12-16) quand curl reçoit 200 : curl ici
    const tmp = join(tmpdir(), `banc-dict-${process.pid}.html`);
    const w = execFileSync('curl', ['-sL', '--compressed', '--max-time', '60', '-A', UA, '-o', tmp, '-w', '%{http_code}\t%{content_type}\t%{url_effective}', url]).toString().split('\t');
    const corps = readFileSync(tmp); rmSync(tmp, { force: true });
    return { code: Number(w[0]), type: w[1], finale: w[2], corps };
  }
  let r;
  for (let essai = 0; essai < 4; essai++) { // la Wayback Machine répond 429 en rafale : attente croissante
    r = await fetch(url, { headers: { 'user-agent': UA, 'accept-encoding': 'gzip, br' }, redirect: 'follow' });
    if (r.status !== 429 || essai === 3) break;
    await r.arrayBuffer(); console.log(`429 sur ${url}, nouvel essai dans ${30 * (essai + 1)} s`);
    await new Promise((res) => setTimeout(res, 30000 * (essai + 1)));
  }
  const b = Buffer.from(await r.arrayBuffer());
  return { code: r.status, type: r.headers.get('content-type') ?? '', finale: r.url, corps: b };
}

if (process.argv.includes('--verifier')) {
  const lignes = readFileSync(TSV, 'utf8').trim().split('\n').slice(1).map((l) => l.split('\t'));
  let ecarts = 0;
  for (const [fichier, , , , , , , empreinte] of lignes) {
    const f = new URL(fichier, DIR);
    if (!existsSync(f)) { console.log(`ABSENT ${fichier}`); ecarts++; continue; }
    if (sha(readFileSync(f)) !== empreinte) { console.log(`EMPREINTE ${fichier}`); ecarts++; }
  }
  console.log(`corpus : ${lignes.length} fichiers contrôlés, ${ecarts} écart(s)`);
  process.exit(ecarts ? 1 : 0);
}

mkdirSync(DIR, { recursive: true });
mkdirSync(new URL('./brut/', import.meta.url), { recursive: true });
const sortie = [['fichier', 'site', 'role', 'url', 'url_finale', 'code', 'type', 'empreinte', 'taille'].join('\t')];
let refus = 0;
for (const [site, def] of Object.entries(SITES)) {
  const liste = await def.sitemaps();
  if (liste.length < N) { console.log(`${site} : sitemap trop court (${liste.length})`); process.exit(2); }
  const recents = liste.slice(-N); // du plus ancien au plus récent
  const plan = recents.map((u, k) => ({ url: u.url, role: k < N_ENTRAINEMENT ? 'entrainement' : 'test', nom: `${site}-${k < N_ENTRAINEMENT ? 'e' : 't'}${String(k).padStart(2, '0')}.html` }));
  plan.push({ url: def.accueil, role: 'accueil', nom: `${site}-accueil.html` });
  // captures Wayback (mode id_ : HTML d'origine) demandées à 1 et 6 mois du 2026-12-16
  for (const [role, date] of [['accueil-1m', '20261116'], ['accueil-6m', '20260616']]) {
    plan.push({ url: `https://web.archive.org/web/${date}000000id_/${def.accueil}`, role, nom: `${site}-${role}.html` });
  }
  for (const p of plan) {
    const f = new URL(p.nom, DIR);
    let code = '200', type = '', finale = p.url, corps;
    if (existsSync(f)) {
      corps = readFileSync(f);
      const ancien = existsSync(TSV) ? readFileSync(TSV, 'utf8').split('\n').find((l) => l.startsWith(p.nom + '\t')) : null;
      if (ancien) { const c = ancien.split('\t'); finale = c[4]; code = c[5]; type = c[6]; }
    } else {
      const r = await telecharger(p.url);
      ({ code, type, finale, corps } = { ...r, code: String(r.code) });
      if (code !== '200' || !/text\/html/.test(type) || corps.length < 1024) {
        console.log(`REFUS ${p.nom} ${code} ${type} ${corps.length} ${p.url}`); refus++; continue;
      }
      writeFileSync(f, corps);
      await new Promise((r) => setTimeout(r, p.url.includes('web.archive.org') ? 15000 : 1500)); // politesse ; Wayback : 429 en rafale
    }
    sortie.push([p.nom, site, p.role, p.url, finale, code, type, sha(corps), corps.length].join('\t'));
  }
}
writeFileSync(TSV, sortie.join('\n') + '\n');
console.log(`corpus : ${sortie.length - 1} fichiers, ${refus} refus`);
process.exit(refus ? 1 : 0);
