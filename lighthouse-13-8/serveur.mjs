// Pages locales du banc. HTTP/1.1, sans compression, port libre lu par l'appelant.
import http from 'node:http';
const MARQUEUR = 'banc-lighthouse-13-8';
const rempli = (n, c = 'x') => Buffer.alloc(n, c);
function bmp(w, h, graine = 0) { // image valide sans dépendance : BMP 24 bits, dégradé
  const ligne = (w * 3 + 3) & ~3, taille = 54 + ligne * h, b = Buffer.alloc(taille);
  b.write('BM'); b.writeUInt32LE(taille, 2); b.writeUInt32LE(54, 10); b.writeUInt32LE(40, 14);
  b.writeInt32LE(w, 18); b.writeInt32LE(h, 22); b.writeUInt16LE(1, 26); b.writeUInt16LE(24, 28); b.writeUInt32LE(ligne * h, 34);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = 54 + y * ligne + x * 3; b[o] = (x + graine) % 256; b[o + 1] = y % 256; b[o + 2] = (x + y) % 256; }
  return b;
}
const JS = Buffer.concat([Buffer.from('/*'), rempli(300 * 1024), Buffer.from('*/\ndocument.documentElement.dataset.m="1";\n')]);
const CSS = Buffer.concat([Buffer.from('/*'), rempli(300 * 1024), Buffer.from('*/\nbody{margin:0}\n')]);
const IMG = bmp(800, 500);
const TEXTE = '<h1 style="font:700 11vw/1.1 Georgia,serif;margin:0">Banc de mesure de la première peinture</h1>';
const page = (tete, corps) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Banc</title><meta name="description" content="Banc">${tete}</head><body>${corps}</body></html>`;
const HERO = '<img src="/r/hero.bmp" alt="" width="800" height="500" style="width:100%;height:auto;display:block">';
const SOUS_PLI = Array.from({ length: 6 }, (_, k) => `<img src="/r/bas-${k}.bmp" alt="" width="800" height="500" style="width:100%;height:auto;display:block">`).join('');
// Événement tardif : d ms après load. Le délai est lu dans l'URL (?d=…).
const tardif = action => `<script>addEventListener('load',()=>setTimeout(()=>{${action}},+new URLSearchParams(location.search).get('d')||0))</script>`;
const PAGES = {
  '/texte-preload': page('<link rel="preload" as="image" href="/r/preload.bmp"><link rel="preload" as="script" href="/r/preload.js">', TEXTE),
  '/module-tete': page('<script type="module" src="/r/app.js"></script>', TEXTE),
  '/css-bloquante': page('<link rel="stylesheet" href="/r/grand.css">', TEXTE),
  '/image-locale': page('', HERO),
  '/image-concurrence': page('<script defer src="/r/defer-1.js"></script><script defer src="/r/defer-2.js"></script>', HERO + '<p style="height:120vh">Texte</p>' + SOUS_PLI),
  '/iframe-css': page('', TEXTE + '<iframe src="/cadre" title="Cadre" width="300" height="150"></iframe>'),
  '/cadre': page('<link rel="stylesheet" href="/r/cadre.css">', '<p>Cadre</p>'),
  '/cls-tardif': page('', '<div id="t">' + TEXTE + '<p style="font-size:24px">Paragraphe sous le titre.</p></div>' +
    tardif("const b=document.createElement('div');b.style.height='300px';b.style.background='#ccc';document.body.prepend(b)")),
  '/lcp-tardif': page('', '<p style="font-size:16px;margin:0">Petit texte.</p>' +
    tardif("const i=new Image(800,500);i.src='/r/tardif.bmp?'+Date.now();i.alt='';i.style.cssText='width:100%;height:auto;display:block';document.body.append(i)")),
  '/iframes-meme-titre': page('', TEXTE + '<iframe src="/cadre-vide" title="Contenu"></iframe><iframe src="/cadre-vide" title="Contenu"></iframe>'),
  '/cadre-vide': page('', '<p>Vide</p>'),
};
const FLUX = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Banc</title><meta name="description" content="Banc"><script type="module" src="/r/app.js"></script></head><body>${TEXTE}<!--${'x'.repeat(4096)}-->`;
const TYPES = { '.js': 'text/javascript', '.css': 'text/css', '.bmp': 'image/bmp' };
const RESS = { '/r/preload.bmp': IMG, '/r/preload.js': JS, '/r/app.js': JS, '/r/grand.css': CSS, '/r/cadre.css': CSS, '/r/hero.bmp': IMG,
  '/r/defer-1.js': JS, '/r/defer-2.js': JS, '/r/tardif.bmp': bmp(800, 500, 7) };
for (let k = 0; k < 6; k++) RESS[`/r/bas-${k}.bmp`] = bmp(800, 500, 13 + k);
// Réponses imposées pour les audits (série D) : SERVIR = { '/llms.txt': {type, corps, statut}, … }
export function demarrer(SERVIR = {}, journal = []) {
  const s = http.createServer((q, r) => {
    const u = q.url.split('?')[0];
    journal.push({ url: u, cookie: q.headers.cookie || null, authorization: q.headers.authorization || null });
    if (u === '/__banc') { r.end(MARQUEUR); return; }
    if (SERVIR[u]) { const x = SERVIR[u]; r.writeHead(x.statut || 200, { 'content-type': x.type, 'cache-control': 'no-store' }); r.end(x.corps); return; }
    if (u === '/module-flux') { // document envoyé en deux temps : peinture avant la fin de l'analyse, module évalué après
      r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
      r.write(FLUX); setTimeout(() => r.end('</body></html>'), 400); return; }
    if (PAGES[u]) { r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }); r.end(PAGES[u]); return; }
    if (RESS[u]) { r.writeHead(200, { 'content-type': TYPES[u.slice(u.lastIndexOf('.'))], 'cache-control': 'no-store' }); r.end(RESS[u]); return; }
    r.writeHead(404, { 'content-type': 'text/plain' }); r.end('absent');
  });
  return new Promise(ok => s.listen(0, '127.0.0.1', () => ok({ s, port: s.address().port })));
}
export const LANTERN_LOCALES = ['texte-preload', 'module-tete', 'module-flux', 'css-bloquante', 'image-locale', 'image-concurrence', 'iframe-css'];
export { MARQUEUR };
