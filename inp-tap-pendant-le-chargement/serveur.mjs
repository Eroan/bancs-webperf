// Page de banc : 3 000 nœuds, 30 infobulles, une tâche déclenchée à 1 000 ms selon ?v=
import http from 'node:http';
import { readFileSync } from 'node:fs';
const N = 30, blocs = Array.from({ length: 1000 }, (_, i) => `<div class="carte c${i % 50}"><p>Texte de la carte ${i}</p><span${i < N ? ` class="protip" data-pt-title="Infobulle ${i}"` : ''}>info</span></div>`).join('');
const fichiers = { '/jquery.js': ['node_modules/jquery/dist/jquery.min.js', 'text/javascript'], '/protip.js': ['node_modules/protip/protip.min.js', 'text/javascript'], '/protip.css': ['node_modules/protip/protip.min.css', 'text/css'], '/differe.js': ['differe.js', 'text/javascript'] };
const ACTIONS = {
  rien: '', boucle: 'const f=performance.now()+400;while(performance.now()<f);',
  defaut: '$.protip();', observateurCoupe: '$.protip({ observer: false });', differe: 'const s=document.createElement("script");s.textContent=__differe;document.head.append(s);',
};
export const VARIANTES = Object.keys(ACTIONS);
export const demarrer = () => new Promise((ok) => {
  const s = http.createServer((q, r) => {
    const u = new URL(q.url, 'http://x');
    if (fichiers[u.pathname]) { const [f, t] = fichiers[u.pathname]; r.writeHead(200, { 'content-type': t }); return r.end(readFileSync(f)); }
    if (u.pathname !== '/') { r.writeHead(204); return r.end(); }
    r.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
    r.end(`<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Banc</title><link rel="stylesheet" href="protip.css"><style>${Array.from({ length: 50 }, (_, i) => `.c${i} p{color:#${String(100 + i)}}.c${i} span{padding:${i % 5}px}`).join('')}</style>
<details id="cible"><summary>Lire la suite</summary><p>Contenu</p></details>${blocs}
<script src="jquery.js"></script><script src="protip.js"></script>
<script>const __differe=${JSON.stringify(readFileSync('differe.js', 'utf8'))};
setTimeout(()=>{ const d=performance.now(); ${ACTIONS[u.searchParams.get('v')] ?? ''} setTimeout(()=>{ window.__tache={ debut:Math.round(d), fin:Math.round(performance.now()), infobulles:document.querySelectorAll('.protip-container').length }; }); }, 1000-performance.now());</script></html>`);
  }).listen(0, '127.0.0.1', () => ok({ s, url: `http://127.0.0.1:${s.address().port}/` }));
});
