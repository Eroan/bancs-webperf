// serveur.mjs <passages> : pages de départ et d'arrivée, déroulé piloté par les pages elles-mêmes (aucun client DevTools, qui empêcherait le prerender)
import { createSecureServer } from 'node:http2'; import { readFileSync, appendFileSync, writeFileSync } from 'node:fs'; import { gzipSync } from 'node:zlib';
const P = +process.argv[2]; const f = (n) => readFileSync('/b/' + n); const hero = f('hero.jpg');
const alea = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647; const a = alea(11); const mot = () => Math.floor(a() * 2 ** 40).toString(36);
let css = 'body{font:18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px}img{width:100%;height:auto;display:block}\n'; while (gzipSync(css).length < 14 * 1024) css += `.${mot()}{margin:${Math.floor(a() * 90)}px;color:#${Math.floor(a() * 16777215).toString(16).padStart(6, '0')}}\n`;
let js = 'var t=[];'; while (gzipSync(js).length < 60 * 1024) js += `t.push("${mot()} ${mot()}");`;
const texte = (n) => Array.from({ length: n }, () => `<p>${Array.from({ length: 60 }, mot).join(' ')}</p>`).join('');
const corps = texte(12); const zc = gzipSync(css), zj = gzipSync(js);
const V = []; for (const ttfb of [50, 800]) { V.push(['aucune', 0, ttfb]); for (const m of ['prefetch', 'prerender']) for (const av of [100, 500, 2000]) V.push([m, av, ttfb]); }
let s = 5; const r = () => (s = (s * 48271) % 2147483647) / 2147483647; const suite = Array(3).fill(['aucune', 0, 50]); for (let i = 0; i < P; i++) suite.push(...V.map((v) => [r(), v]).sort((x, y) => x[0] - y[0]).map((x) => x[1]));
const tete = (t) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${t}</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/style.css"><script src="/app.js" defer></script>`;
const depart = (k) => { const [m, av, ttfb] = suite[k]; const u = `/cible?k=${k}`; return `${tete('départ')}</head><body><h1>Départ</h1><a id="l" href="${u}">Lien</a>${corps}<script>addEventListener('load',()=>setTimeout(()=>{const m=${JSON.stringify(m)};
if(m!=='aucune'){const s=document.createElement('script');s.type='speculationrules';s.textContent=JSON.stringify({[m]:[{source:'list',urls:[${JSON.stringify(u)}],eagerness:'immediate'}]});document.head.append(s)}
setTimeout(()=>{localStorage.clic=performance.timeOrigin+performance.now();document.getElementById('l').click()},${av});},700))</script></body></html>`; };
const cible = (k) => `${tete('arrivée')}</head><body><h1>Page d'arrivée</h1><img src="/hero.jpg?k=${k}" width="1200" height="900" fetchpriority="high" alt="">${corps}<script>
let l=0,c=0;new PerformanceObserver(x=>x.getEntries().forEach(e=>{l=e.startTime})).observe({type:'largest-contentful-paint',buffered:true});
const mesure=()=>setTimeout(()=>{const n=performance.getEntriesByType('navigation')[0],o=performance.timeOrigin-localStorage.clic,ac=n.activationStart||0,h=performance.getEntriesByType('resource').find(x=>/hero/.test(x.name)),p=performance.getEntriesByName('first-contentful-paint')[0]?.startTime??0;
const j={k:${k},activation:Math.round(ac),livraison:n.deliveryType||'',ttfb:Math.round(Math.max(0,o+n.responseStart)),fcp:Math.round(o+Math.max(ac,p)),lcp:Math.round(o+Math.max(ac,l)),lcp_crux:Math.round(Math.max(0,l-ac)),hero:Math.round(o+h.responseEnd),proto:n.nextHopProtocol};
fetch('/mesure',{method:'POST',body:JSON.stringify(j)}).then(()=>{location.href=${k + 1 < suite.length ? `'/depart?k=${k + 1}'` : `'/fin'`}})},900);
const pret=()=>document.readyState==='complete'?mesure():addEventListener('load',mesure);
document.prerendering?document.addEventListener('prerenderingchange',pret,{once:true}):pret();</script></body></html>`;
writeFileSync('/s/pret', JSON.stringify({ html: gzipSync(cible(0)).length, css: zc.length, js: zj.length, hero: hero.length, pages: suite.length }) + '\n');
createSecureServer({ key: f('k.pem'), cert: f('c.pem'), allowHTTP1: true }, (q, z) => { const u = new URL(q.url, 'https://x'), k = +u.searchParams.get('k');
  const e = (type, corps, cc, gz) => { z.writeHead(200, { 'content-type': type, 'cache-control': cc, ...(gz ? { 'content-encoding': 'gzip' } : {}) }); z.end(corps); };
  if (u.pathname === '/style.css') return e('text/css', zc, 'max-age=31536000', 1); if (u.pathname === '/app.js') return e('text/javascript', zj, 'max-age=31536000', 1); if (u.pathname === '/hero.jpg') return e('image/jpeg', hero, 'max-age=31536000');
  if (u.pathname === '/depart') return e('text/html', gzipSync(depart(k)), 'no-cache', 1);
  if (u.pathname === '/cible') { appendFileSync('/s/requetes.jsonl', JSON.stringify({ k, objet: q.headers['sec-purpose'] || '' }) + '\n'); return setTimeout(() => e('text/html', gzipSync(cible(k)), 'no-cache', 1), suite[k][2]); }
  if (u.pathname === '/mesure') { let t = ''; q.on('data', (d) => { t += d; }); return q.on('end', () => { const j = JSON.parse(t), [mode, avance, attente] = suite[j.k]; appendFileSync('/s/mesures.jsonl', JSON.stringify({ mode, avance, attente, ...j }) + '\n'); e('text/plain', 'ok', 'no-store'); }); }
  if (u.pathname === '/fin') { writeFileSync('/s/fini', 'oui'); return e('text/html', 'fin', 'no-store'); }
  z.writeHead(404); z.end(); }).listen(8443);
