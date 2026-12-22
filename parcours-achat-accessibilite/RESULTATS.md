# Résultats : parcours d'achat au clavier, thèmes d'origine

Série : `serie-2026-12-22.json`, 2026-12-22T12:05 UTC, Chrome 159.0.8154.113, axe-core 4.14.1, 1280 × 900, mouvement réduit.

## shopify-dawn

- Version relevée : Dawn 15.0.0.
- Trois premiers Tab de la fiche produit : `a « Skip to content » contour:none+ombre` → `a « » contour:solid+ombre` → `summary#HeaderMenu-bags[role=button] « Bags » contour:solid+ombre`.

### Ajout depuis la fiche produit, par la touche Entrée

| Relevé | Valeur |
|---|---|
| Élément actif ensuite | `div#cart-notification[role=dialog] « Item added to your cart » contour:solid+ombre` |
| Page | `/products/bo-ivy-black` |
| Dialogues visibles | `div#cart-notification role=dialog modal=true nom=Item added to your cart` |
| Texte écrit dans une région annoncée | aucun |
| Quatre Tab suivants | `button « Close » contour:solid+ombre`<br>`a#cart-notification-button « View cart (1) » contour:none+ombre`<br>`button « Check out » contour:none+ombre`<br>`button « Continue shopping » contour:solid+ombre` |
| Après Échap | `button#ProductSubmitButton-template--15968258293849__main « Add to cart » contour:none+ombre`, dialogues : 0 |

### Règles axe-core en erreur

| Page | Règle | Éléments | Exemple |
|---|---|---|---|
| produit | aucune | 0 |  |
| liste | aucune | 0 |  |
| panier | aucune | 0 |  |

## prestashop

- Version relevée : hummingbird.
- Trois premiers Tab de la fiche produit : `a « Skip to main content » contour:none+ombre` → `a « Contactez-nous » contour:auto` → `select « Change language » contour:none+ombre`.

### Ajout depuis la fiche produit, par la touche Entrée

| Relevé | Valeur |
|---|---|
| Élément actif ensuite | `div#blockcart-modal[role=dialog] «  Added to your cart T-shirt imprimé colibri has b » contour:none` |
| Page | `/fr/1-1-hummingbird-printed-t-shirt.html` |
| Dialogues visibles | `div#blockcart-modal role=dialog modal=true nom= Added to your cart` |
| Texte écrit dans une région annoncée | `status :`<br>`status : T-shirt imprimé colibri has been added to your cart.` |
| Quatre Tab suivants | `button « Fermer » contour:none+ombre`<br>`button « Continuer mes achats » contour:none+ombre`<br>`a « Commander » contour:none+ombre`<br>`button « Fermer » contour:none+ombre` |
| Après Échap | `button « Add to cart T-shirt imprimé colibri » contour:none+ombre`, dialogues : 0 |

### Règles axe-core en erreur

| Page | Règle | Éléments | Exemple |
|---|---|---|---|
| accueil | label-content-name-mismatch | 1 | `<a href="https://instance.demo.prestashop.com/fr/19-customizable-mug.html" class="product-miniature__details btn btn-outline-primary" aria-label="See deta` |
| accueil | link-name | 1 | `<a class="banner d-block text-center" href="https://instance.demo.prestashop.com/fr/" title=""> <img src="https://instance.demo.prestashop.c` |
| accueil | region | 1 | `<a class="visually-hidden-focusable btn btn-primary back-to-top-link" href="#back-to-top">Retour en haut</a>` |
| produit | label-content-name-mismatch | 1 | `<button class="product__add-to-cart-button btn btn-primary" data-button-action="add-to-cart" type="submit" data-ps-ref="add-to-cart" aria-label="Add to cart T-s` |
| produit | region | 1 | `<a class="visually-hidden-focusable btn btn-primary back-to-top-link" href="#back-to-top">Retour en haut</a>` |
| panier | label-content-name-mismatch | 2 | `<a class="header-block__action-btn pe-md-0" rel="nofollow" href="//instance.demo.prestashop.com/fr/panier?action=show" aria-label="Voir le panier (1 produ` |
| panier | region | 1 | `<a class="visually-hidden-focusable btn btn-primary back-to-top-link" href="#back-to-top">Retour en haut</a>` |

## woocommerce

- Version relevée : WordPress 7.2 ; WooCommerce 11.4.1.
- Trois premiers Tab de la fiche produit : `a « Aller à la navigation » contour:none+ombre` → `a « Aller au contenu » contour:none+ombre` → `a « My WordPress Website » contour:solid`.
- Variante choisie, régions modifiées : `alert :` ; `status :` ; `alert :`.

### Ajout depuis la fiche produit, par la touche Entrée

| Relevé | Valeur |
|---|---|
| Élément actif ensuite | `div[role=alert] « «Maillot» a été ajouté à votre panier. Voir le pan » contour:auto` |
| Page | `/product/maillot/` |
| Dialogues visibles | aucun |
| Texte écrit dans une région annoncée | `alert : «Maillot» a été ajouté à votre panier. Voir le panier`<br>`alert :`<br>`status :` |
| Quatre Tab suivants | `a « Voir le panier » contour:solid`<br>`a[role=button] « Voir la galerie d’images en plein écran » contour:solid`<br>`select#taille « Taille » contour:auto`<br>`a « Effacer les options » contour:solid` |
| Après Échap | `a « Effacer les options » contour:solid`, dialogues : 0 |

### Ajout depuis la liste, par la touche Entrée

| Relevé | Valeur |
|---|---|
| Élément actif ensuite | `a[role=button] « Ajouter au panier : “Tasse” » contour:solid` |
| Page | `/shop/` |
| Dialogues visibles | aucun |
| Texte écrit dans une région annoncée | `status : « Tasse » a été ajouté à votre panier` |
| Quatre Tab suivants | `a « Voir le panier » contour:solid`<br>`select « Commande » contour:auto`<br>`input#wp-block-search__input-3 « Rechercher » contour:solid+ombre`<br>`button « Rechercher » contour:solid` |
| Après Échap | `button « Rechercher » contour:solid`, dialogues : 0 |

### Règles axe-core en erreur

| Page | Règle | Éléments | Exemple |
|---|---|---|---|
| produit | color-contrast | 1 | `<span class="count">0 article</span>` |
| produit | landmark-unique | 1 | `<form role="search" method="get" class="woocommerce-product-search" action="http://127.0.0.1:9471/">` |
| produit | region | 1 | `<section class="storefront-sticky-add-to-cart">` |
| liste | color-contrast | 1 | `<span class="count">1 article</span>` |
| liste | label-content-name-mismatch | 1 | `<a href="http://127.0.0.1:9471/product/maillot/" aria-describedby="woocommerce_loop_add_to_cart_link_describedby_11" data-quantity="1" class="button product_typ` |
| liste | landmark-unique | 1 | `<form role="search" method="get" class="woocommerce-product-search" action="http://127.0.0.1:9471/">` |
| panier | color-contrast | 1 | `<span class="count">2 articles</span>` |
| panier | landmark-unique | 1 | `<form role="search" method="get" class="woocommerce-product-search" action="http://127.0.0.1:9471/">` |
| commande | color-contrast | 1 | `<span class="count">2 articles</span>` |
| commande | landmark-unique | 1 | `<form role="search" method="get" class="woocommerce-product-search" action="http://127.0.0.1:9471/">` |
| commande | region | 1 | `<p id="a11y-speak-intro-text" class="a11y-speak-intro-text" style="position:absolute;margin:-1px;padding:0;height:1px;width:1px;overflow:hidden;clip-path:inset(` |

## Contrastes de Dawn, selon les animations

| Page | Sans mouvement réduit | Avec mouvement réduit |
|---|---|---|
| produit | 9 | 0 |
| liste | 15 | 0 |
| panier | 8 | 0 |
