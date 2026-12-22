// Fiche produit : LCP et moment où l'image principale devient visible, quatre variantes à tour de rôle.
// Usage : node calibrage.mjs && node lcp.mjs [passages]. Écrit brut/lcp-<date>.json. Témoin en échec : sortie 4, rien d'écrit.
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const N = Number(process.argv[2] || 10);
const { origine: O } = JSON.parse(readFileSync('montage.json', 'utf8'));
const { taux, indice } = JSON.parse(readFileSync('brut/calibrage.json', 'utf8'));
const idle = () => Number([...execFileSync('top', ['-l', '3', '-s', '1', '-n', '0'], { encoding: 'utf8' }).matchAll(/([\d.]+)% idle/g)].at(-1)[1]);
let inactif = idle();
for (let i = 0; i < 12 && inactif < 85; i++) inactif = idle();
if (inactif < 85) { console.error(`refus : processeur inactif à ${inactif} %`); process.exit(3); }

// Témoin de chaque variante, lu à la première image où la galerie existe : opacité, nombre d'images affichées, attribut style.
const VARIANTES = {
  origine: { q: '', opacite: '0', affichees: 4, style: true },
  css: { q: '?banc=css', opacite: '1', affichees: 4, style: true },
  css2: { q: '?banc=css2', opacite: '1', affichees: 1, style: true },
  'sans-opacite': { q: '?banc=sans-opacite', opacite: '1', affichees: 4, style: false },
};
const SONDE = `window.__lcp=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__lcp.push({t:e.startTime,taille:e.size,url:(e.url||'').split('/').pop(),el:e.element?e.element.tagName:''})}).observe({type:'largest-contentful-paint',buffered:true});
window.__v={};(function f(){const g=document.querySelector('.woocommerce-product-gallery'),i=g&&g.querySelector('img.wp-post-image');if(i){const o=getComputedStyle(g).opacity,t=performance.now();
if(!__v.debut&&g.querySelectorAll('.woocommerce-product-gallery__image').length===4)__v.debut={t,opacite:o,affichees:[...g.querySelectorAll('.woocommerce-product-gallery__image')].filter(x=>getComputedStyle(x).display!=='none').length,style:/opacity: 0/.test(g.getAttribute('style')||'')};
if(i.complete&&i.naturalWidth&&!__v.recue)__v.recue=t;if(__v.recue&&+o>=0.99&&!__v.visible)__v.visible=t}
if(!__v.visible)requestAnimationFrame(f)})();`;
const LIRE = `({lcp:__lcp,...__v,carrousel:!!document.querySelector('.woocommerce-product-gallery .flex-viewport'),fcp:performance.getEntriesByName('first-contentful-paint')[0]?.startTime})`;
const passages = [];
let version;
for (const v of Object.values(VARIANTES)) await fetch(`${O}/product/produit-du-banc/${v.q}`).then(r => r.text());
for (let n = 1; n <= N; n++) for (const [nom, v] of Object.entries(VARIANTES)) {
  const nav = await lancer(CHROME); version = nav.version;
  const o = await nav.onglet();
  await o.s('Network.enable'); await o.s('Page.enable');
  await o.s('Network.setCacheDisabled', { cacheDisabled: true });
  await o.s('Emulation.setDeviceMetricsOverride', { width: 412, height: 823, deviceScaleFactor: 1.75, mobile: true });
  await o.s('Emulation.setCPUThrottlingRate', { rate: taux });
  await o.s('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 });
  await o.s('Page.addScriptToEvaluateOnNewDocument', { source: SONDE });
  const fin = o.attendre('Page.loadEventFired', 60000);
  await o.s('Page.navigate', { url: `${O}/product/produit-du-banc/${v.q}` });
  await fin; await new Promise(ok => setTimeout(ok, 3000));
  const r = (await o.console(LIRE)).result.value;
  await o.fermer(); await nav.fermer();
  const d = r.debut || {};
  if (d.opacite !== v.opacite || d.affichees !== v.affichees || d.style !== v.style || !r.carrousel || !r.visible || !r.lcp.length) {
    console.error(`TÉMOIN EN ÉCHEC, ${nom}, passage ${n} : ${JSON.stringify(r)}`); process.exit(4);
  }
  passages.push({ n, variante: nom, ...r });
}
const f = `brut/lcp-${new Date().toISOString().slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify({ date: new Date().toISOString(), navigateur: version, inactif, taux, indice, passages }, null, 1));
console.log(f);
