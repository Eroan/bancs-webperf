// Série D : audits selon la réponse du serveur, trois versions. SORTIE, CHROME_PATH lus dans l'environnement.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { demarrer, MARQUEUR } from './serveur.mjs';
const SORTIE = process.env.SORTIE; if (!SORTIE || !process.env.CHROME_PATH) throw new Error('SORTIE et CHROME_PATH requis');
const VERSIONS = ['136', '137', '138'];
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'banc-lh138-audits-'));
function lancer(args) {
  return new Promise(ok => {
    const p = spawn(process.execPath, args, { stdio: ['ignore', 'ignore', 'pipe'] });
    let err = ''; p.stderr.on('data', d => err += d); p.on('close', c => ok({ code: c, err: err.slice(-400) }));
  });
}
const LLMS_OK = '# Banc\n\n> Résumé du site de banc pour les modèles de langage.\n\n## Pages\n\n- [Accueil](https://exemple.com/): page d\'accueil du site\n';
const DEFI = '<!DOCTYPE html><html><head><title>Just a moment...</title></head><body><p>Checking your browser</p></body></html>';
const ROBOTS = l => `User-agent: *\nAllow: /\n${l}\n`;
const CAS = [
  { id: 'llms markdown text/markdown', audit: 'llms-txt', servir: { '/llms.txt': { type: 'text/markdown; charset=utf-8', corps: LLMS_OK } } },
  { id: 'llms page HTML de défi en 200', audit: 'llms-txt', servir: { '/llms.txt': { type: 'text/html; charset=utf-8', corps: DEFI } } },
  { id: 'llms markdown en text/html', audit: 'llms-txt', servir: { '/llms.txt': { type: 'text/html; charset=utf-8', corps: LLMS_OK } } },
  { id: 'llms markdown en text/html, commentaire en tête', audit: 'llms-txt', servir: { '/llms.txt': { type: 'text/html; charset=utf-8', corps: '<!-- généré -->\n' + LLMS_OK } } },
  { id: 'robots Agentmap', audit: 'robots-txt', servir: { '/robots.txt': { type: 'text/plain', corps: ROBOTS('Agentmap: https://exemple.com/.well-known/ard.json') } } },
  { id: 'robots Schemamap', audit: 'robots-txt', servir: { '/robots.txt': { type: 'text/plain', corps: ROBOTS('Schemamap: https://exemple.com/schemamap.xml') } } },
  { id: 'robots témoin directive inconnue', audit: 'robots-txt', servir: { '/robots.txt': { type: 'text/plain', corps: ROBOTS('Directive-inventee: x') } } },
  { id: 'extra-headers Cookie et Authorization', audit: 'viewport', entetes: { Cookie: 'apercu=jeton-fictif-3f9c', Authorization: 'Bearer jeton-fictif-7a1d' } },
  { id: 'deux iframes au même titre', categorie: 'accessibility', page: 'iframes-meme-titre', audit: 'frame-title-unique' },
];
const resultats = [];
for (const c of CAS) for (const v of VERSIONS) {
  const journal = []; const { s, port } = await demarrer(c.servir || {}, journal);
  if (await (await fetch(`http://127.0.0.1:${port}/__banc`)).text() !== MARQUEUR) throw new Error('serveur du banc absent');
  const base = path.join(temp, 'r'); const args = [`node_modules/lh${v}/cli/index.js`, `http://127.0.0.1:${port}/${c.page || 'texte-preload'}`,
    '--output=json', '--output=html', `--output-path=${base}`, '--quiet', '--chrome-flags=--headless=new'];
  args.push(c.categorie ? `--only-categories=${c.categorie}` : `--only-audits=${c.audit}`);
  if (c.entetes) { const f = path.join(temp, 'entetes.json'); fs.writeFileSync(f, JSON.stringify(c.entetes)); args.push(`--extra-headers=${f}`); }
  const { code, err } = await lancer(args); s.close();
  const r = { cas: c.id, version: v, code };
  if (code === 0) {
    const lhr = JSON.parse(fs.readFileSync(`${base}.report.json`, 'utf8')); const a = lhr.audits[c.audit];
    Object.assign(r, { lhv: lhr.lighthouseVersion, chrome: lhr.environment.hostUserAgent.match(/Chrome\/([\d.]+)/)[1], present: !!a,
      score: a ? a.score : null, mode: a ? a.scoreDisplayMode : null, explication: a?.explanation || '', titre: a?.title || '',
      erreurs: (a?.details?.items || []).map(x => x.message || x.line || x.content || '').filter(Boolean).slice(0, 5).map(String),
      elements: a?.details?.items?.length ?? null });
    if (c.entetes) {
      const html = fs.readFileSync(`${base}.report.html`, 'utf8');
      Object.assign(r, { configExtraHeaders: lhr.configSettings.extraHeaders,
        valeursDansJson: Object.values(c.entetes).filter(x => JSON.stringify(lhr).includes(x)).length,
        valeursDansHtml: Object.values(c.entetes).filter(x => html.includes(x)).length,
        cookieRecuParLeServeur: journal.some(j => j.url === '/texte-preload' && j.cookie === c.entetes.Cookie),
        authorizationRecue: journal.some(j => j.url === '/texte-preload' && j.authorization === c.entetes.Authorization) });
    }
  } else r.erreur = err;
  resultats.push(r); console.log(`${c.id} ${v} ${r.score ?? r.code}`);
}
fs.writeFileSync(path.join(SORTIE, 'audits.json'), JSON.stringify(resultats, null, 1));
fs.rmSync(temp, { recursive: true, force: true }); console.log('FIN');
