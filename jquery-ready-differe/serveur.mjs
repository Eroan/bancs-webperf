// Serveur du banc : pages des variantes, jQuery du paquet npm (3.7.1, ou 4.1.0 avec JQUERY=jquery4), avance.js servi en retard sur demande.
import { createServer } from 'node:http';
import { readFileSync } from 'node:fs';

const JQ = readFileSync(new URL(`./node_modules/${process.env.JQUERY || 'jquery'}/dist/jquery.min.js`, import.meta.url));
const CORRECTIF = readFileSync(new URL('./correctif.js', import.meta.url), 'utf8').trim();
export const VARIANTES = {
  'defer-lent':               { defer: true,  lent: true,  correctif: false },
  'defer-lent-correctif':     { defer: true,  lent: true,  correctif: true },
  'synchrone-lent':           { defer: false, lent: true,  correctif: false },
  'synchrone-lent-correctif': { defer: false, lent: true,  correctif: true },
  'defer-rapide':             { defer: true,  lent: false, correctif: false },
};
export const RETARD = 1500;

function page(v) {
  const d = v.defer ? ' defer' : '';
  return `<!doctype html><html><head><meta charset="utf-8"><title>banc</title>
<script>window.__log=[];document.addEventListener('DOMContentLoaded',function(){__log.push(['dcl',performance.now()])});</script>
${v.correctif ? `<script>${CORRECTIF}</script>` : ''}
<script src="/jquery.min.js"${d}></script>
</head><body><p>banc</p>
<script src="/soumission.js"${d}></script>
<script src="/avance.js?lent=${v.lent ? 1 : 0}"${d}></script>
</body></html>`;
}

export function demarrer() {
  const journal = [];
  const t0 = Date.now();
  const serveur = createServer((req, res) => {
    const url = new URL(req.url, 'http://x');
    journal.push({ url: req.url, t: Date.now() - t0 });
    const envoyer = (type, corps) => { res.writeHead(200, { 'Content-Type': type, 'Cache-Control': 'no-store' }); res.end(corps); journal.push({ fin: req.url, t: Date.now() - t0 }); };
    if (url.pathname === '/__banc') return envoyer('text/plain', 'banc-jquery-ready-differe');
    if (url.pathname.startsWith('/v/')) { const v = VARIANTES[url.pathname.slice(3)]; if (v) return envoyer('text/html; charset=utf-8', page(v)); }
    if (url.pathname === '/jquery.min.js') return envoyer('text/javascript', JQ);
    if (url.pathname === '/soumission.js') return envoyer('text/javascript', "__log.push(['soumission',performance.now()]);jQuery(document).ready(function(){__log.push(['ready',performance.now(),!!window.avance]);});");
    if (url.pathname === '/avance.js') {
      const corps = "window.avance=true;__log.push(['avance',performance.now()]);";
      return url.searchParams.get('lent') === '1' ? setTimeout(() => envoyer('text/javascript', corps), RETARD) : envoyer('text/javascript', corps);
    }
    res.writeHead(404); res.end();
  });
  return new Promise(r => serveur.listen(0, '127.0.0.1', () => r({ serveur, port: serveur.address().port, journal })));
}
