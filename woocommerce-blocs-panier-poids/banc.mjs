// Banc woocommerce-blocs-panier-poids : produit ajouté au panier, puis pages panier, commande et article ouvertes dans le
// même onglet, cache du navigateur coupé ; scripts relevés par Resource Timing (chemin en .js).
// Usage : node banc.mjs <origine> <id produit> <chemin panier> <chemin commande> <étiquette> <fichier de sortie>
import { writeFileSync } from 'node:fs';
import { lancer } from './cdp.mjs';

const CHROME = 'vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell';
const [O, ID, PANIER, COMMANDE, ETIQUETTE, SORTIE] = process.argv.slice(2);
const PASSAGES = Number(process.env.PASSAGES || 3);
const attendre = ms => new Promise(ok => setTimeout(ok, ms));
const LIRE = `(() => {
  const js = performance.getEntriesByType('resource').filter(e => new URL(e.name).pathname.endsWith('.js'))
    .map(e => ({ chemin: new URL(e.name).pathname, initiateur: e.initiatorType, transfert: e.transferSize, encode: e.encodedBodySize, decode: e.decodedBodySize }));
  const indices = [...document.querySelectorAll('link[rel=prefetch], link[rel=preload], link[rel=modulepreload]')].map(l => ({ rel: l.rel, chemin: new URL(l.href).pathname }));
  const h = document.documentElement.outerHTML;
  return {
    js, indices,
    marqueurs: {
      bloc_panier: h.includes('wp-block-woocommerce-cart'), bloc_commande: h.includes('wp-block-woocommerce-checkout'),
      form_panier: h.includes('woocommerce-cart-form'), form_commande: h.includes('name="checkout"'),
      produit: h.includes('Produit du banc'),
    },
  };
})()`;
async function ouvrir(o, url) {
  const n0 = o.evenements.length;
  await o.s('Page.navigate', { url });
  await o.attendre('Page.loadEventFired', 30000);
  await attendre(3000);
  const doc = o.evenements.slice(n0).find(e => e.method === 'Network.responseReceived' && e.params.type === 'Document');
  return doc ? doc.params.response.status : null;
}
const passages = [];
let version;
for (let n = 1; n <= PASSAGES; n++) {
  const nav = await lancer(CHROME); version = nav.version;
  const o = await nav.onglet();
  await o.s('Network.enable'); await o.s('Page.enable');
  await o.s('Network.setCacheDisabled', { cacheDisabled: true });
  const r = { passage: n, ajout: await ouvrir(o, `${O}/?add-to-cart=${ID}`) };
  for (const [nom, chemin] of [['panier', PANIER], ['commande', COMMANDE], ['article', '/hello-world/']]) {
    const statut = await ouvrir(o, O + chemin);
    r[nom] = { chemin, statut, ...(await o.console(LIRE)).result.value };
  }
  passages.push(r);
  await o.fermer(); await nav.fermer();
}
const sortie = { date: new Date().toISOString(), configuration: ETIQUETTE, navigateur: version, charge: process.env.CHARGE || null, passages };
writeFileSync(SORTIE, JSON.stringify(JSON.parse(JSON.stringify(sortie).replaceAll(O, 'http://127.0.0.1:<port>')), null, 1));
console.log(SORTIE);
