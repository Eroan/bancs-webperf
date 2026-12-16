// Question 5 : chaîne complète dans Chrome (dictionnaire annoncé, téléchargé, page suivante en dcb/dcz).
// Usage : node navigateur.mjs [cas…]   (sans argument : tous les cas) → brut/navigateur-<horodatage>.json
// Chrome installé par défaut ; CHROME_PATH pour un autre exécutable. Sans fenêtre, profil jetable par cas.
import { createHash } from 'node:crypto';
import { execFileSync, spawn } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { createServer } from 'node:https';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import zlib from 'node:zlib';
import { dictionnaires } from './compresser.mjs';

const C = zlib.constants;
const CHROME = process.env.CHROME_PATH ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const DIR = new URL('./corpus/', import.meta.url);
const PAGE_A = readFileSync(new URL('wporg-t05.html', DIR));
const PAGE_B = readFileSync(new URL('wporg-t06.html', DIR));
const titre = (b) => (b.toString('utf8').match(/<title>([^<]*)<\/title>/) ?? [])[1] ?? '';
const DICT = dictionnaires('wporg').commun;
const GRAND = Buffer.concat([DICT, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire, dictionnaires('wporg').aleatoire]).subarray(0, 1_100_000);
const sha = (b) => createHash('sha256').update(b).digest();
const br5 = (b, d) => zlib.brotliCompressSync(b, { params: { [C.BROTLI_PARAM_MODE]: C.BROTLI_MODE_TEXT, [C.BROTLI_PARAM_QUALITY]: 5 }, ...(d ? { dictionary: d } : {}) });
const zs3 = (b, d) => zlib.zstdCompressSync(b, { params: { [C.ZSTD_c_compressionLevel]: 3 }, ...(d ? { dictionary: d } : {}) });
const dcb = (b, d) => Buffer.concat([Buffer.from([0xff, 0x44, 0x43, 0x42]), sha(d), br5(b, d)]);
const dcz = (b, d) => Buffer.concat([Buffer.from([0x5e, 0x2a, 0x4d, 0x18, 0x20, 0x00, 0x00, 0x00]), sha(d), zs3(b, d)]);

const CAS = {
  'temoin-br': { dict: DICT, annonce: 'element', reponseB: 'br' },
  dcb: { dict: DICT, annonce: 'element', reponseB: 'dcb' },
  dcz: { dict: DICT, annonce: 'element', reponseB: 'dcz' },
  'en-tete-link': { dict: DICT, annonce: 'link', reponseB: 'dcb' },
  'grand-dict': { dict: GRAND, annonce: 'element', reponseB: 'dcb' },
  'sans-trame': { dict: DICT, annonce: 'element', reponseB: 'sans-trame' },
  'corps-vide': { dict: DICT, annonce: 'element', reponseB: 'corps-vide' },
};

// ---- certificat de banc (SAN localhost), admis par son SPKI ----
const tmp = mkdtempSync(join(tmpdir(), 'banc-dict-'));
execFileSync('openssl', ['req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes', '-days', '2',
  '-subj', '/CN=localhost', '-addext', 'subjectAltName=DNS:localhost', '-keyout', join(tmp, 'k.pem'), '-out', join(tmp, 'c.pem')], { stdio: 'ignore' });
const spki = execFileSync('sh', ['-c', `openssl x509 -in "${join(tmp, 'c.pem')}" -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | openssl base64`]).toString().trim();

// ---- serveur ----
let cas = null, journal = [];
const t0 = Date.now();
const serveur = createServer({ key: readFileSync(join(tmp, 'k.pem')), cert: readFileSync(join(tmp, 'c.pem')) }, (req, res) => {
  const h = req.headers;
  const entree = { t: Date.now() - t0, url: req.url, ae: h['accept-encoding'] ?? '', ad: h['available-dictionary'] ?? '', id: h['dictionary-id'] ?? '', dest: h['sec-fetch-dest'] ?? '' };
  journal.push(entree);
  const c = CAS[cas];
  if (req.url === '/__banc') { res.end('banc-dictionnaire'); return; }
  if (req.url === '/p/a/') {
    let html = PAGE_A.toString('utf8');
    const hd = { 'content-type': 'text/html; charset=UTF-8', 'content-encoding': 'br', 'cache-control': 'no-store' };
    if (c.annonce === 'element') html = html.replace('</head>', '<link rel="compression-dictionary" href="/dict.dat">\n</head>');
    else hd.link = '</dict.dat>; rel="compression-dictionary"';
    res.writeHead(200, hd); res.end(br5(Buffer.from(html, 'utf8'))); return;
  }
  if (req.url === '/dict.dat') {
    res.writeHead(200, { 'content-type': 'application/octet-stream', 'content-encoding': 'br', 'cache-control': 'max-age=2592000',
      'use-as-dictionary': 'match="/p/*", match-dest=("document"), id="banc"' });
    res.end(br5(c.dict)); return;
  }
  if (req.url === '/p/b/') {
    const attendue = `:${sha(c.dict).toString('base64')}:`;
    const hd = { 'content-type': 'text/html; charset=UTF-8', 'cache-control': 'no-store', vary: 'accept-encoding, available-dictionary' };
    let corps; let enc = 'br';
    const ok = entree.ad === attendue;
    if (c.reponseB === 'br' || !ok) corps = br5(PAGE_B);
    else if (c.reponseB === 'dcb') { enc = 'dcb'; corps = dcb(PAGE_B, c.dict); }
    else if (c.reponseB === 'dcz') { enc = 'dcz'; corps = dcz(PAGE_B, c.dict); }
    else if (c.reponseB === 'sans-trame') { enc = 'dcb'; corps = br5(PAGE_B, c.dict); }
    else if (c.reponseB === 'corps-vide') { enc = 'dcb'; corps = Buffer.alloc(0); }
    hd['content-encoding'] = enc;
    entree.envoi = { encodage: enc, octets: corps.length, empreinteReconnue: ok };
    res.writeHead(200, hd); res.end(corps); return;
  }
  res.writeHead(204); res.end();
});
await new Promise((r) => serveur.listen(0, 'localhost', r));
const PORT = serveur.address().port;
const O = `https://localhost:${PORT}`;

// ---- client CDP minimal ----
async function cdp(wsUrl) {
  const ws = new WebSocket(wsUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0; const att = new Map(); const ecouteurs = [];
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && att.has(d.id)) { att.get(d.id)(d); att.delete(d.id); } else ecouteurs.forEach((f) => f(d)); };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; att.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  return { send, on: (f) => ecouteurs.push(f), close: () => ws.close() };
}
const attendre = (pred, ms) => new Promise((r) => { const d = Date.now(); const t = setInterval(() => { if (pred() || Date.now() - d > ms) { clearInterval(t); r(pred()); } }, 50); });

async function unCas(nom) {
  cas = nom; journal = [];
  const profil = mkdtempSync(join(tmpdir(), 'banc-dict-profil-'));
  const chrome = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profil}`, `--ignore-certificate-errors-spki-list=${spki}`,
    '--use-mock-keychain', '--password-store=basic', '--no-first-run', '--no-default-browser-check', 'about:blank'], { stdio: 'ignore' });
  const r = { cas: nom };
  try {
    const fic = join(profil, 'DevToolsActivePort');
    if (!(await attendre(() => existsSync(fic) && readFileSync(fic, 'utf8').includes('\n'), 15000))) throw new Error('DevToolsActivePort absent');
    const port = readFileSync(fic, 'utf8').split('\n')[0];
    const liste = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
    const page = await cdp(liste.find((t) => t.type === 'page').webSocketDebuggerUrl);
    r.version = (await page.send('Browser.getVersion')).result.product;
    let charge = false; const echecs = [];
    page.on((d) => {
      if (d.method === 'Page.loadEventFired') charge = true;
      if (d.method === 'Network.loadingFailed') echecs.push({ type: d.params.type, erreur: d.params.errorText });
    });
    await page.send('Page.enable'); await page.send('Network.enable');
    const nav = async (url) => { charge = false; const n = await page.send('Page.navigate', { url }); await attendre(() => charge, 15000); return n.result?.errorText ?? ''; };
    const lireNav = async () => JSON.parse((await page.send('Runtime.evaluate', { expression:
      'JSON.stringify((e => e ? {contentEncoding: e.contentEncoding, encodedBodySize: e.encodedBodySize, decodedBodySize: e.decodedBodySize, transferSize: e.transferSize, load: Math.round(e.loadEventEnd)} : null)(performance.getEntriesByType("navigation")[0])) + "\\u0001" + document.title', returnByValue: true })).result.result.value.split('\u0001')[0] || 'null');
    const lireTitre = async () => (await page.send('Runtime.evaluate', { expression: 'document.title', returnByValue: true })).result.result.value;

    const tA = Date.now() - t0;
    r.erreurA = await nav(`${O}/p/a/`);
    r.navA = await lireNav(); r.titreA = await lireTitre(); r.chargeA = Date.now() - t0;
    r.dictDemande = await attendre(() => journal.some((e) => e.url === '/dict.dat'), 20000);
    const ed = journal.find((e) => e.url === '/dict.dat');
    r.requeteDict = ed ?? null;
    await new Promise((res) => setTimeout(res, 1500));
    // même horloge que la page : début de la requête du dictionnaire (Resource Timing) et fin de load de A
    const [dd, la] = (await page.send('Runtime.evaluate', { expression:
      '[Math.round(performance.getEntriesByName(location.origin + "/dict.dat")[0]?.startTime ?? -1), Math.round(performance.getEntriesByType("navigation")[0].loadEventEnd)]', returnByValue: true })).result.result.value;
    r.dictDebut = dd < 0 ? null : dd; r.loadA = la;
    echecs.length = 0;
    r.erreurB = await nav(`${O}/p/b/`);
    r.echecsB = [...echecs];
    r.navB = await lireNav(); r.titreB = await lireTitre();
    r.requeteB = journal.find((e) => e.url === '/p/b/') ?? null;
    r.titreAttenduB = titre(PAGE_B).replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n))).replace(/&amp;/g, '&');
    page.close();
  } catch (e) { r.erreurBanc = String(e); }
  chrome.kill('SIGKILL');
  await new Promise((res) => setTimeout(res, 500));
  rmSync(profil, { recursive: true, force: true });
  return r;
}

const choisis = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(CAS);
const marqueur = await (await fetch(`${O}/__banc`).catch(() => null))?.text?.().catch?.(() => '');
const PASSAGES = Number(process.env.PASSAGES ?? 3);
const res = { date: new Date().toISOString(), spki, port: PORT, passages: PASSAGES, dict: { taille: DICT.length, grand: GRAND.length }, cas: [] };
for (let passage = 1; passage <= PASSAGES; passage++) for (const n of choisis) {
  const r = await unCas(n); r.passage = passage; res.cas.push(r);
  r.dictApresLoadA = r.dictDebut == null ? null : r.dictDebut > r.loadA;
  console.log(`p${passage} ${n.padEnd(13)} ${r.version ?? ''} A=${r.navA?.contentEncoding ?? '?'} dict=${r.dictDemande ? 'demandé' : 'ABSENT'}${r.dictApresLoadA === null ? '' : r.dictApresLoadA ? ' après load' : ' AVANT load'} | B : AD=${r.requeteB?.ad ? 'oui' : 'non'} id=${r.requeteB?.id || '-'} AE="${r.requeteB?.ae ?? ''}" envoyé=${r.requeteB?.envoi?.encodage ?? '-'}/${r.requeteB?.envoi?.octets ?? '-'} contentEncoding=${r.navB?.contentEncoding ?? '-'} encoded=${r.navB?.encodedBodySize ?? '-'} decoded=${r.navB?.decodedBodySize ?? '-'} titre=${r.titreB === r.titreAttenduB ? 'B' : JSON.stringify(r.titreB)} erreurNav=${r.erreurB || '-'} échecs=${JSON.stringify(r.echecsB ?? [])}${r.erreurBanc ? ' ERREUR BANC ' + r.erreurBanc : ''}`);
}
const nom = `./brut/navigateur-${res.date.replace(/[:.]/g, '-')}.json`;
writeFileSync(new URL(nom, import.meta.url), JSON.stringify(res, null, 2) + '\n');
console.log(`→ ${nom}`);
serveur.close(); rmSync(tmp, { recursive: true, force: true });
