# Protocole : fiche produit WooCommerce, galerie masquée jusqu'au JavaScript et scripts de Stripe page par page

Écrit le 2026-12-22, avant les séries.

## Questions

1. **Scripts de Stripe** (extension WooCommerce Stripe Gateway 11.3.0) : sur quelles pages `stripe.js` et les scripts de
   l'extension sont-ils appelés, selon les emplacements des boutons express et les deux filtres
   `wc_stripe_load_scripts_on_…_page_when_prbs_disabled` ?
2. **Webhook** : que répond la boutique à un événement sans signature, mal signé, bien signé ?
3. **Galerie** : le gabarit classique de WooCommerce pose `opacity: 0` sur la galerie jusqu'au passage de son script. Quel
   effet sur le LCP d'une fiche produit, et que rend une règle CSS qui l'affiche tout de suite ?

## Montage

- `monter.sh` : WordPress 7.2 (PHP 8.4), MariaDB 11.8, WooCommerce 11.4.1, Storefront 4.6.2 (galerie avec zoom, carrousel
  et visionneuse), requêtes HTTP sortantes bloquées (`WP_HTTP_BLOCK_EXTERNAL`), clés Stripe factices en mode test, un
  produit simple avec une image principale et trois images de galerie (images synthétiques de 1 600 px), panier et
  commande en codes courts.
- `scripts.py` (essai) : HTML servi à un visiteur neuf (accueil, boutique, fiche produit) puis avec un article au panier
  (panier, commande) ; relevé des `<script src>`, des préconnexions et des préchargements. Quatre états : extension
  désactivée, boutons aux emplacements par défaut, boutons sans aucun emplacement, sans emplacement et avec les deux
  filtres à `false`. Puis quatre envois au webhook.
- `affichage.mjs` (essai, ajouté après le premier relevé) : galerie avec et sans son script, un passage par cas, sans mesure de temps.
- `lcp.mjs` (mesure de temps) : Chrome sans interface, 412 × 823, cache coupé, processeur ×4, réseau 1,6 Mbit/s et 150 ms
  d'aller-retour, dix passages par variante, variantes à tour de rôle. Variantes : gabarit d'origine ; règle
  `.woocommerce-product-gallery{opacity:1!important}` en ligne dans le `<head>` ; témoin sans `opacity` dans le gabarit
  (attribut `style` retiré du HTML servi). Extension Stripe désactivée.

## Attendus

1. `stripe.js` sur la fiche produit et le panier même sans bouton express, sauf filtre ; jamais sur l'accueil.
2. 204 pour une requête non signée ou mal signée (lu dans le code), 200 pour une requête bien signée.
3. LCP retardé jusqu'à l'exécution du script de galerie ; la règle CSS ramène au temps de l'image.

## Limites

- Aucun compte Stripe : les boutons ne s'affichent pas réellement, seul l'appel des scripts est relevé.
- Un seul thème ; un thème de blocs a une autre galerie. Bridage générique, non calibré : on compare des variantes entre
  elles, pas à un appareil réel.
