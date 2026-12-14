// Serveur du banc : port libre choisi par le système, imprimé (« port <n> »), marqueur /__banc.
//   /page/<prod|profiling>?mode=…&items=…   page de la liste (sonde Event Timing, LoAF, frappes)
//   /chargement/<react|flushsync>            composant du banc composant-interactif-frameworks, 1 000 lignes
//   /dist/<cible>/app.js                     fichiers construits (sans compression : banc local)
import http from 'node:http';
import fs from 'node:fs';
import { generer } from '../composant-interactif-frameworks/donnees.mjs';

// Sonde de la page de la liste, posée avant tout script (même relevé que src/observe.js de l'auteur, plus les compteurs).
const SONDE_PAGE = `window.__perf={events:[],loafs:[],commits:[],keys:[],rowsRendered:0,rowsCommitted:0,listCommits:0,ready:0};
new PerformanceObserver(l=>{for(const e of l.getEntries())__perf.events.push({name:e.name,interactionId:e.interactionId,startTime:e.startTime,processingStart:e.processingStart,processingEnd:e.processingEnd,duration:e.duration})}).observe({type:'event',durationThreshold:16,buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())__perf.loafs.push({startTime:e.startTime,duration:e.duration,blockingDuration:e.blockingDuration,renderStart:e.renderStart,styleAndLayoutStart:e.styleAndLayoutStart,scripts:e.scripts.map(s=>({invoker:s.invoker,invokerType:s.invokerType,duration:s.duration,forcedStyleAndLayoutDuration:s.forcedStyleAndLayoutDuration}))})}).observe({type:'long-animation-frame',buffered:true});
addEventListener('keydown',e=>__perf.keys.push({key:e.key,t:e.timeStamp}),true);`;
// Feuille de l'auteur (index.html au commit 69f736f), sans la classe .stale (option dim non jouée).
const STYLE_PAGE = 'body{font:14px/1.4 system-ui,sans-serif;margin:16px}input{font:inherit;padding:6px 8px;width:320px}ul{list-style:none;padding:0;columns:3}li{padding:2px 0}';
// Page du chargement : celle de composant-interactif-frameworks/site.mjs pour la variante react (feuille, données
// embarquées, module en tête), sonde remplacée par tâches longues et LoAF avec l'attribution des scripts.
const STYLE_COMPOSANT = 'body{font:16px/1.4 system-ui,sans-serif;margin:8px}.outils{display:flex;gap:.5em;align-items:center;margin:8px 0}#filtre{flex:1;min-width:0}#liste{list-style:none;margin:0;padding:0}.ligne{display:flex;gap:.5em;padding:4px 0;border-bottom:1px solid #ddd}.nom{flex:1}.fav{min-width:44px;min-height:32px}[hidden]{display:none!important}';
const SONDE_CHARGEMENT = `window.__lt=[];window.__loaf=[];
new PerformanceObserver(l=>{for(const e of l.getEntries())__lt.push({s:e.startTime,d:e.duration})}).observe({type:'longtask',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())__loaf.push({s:e.startTime,d:e.duration,b:e.blockingDuration,rs:e.renderStart,sls:e.styleAndLayoutStart,scripts:e.scripts.map(x=>({invoker:x.invoker,invokerType:x.invokerType,sourceURL:x.sourceURL,fn:x.sourceFunctionName,s:x.startTime,es:x.executionStart,d:x.duration}))})}).observe({type:'long-animation-frame',buffered:true});`;

function pageListe(build) {
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Transitions et INP</title><style>${STYLE_PAGE}</style><script>${SONDE_PAGE}</script></head><body><div id="root"></div><script type="module" src="/dist/page-${build}/app.js"></script></body></html>`;
}
function pageChargement(variante) {
  const items = generer(1000);
  const json = `<script type="application/json" id="donnees">${JSON.stringify(items).replace(/</g, '\\u003c')}</script>`;
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>chargement ${variante}</title><style>${STYLE_COMPOSANT}</style><script>${SONDE_CHARGEMENT}</script><script type="module" src="/dist/chargement-${variante}/app.js"></script></head><body><button id="temoin" type="button">Témoin</button>${json}<div id="app"></div></body></html>`;
}

const html = (res, corps) => { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }); res.end(corps); };
const serveur = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname === '/__banc') { res.end('banc-react-transitions-inp'); return; }
  if (u.pathname === '/favicon.ico') { res.writeHead(204); res.end(); return; }
  let m = u.pathname.match(/^\/page\/(prod|profiling)$/);
  if (m) return html(res, pageListe(m[1]));
  m = u.pathname.match(/^\/chargement\/(react|flushsync)$/);
  if (m) return html(res, pageChargement(m[1]));
  m = u.pathname.match(/^\/dist\/([a-z-]+)\/app\.js$/);
  if (m && fs.existsSync(`dist/${m[1]}/app.js`)) {
    res.writeHead(200, { 'content-type': 'text/javascript; charset=utf-8', 'cache-control': 'no-store' });
    res.end(fs.readFileSync(`dist/${m[1]}/app.js`)); return;
  }
  res.writeHead(404); res.end('404');
});
serveur.listen(0, '127.0.0.1', () => console.log(`port ${serveur.address().port}`));
