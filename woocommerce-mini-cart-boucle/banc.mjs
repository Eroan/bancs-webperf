// Banc woocommerce-mini-cart-boucle : pages /cart/ et /checkout/ laissées ouvertes 40 s ; réponses Store API relevées
// par le protocole DevTools, modules mini-cart chargés, état restUrl de l'Interactivity API.
// Usage : node banc.mjs <origine> <version WooCommerce> <fichier de sortie>
import { writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const [O, VERSION, SORTIE] = process.argv.slice(2);
const PASSAGES = Number(process.env.PASSAGES || 3), DUREE = Number(process.env.DUREE || 40);
const attendre = ms => new Promise(ok => setTimeout(ok, ms));
const LIRE = `(() => {
  const el = document.getElementById('wp-script-module-data-@wordpress/interactivity');
  let etat = null; try { etat = el ? JSON.parse(el.textContent) : null; } catch {}
  const wc = etat && etat.state && etat.state.woocommerce;
  return {
    modules_mini_cart: [...document.querySelectorAll('script[type=module][src], link[rel=modulepreload]')].map(e => e.src || e.href).filter(u => u.includes('mini-cart')).map(u => u.split('?')[0].replace(location.origin, '')),
    mini_cart_dans_html: document.documentElement.outerHTML.includes('wc-block-mini-cart'),
    etat_woocommerce: wc ? Object.keys(wc) : null,
    restUrl_pose: !!(wc && wc.restUrl),
  };
})()`;
const passages = [];
let version;
for (let n = 1; n <= PASSAGES; n++) {
  const nav = await lancer(CHROME); version = nav.version;
  const r = { passage: n };
  for (const chemin of ['/cart/', '/checkout/']) {
    const o = await nav.onglet();
    await o.s('Network.enable'); await o.s('Page.enable');
    await o.s('Page.navigate', { url: O + chemin });
    await attendre(DUREE * 1000);
    const rep = o.evenements.filter(e => e.method === 'Network.responseReceived');
    const doc = rep.find(e => e.params.type === 'Document');
    const store = rep.filter(e => e.params.response.url.includes('store/v1'))
      .map(e => ({ t: Number(((e.params.timestamp - rep[0].params.timestamp)).toFixed(1)), statut: e.params.response.status,
        url: e.params.response.url.replace(O, '') }));
    r[chemin] = { statut_document: doc ? doc.params.response.status : null, store, page: (await o.console(LIRE)).result.value };
    await o.fermer();
  }
  passages.push(r);
  await nav.fermer();
}
const sortie = { date: new Date().toISOString(), woocommerce: VERSION, navigateur: version, duree_s: DUREE, charge: process.env.CHARGE || null, passages };
writeFileSync(SORTIE, JSON.stringify(JSON.parse(JSON.stringify(sortie).replaceAll(O, 'http://127.0.0.1:<port>')), null, 1));
console.log(SORTIE);
