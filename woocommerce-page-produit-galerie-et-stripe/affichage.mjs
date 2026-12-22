// Essai fonctionnel, sans mesure de temps : ce que montre la galerie tant que son script n'est pas passé, puis après.
// Usage : node affichage.mjs. Écrit brut/affichage-<date>.json.
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';
const { origine: O } = JSON.parse(readFileSync('montage.json', 'utf8'));
const OBS = `window.__l=[];window.__c=0;new PerformanceObserver(l=>{for(const e of l.getEntries())__l.push(e.element?e.element.tagName+(e.url?' '+e.url.split('/').pop():''):'?')}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)__c+=e.value}).observe({type:'layout-shift',buffered:true});`;
const LIRE = `(()=>{const g=document.querySelector('.woocommerce-product-gallery');const v=[...g.querySelectorAll('.woocommerce-product-gallery__image')];return{opacite:getComputedStyle(g).opacity,images:v.length,affichees:v.filter(x=>getComputedStyle(x).display!=='none').length,hauteur:Math.round(g.getBoundingClientRect().height),carrousel:!!g.querySelector('.flex-viewport'),lcp:__l.at(-1),cls:Math.round(__c*10000)/10000}})()`;
const nav = await lancer('vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell');
const r = { date: new Date().toISOString(), navigateur: nav.version, cas: [] };
for (const [nom, q] of Object.entries({ origine: '', css: '?banc=css', 'css, images suivantes cachées': '?banc=css2', 'sans zoom, carrousel ni visionneuse': '?banc=sans-options' }))
  for (const bloque of [true, false]) {
    const o = await nav.onglet();
    await o.s('Network.enable'); await o.s('Page.enable');
    if (bloque) await o.s('Network.setBlockedURLs', { urls: ['*single-product.min.js*'] });
    await o.s('Emulation.setDeviceMetricsOverride', { width: 412, height: 823, deviceScaleFactor: 1.75, mobile: true });
    await o.s('Page.addScriptToEvaluateOnNewDocument', { source: OBS });
    const fin = o.attendre('Page.loadEventFired', 60000);
    await o.s('Page.navigate', { url: `${O}/product/produit-du-banc/${q}` });
    await fin; await new Promise(ok => setTimeout(ok, 2000));
    r.cas.push({ variante: nom, script: bloque ? 'bloqué' : 'exécuté', ...(await o.console(LIRE)).result.value });
    await o.fermer();
  }
await nav.fermer();
writeFileSync(`brut/affichage-${r.date.slice(0, 16).replace(':', '-')}.json`, JSON.stringify(r, null, 1));
console.log(JSON.stringify(r, null, 1));
