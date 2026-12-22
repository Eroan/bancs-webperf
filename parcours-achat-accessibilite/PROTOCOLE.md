# Protocole : parcours d'achat au clavier et sous axe-core, thèmes d'origine

## Question

Avec le thème livré par l'éditeur, que se passe-t-il au clavier et pour une aide technique quand on choisit une variante, qu'on ajoute au panier et qu'on
ouvre le panier ? Quels défauts axe-core relève-t-il sur la fiche produit, la liste et le panier ?

## Montage

- **WooCommerce** : boutique locale jetable (WordPress Playground, `blueprint.json`), thème Storefront, un produit simple et un produit à variantes.
- **Shopify** : démonstration publique du thème Dawn (`theme-dawn-demo.myshopify.com`).
- **PrestaShop** : démonstration publique (`demo.prestashop.com`), instance créée par le site à la visite.
- `banc.mjs` : Chrome sans fenêtre. Pour chaque boutique : trois premiers Tab, axe-core sur la fiche produit, ajout au panier par la touche Entrée, élément
  actif, dialogues visibles, texte écrit dans les régions annoncées, quatre Tab, Échap.
- Mouvement réduit émulé : sans lui, un texte en cours d'apparition est compté à tort en contraste insuffisant.
- Aucun champ rempli, aucune commande passée, aucun compte créé. Une seule visite par démonstration publique.

## Limites

Une version par boutique, à une date : les démonstrations publiques changent sans prévenir. Un texte écrit dans une région annoncée n'est pas une annonce
entendue. Le tunnel de commande de Shopify et de PrestaShop n'est pas relevé.
