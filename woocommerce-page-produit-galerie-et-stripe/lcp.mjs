// LCP de la fiche produit, trois variantes à tour de rôle. Usage : node lcp.mjs [passages]. Écrit brut/lcp-<date>.json.
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const N = Number(process.argv[2] || 10);
const { origine: O } = JSON.parse(readFileSync('montage.json', 'utf8'));
const top = execFileSync('top', ['-l', '3', '-s', '1', '-n', '0'], { encoding: 'utf8' });
const inactif = Number([...top.matchAll(/([\d.]+)% idle/g)].at(-1)[1]);
if (inactif < 85) { console.log(`refus : processeur inactif à ${inactif} %`); process.exit(3); }

const VARIANTES = { origine: '', css: '?banc=css', 'sans-opacite': '?banc=sans-opacite' };
const OBSERVER = `window.__lcp=[];new PerformanceObserver(l=>{for(const e of l.getEntries())__lcp.push({t:e.startTime,charge:e.loadTime,taille:e.size,url:(e.url||'').split('/').pop(),el:e.element?e.element.tagName+'.'+e.element.className:''})}).observe({type:'largest-contentful-paint',buffered:true});`;
const LIRE = `({lcp:__lcp,fcp:performance.getEntriesByName('first-contentful-paint')[0]?.startTime,style:document.querySelector('.woocommerce-product-gallery')?.getAttribute('style'),dcl:performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd})`;
const passages = [];
let version;
for (let n = 1; n <= N; n++) {
  for (const [nom, q] of Object.entries(VARIANTES)) {
    const nav = await lancer(CHROME); version = nav.version;
    const o = await nav.onglet();
    await o.s('Network.enable'); await o.s('Page.enable');
    await o.s('Network.setCacheDisabled', { cacheDisabled: true });
    await o.s('Emulation.setDeviceMetricsOverride', { width: 412, height: 823, deviceScaleFactor: 1.75, mobile: true });
    await o.s('Emulation.setCPUThrottlingRate', { rate: 4 });
    await o.s('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 });
    await o.s('Page.addScriptToEvaluateOnNewDocument', { source: OBSERVER });
    await o.s('Page.navigate', { url: `${O}/product/produit-du-banc/${q}` });
    await o.attendre('Page.loadEventFired', 60000);
    await new Promise(ok => setTimeout(ok, 2000));
    passages.push({ n, variante: nom, ...(await o.console(LIRE)).result.value });
    await o.fermer(); await nav.fermer();
  }
}
const f = `brut/lcp-${new Date().toISOString().slice(0, 16).replace(':', '-')}.json`;
writeFileSync(f, JSON.stringify({ date: new Date().toISOString(), navigateur: version, inactif, passages }, null, 1));
console.log(f);
