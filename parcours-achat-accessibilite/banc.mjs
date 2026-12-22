// Parcours d'achat au clavier et sous axe-core. Aucune commande n'est passée, aucun champ n'est rempli : on s'arrête au panier
// (et, pour la boutique locale, à la page de commande affichée). Les deux boutiques distantes sont les démonstrations publiques des éditeurs.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { chromium } from 'playwright';
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const nav = await chromium.launch({ channel: 'chrome', headless: true });
const FICHIER = `brut/${process.argv[2]}.json`; const CHOIX = (process.argv[4] ?? 'woocommerce,shopify-dawn,prestashop').split(',');
const S = { sites: {}, ...(fs.existsSync(FICHIER) ? JSON.parse(fs.readFileSync(FICHIER)) : {}), chrome: nav.version(), date: new Date().toISOString().slice(0, 16) };
const suivi = () => { // journal des régions annoncées
  window.__annonces = [];
  const sel = '[role=status],[role=alert],[role=log],[aria-live]:not([aria-live=off])';
  const note = (n) => { const e = (n.nodeType === 1 ? n : n.parentElement); const r = e?.closest?.(sel); if (r) window.__annonces.push(`${r.getAttribute('role') || 'aria-live=' + r.getAttribute('aria-live')} : ${r.textContent.trim().replace(/\s+/g, ' ').slice(0, 120)}`); };
  new MutationObserver((l) => l.forEach((m) => { note(m.target); m.addedNodes.forEach((n) => n.nodeType === 1 && (n.matches(sel) ? note(n) : n.querySelectorAll(sel).forEach(note))); })).observe(document, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['hidden', 'class', 'aria-hidden'] });
};
const decrire = (p) => p.evaluate(() => { const e = document.activeElement; const n = e.getAttribute('aria-label') || e.labels?.[0]?.textContent || e.textContent; const v = e.checkVisibility?.({ opacityProperty: true, visibilityProperty: true }); const s = getComputedStyle(e); return `${e.tagName.toLowerCase()}${e.id ? '#' + e.id : ''}${e.getAttribute('role') ? `[role=${e.getAttribute('role')}]` : ''} « ${String(n).trim().replace(/\s+/g, ' ').slice(0, 50)} »${v ? '' : ' INVISIBLE'} contour:${s.outlineStyle}${s.boxShadow !== 'none' ? '+ombre' : ''}`; });
const regles = async (p) => { await p.evaluate(axe); return p.evaluate(async () => { const r = await window.axe.run(document, { resultTypes: ['violations'], iframes: false }); return r.violations.map((v) => ({ regle: v.id, impact: v.impact, rgaa: v.tags.filter((t) => /^RGAA-/.test(t)).join(' '), nb: v.nodes.length, exemple: v.nodes[0].html.slice(0, 160) })); }); };
const dialogues = (p) => p.evaluate(() => [...document.querySelectorAll('dialog,[role=dialog],[role=alertdialog],.modal')].filter((e) => e.checkVisibility?.({ opacityProperty: true, visibilityProperty: true }) && e.getBoundingClientRect().height > 20).map((e) => `${e.tagName.toLowerCase()}#${e.id} role=${e.getAttribute('role')} modal=${e.getAttribute('aria-modal')} nom=${e.getAttribute('aria-label') || document.getElementById(e.getAttribute('aria-labelledby'))?.textContent.trim().slice(0, 60) || ''}`));
async function site(nom, f) {
  if (!CHOIX.includes(nom)) return;
  const c = await nav.newContext({ viewport: { width: 1280, height: 900 }, locale: 'fr-FR', reducedMotion: 'reduce' }); await c.addInitScript(suivi);
  const p = await c.newPage(); p.setDefaultTimeout(30000); const r = {}; S.sites[nom] = r;
  try { await f(p, r, c); } catch (e) { r.erreur = String(e).split('\n')[0]; await p.screenshot({ path: `brut/${nom}-erreur.png` }).catch(() => {}); }
  await c.close();
}
const premiersTab = async (p, n) => { const s = []; for (let i = 0; i < n; i++) { await p.keyboard.press('Tab'); s.push(await decrire(p)); } return s; };
const ajouter = async (p, bouton, r) => {
  await p.evaluate(() => { window.__annonces = []; }); await p.locator(bouton).first().focus(); r.bouton = await decrire(p); await p.keyboard.press('Enter'); await p.waitForTimeout(4000);
  r.apres = { url: new URL(p.url()).pathname, actif: await decrire(p), dialogues: await dialogues(p), annonces: [...new Set(await p.evaluate(() => window.__annonces))].slice(0, 8) };
  r.apres.tab = await premiersTab(p, 4); await p.keyboard.press('Escape'); await p.waitForTimeout(800); r.apres.echap = { actif: await decrire(p), dialogues: await dialogues(p) };
};
const base = process.argv[3];
await site('woocommerce', async (p, r) => {
  await p.goto(base + '/maillot-introuvable-prechauffe/').catch(() => {});
  await p.goto(base + '/product/maillot/'); r.version = await p.evaluate(() => [...document.querySelectorAll('meta[name=generator]')].map((m) => m.content).join(' ; '));
  r.tab = await premiersTab(p, 3); r.produit = await regles(p); r.taille = await p.locator('table.variations').evaluate((e) => e.outerHTML.replace(/\s+/g, ' ').slice(0, 500));
  await p.selectOption('table.variations select', { index: 1 }); await p.waitForTimeout(800); r.annonce_variante = await p.evaluate(() => window.__annonces.slice(-3));
  r.ajout = {}; await ajouter(p, '.single_add_to_cart_button', r.ajout);
  await p.goto(base + '/shop/'); r.liste = await regles(p); r.ajout_liste = {}; await ajouter(p, '.add_to_cart_button.ajax_add_to_cart', r.ajout_liste);
  for (const [k, u] of [['panier', '/cart/'], ['commande', '/checkout/']]) { await p.goto(base + u); await p.waitForTimeout(5000); r[k + '_url'] = p.url().replace(base, ''); r[k] = await regles(p); }
});
await site('shopify-dawn', async (p, r) => {
  const b = 'https://theme-dawn-demo.myshopify.com'; await p.goto(b + '/products/bo-ivy-black'); r.version = await p.evaluate(() => `${Shopify.theme.schema_name} ${Shopify.theme.schema_version}`);
  r.tab = await premiersTab(p, 3); r.produit = await regles(p); r.ajout = {}; await ajouter(p, 'product-form button[name=add]', r.ajout);
  await p.goto(b + '/collections/all'); r.liste = await regles(p); await p.goto(b + '/cart'); r.panier = await regles(p);
});
await site('prestashop', async (p, r) => {
  await p.goto('https://demo.prestashop.com/#/fr/front'); let f; for (let i = 0; i < 45 && !f; i++) { await p.waitForTimeout(2000); f = p.frames().find((x) => { try { return new URL(x.url()).hostname.endsWith('.demo.prestashop.com'); } catch { return false; } }); }
  if (!f) { r.cadres = p.frames().map((x) => x.url().slice(0, 80)); throw new Error('instance de démonstration non trouvée'); }
  const b = new URL(f.url()); r.instance = b.hostname.replace(/^[^.]+/, '…'); const racine = b.origin + (b.pathname.match(/^\/[a-z]{2}\//)?.[0] ?? '/');
  await p.goto(racine); r.accueil = await regles(p); const u = await p.evaluate(() => document.querySelector('.product-miniature a, article a')?.href); await p.goto(u);
  r.version = await p.evaluate(() => `${[...document.querySelectorAll('link[href*="/themes/"],script[src*="/themes/"]')].map((e) => (e.href || e.src).match(/themes\/([^/]+)/)[1])[0]}`);
  r.tab = await premiersTab(p, 3); r.produit = await regles(p); r.ajout = {}; await ajouter(p, '[data-button-action=add-to-cart], .add-to-cart', r.ajout);
  await p.goto(racine + 'panier?action=show'); r.panier_titre = await p.title(); r.panier = await regles(p);
});
// Relu juste avant l'écriture : les deux moitiés de la série peuvent tourner en même temps.
if (fs.existsSync(FICHIER)) S.sites = { ...JSON.parse(fs.readFileSync(FICHIER)).sites, ...Object.fromEntries(CHOIX.map((n) => [n, S.sites[n]])) };
fs.writeFileSync(FICHIER, JSON.stringify(S, null, 1)); await nav.close();
