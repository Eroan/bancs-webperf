// Pages locales du banc : HTTP/1.1, port libre imprimé sur la première ligne. Aucun script dans les pages.
import http from 'node:http';
const MARQUEUR = 'banc-lighthouse-premiere-image-retenue';
const TEXTE = '<h1>Banc de la première image</h1>' + '<p>Paragraphe de texte ordinaire, sans police téléchargée.</p>'.repeat(30);
const page = (tete, corps) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Banc</title>${tete}</head><body>${corps}</body></html>`;
const PAGES = {
  '/css-200': page('<link rel="stylesheet" href="/r/style.css?d=200">', TEXTE),       // feuille servie après 200 ms
  '/css-600': page('<link rel="stylesheet" href="/r/style.css?d=600">', TEXTE),       // feuille servie après 600 ms
  '/sans-css': page('<style>body{margin:16px;font:18px/1.5 Arial}</style>', TEXTE),   // rien à attendre
  // témoin positif : contenu masqué par un script jusqu'à 1 500 ms, vraie page blanche due au site
  '/voile-1500': page('<style>html{opacity:0}</style><script>setTimeout(()=>document.documentElement.style.opacity=1,1500)</script>', TEXTE),
};
const s = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x');
  if (u.pathname === '/__banc') return r.end(MARQUEUR);
  if (u.pathname === '/favicon.ico') { r.statusCode = 204; return r.end(); }
  if (u.pathname === '/r/style.css') return setTimeout(() => { r.setHeader('content-type', 'text/css'); r.setHeader('cache-control', 'no-store'); r.end('body{margin:16px;font:18px/1.5 Arial;color:#222}h1{font-size:44px}'); }, +u.searchParams.get('d'));
  const p = PAGES[u.pathname]; if (!p) { r.statusCode = 404; return r.end('absent'); }
  r.setHeader('content-type', 'text/html; charset=utf-8'); r.setHeader('cache-control', 'no-store'); r.end(p);
});
s.listen(0, '127.0.0.1', () => console.log(s.address().port));
