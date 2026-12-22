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
- `lcp.mjs` (mesure de temps, révisé le 2026-12-22 avant sa première série) : Chrome sans interface, 412 × 823, cache coupé,
  réseau 1,6 Mbit/s et 150 ms d'aller-retour, processeur bridé au taux donné par `calibrage.mjs` (indice de Lighthouse proche de
  460), dix passages par variante, à tour de rôle. Quatre variantes : gabarit d'origine ; règle d'opacité en ligne dans le
  `<head>` ; la même avec les images suivantes cachées ; attribut `style` retiré du HTML. On relève le LCP et, à chaque image
  affichée par le navigateur, l'instant où l'image principale est chargée puis celui où la galerie est à opacité pleine : l'essai
  d'affichage a montré que le LCP du gabarit d'origine peut ne pas porter sur l'image. Extension Stripe non activée.
- Témoin positif, à chaque passage : l'opacité (0 ou 1), le nombre d'images affichées et l'attribut `style`, lus à la première
  image où la galerie existe, sont ceux de la variante, et le carrousel est en place à la fin. Sinon sortie 4, sans résultat.
- État au 2026-12-22 : série non aboutie en deux essais. Le premier a été refusé (processeur occupé) ; au second, le témoin a lu
  la galerie au troisième tour de la variante d'origine, avant que le navigateur ait reçu ses quatre images. `lcp.mjs` attend
  depuis les quatre images avant de lire le témoin ; cette correction n'a pas été rejouée. L'essai d'un passage fait
  avant (éléments LCP seulement) est dans `brut/elements-bride-…json`.

## Attendus

1. `stripe.js` sur la fiche produit et le panier même sans bouton express, sauf filtre ; jamais sur l'accueil.
2. 204 pour une requête non signée ou mal signée (lu dans le code), 200 pour une requête bien signée.
3. LCP retardé jusqu'à l'exécution du script de galerie ; la règle CSS ramène au temps de l'image.

## Limites

- Aucun compte Stripe : les boutons ne s'affichent pas réellement, seul l'appel des scripts est relevé.
- Un seul thème ; un thème de blocs a une autre galerie. Bridage générique, non calibré : on compare des variantes entre
  elles, pas à un appareil réel.
