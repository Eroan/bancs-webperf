// serveur.mjs : application derrière nginx. /p/<mode>/<ms> répond après <ms> ; l'annonce part en 103 tout de suite, ou en Link sur la réponse finale.
import http from 'node:http'; import fs from 'node:fs';
const page = fs.readFileSync('/b/www/page.html'), F = '</s.css>; rel=preload; as=style', T = '</t.woff2>; rel=preload; as=font; type="font/woff2"; crossorigin', I = '</i0.jpg>; rel=preload; as=image; fetchpriority=high';
const M = { rien: null, 'entete-tout': [F, T, I], '103-feuille': [F], '103-feuille-image': [F, I], '103-tout': [F, T, I] };
http.createServer((q, r) => { const [, , mode, ms] = q.url.split('/'); const l = M[mode]; if (l && mode.startsWith('103')) r.writeEarlyHints({ link: l });
  setTimeout(() => { const h = { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }; if (l) h.Link = l; r.writeHead(200, h); r.end(page); }, +ms); }).listen(8080, '127.0.0.1');
