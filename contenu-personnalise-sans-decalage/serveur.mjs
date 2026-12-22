// Serveur du banc : une page par cas, script externe servi à SCRIPT ms, donnée à DONNEE ms, corps tardif à CORPS ms.
import http from 'node:http'; import fs from 'node:fs';
export const SCRIPT = 300, DONNEE = 500, CORPS = 600;
const lire = f => fs.readFileSync(new URL('./publie/' + f, import.meta.url), 'utf8'), attendre = ms => new Promise(r => setTimeout(r, ms));
const rendre = `function rendre(z){let l=null;try{l=JSON.parse(localStorage.getItem('recherches'))}catch(e){}
if(!Array.isArray(l)||!l.length)return;z.replaceChildren(...l.map(i=>{const a=document.createElement('a');a.href=i.url;a.textContent=i.titre;return a}));z.hidden=false}`;
const element = `customElements.define('recherches-recentes',class extends HTMLElement{connectedCallback(){rendre(this)}});`;
const ZONE = '<section id="recherches-recentes"></section>', ELEM = '<recherches-recentes></recherches-recentes>';
const ext = (attrs, f = 'element.js') => `<script ${attrs} src="/${f}"></script>`;
// saut attendu : par moteur ; bloque = premier rendu attendu après le script (ou la donnée)
const tous = v => ({ chrome: v, firefox: v, webkit: v }), sansFirefox = (v, f) => ({ chrome: v, webkit: v, firefox: f });
export const CAS = {
  'temoin-vide': { tete: '', bloc: '', saut: tous(false), plancher: tous(0) },
  'async': { tete: ext('async'), bloc: ELEM, saut: tous(true), plancher: tous(0) },
  'async-blocking': { tete: ext('async blocking="render"'), bloc: ELEM, saut: sansFirefox(false, true), plancher: sansFirefox(SCRIPT, 0) },
  'defer-blocking': { tete: ext('defer blocking="render"'), bloc: ELEM, saut: sansFirefox(false, true), plancher: sansFirefox(SCRIPT, 0) },
  'async-blocking/neuf': { tete: ext('async blocking="render"'), bloc: ELEM, neuf: true, saut: tous(false), plancher: sansFirefox(SCRIPT, 0) },
  'en-ligne': { tete: '', bloc: lire('en-ligne.html'), saut: tous(false), plancher: tous(0) },
  'en-ligne/neuf': { tete: '', bloc: lire('en-ligne.html'), neuf: true, saut: tous(false), plancher: tous(0) },
  'reserve': { tete: lire('reserve.html'), bloc: ZONE, saut: tous(false), plancher: tous(0) },
  'reserve/neuf': { tete: lire('reserve.html'), bloc: ZONE, neuf: true, saut: tous(false), plancher: tous(0) },
  'module-await-fetch': { tete: ext('type="module" blocking="render"', 'attente.js'), bloc: ELEM, saut: tous(true), plancher: sansFirefox(SCRIPT, 0), plafond: SCRIPT + DONNEE },
  'module-import-json': { tete: ext('type="module" blocking="render"', 'import.js'), bloc: ELEM, saut: sansFirefox(false, true), plancher: sansFirefox(SCRIPT + DONNEE, 0) },
  'corps-tardif/querySelector': { tete: ext('async', 'selecteur.js'), bloc: ZONE, tardif: true, saut: tous(false), plancher: tous(0), affiche: { chrome: false, firefox: false, webkit: true } },
  'corps-tardif/element': { tete: ext('async'), bloc: ELEM, tardif: true, saut: tous(false), plancher: tous(0) },
};
const CSS = `<style>body{margin:0;font:16px sans-serif}header{height:60px}#hero{height:300px;background:#8cf}recherches-recentes{display:block}
#recherches-recentes a,recherches-recentes a{display:block;height:80px}</style>`;
const SONDE = `<script>window.__s=[];(function f(){const h=document.getElementById('hero');if(h)__s.push([performance.now(),Math.round(h.getBoundingClientRect().top)]);requestAnimationFrame(f)})();
window.__cls=0;try{new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)__cls+=e.value})).observe({type:'layout-shift',buffered:true})}catch(e){}</script>`;
export const serveur = http.createServer(async (q, r) => {
  const p = decodeURIComponent(new URL(q.url, 'http://x').pathname); r.setHeader('cache-control', 'no-store');
  if (p === '/favicon.ico') { r.statusCode = 204; return r.end() }
  const js = async c => { await attendre(SCRIPT); r.setHeader('content-type', 'text/javascript'); r.end(rendre + c) };
  if (p === '/element.js') return js(element);
  if (p === '/recherches-recentes.js') return js(`(function f(){const z=document.getElementById('recherches-recentes');z?rendre(z):document.addEventListener('DOMContentLoaded',f)})()`);
  if (p === '/selecteur.js') return js(`{const z=document.querySelector('#recherches-recentes');if(z)rendre(z)}`);
  if (p === '/attente.js') return js(`await(await fetch('/donnee.json')).json();` + element);
  if (p === '/import.js') return js(`import d from '/donnee.json' with {type:'json'};` + element);
  if (p === '/donnee.json') { await attendre(DONNEE); r.setHeader('content-type', 'application/json'); return r.end('{}') }
  r.setHeader('content-type', 'text/html; charset=utf-8');
  if (p === '/semer') return r.end('<!doctype html><title>semer</title>');
  const c = CAS[p.slice(1)]; if (!c) { r.statusCode = 404; return r.end('inconnu') }
  const tete = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title>${CSS}${SONDE}${c.tete}</head>`;
  const corps = `<body><header>En-tête</header>${c.bloc}<div id="hero">Bannière</div></body></html>`;
  if (!c.tardif) return r.end(tete + corps);
  r.write(tete + ' '.repeat(2048)); await attendre(CORPS); r.end(corps);
});
