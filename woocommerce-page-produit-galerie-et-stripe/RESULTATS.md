# Résultats : scripts de Stripe page par page, webhook et galerie de la fiche produit

WordPress 7.2, WooCommerce 11.4.1, WooCommerce Stripe Gateway 11.3.0, Storefront 4.6.2. Protocole : `PROTOCOLE.md`.

## Scripts de Stripe

Série `scripts-2026-12-22T11-47.json`. Scripts appelés par le HTML servi.

| Réglage | accueil | boutique | fiche produit | panier | commande |
|---|---|---|---|---|---|
| extension désactivée | aucun | aucun | aucun | aucun | aucun |
| emplacements par défaut | aucun | aucun | `stripe.js`, `express-checkout.js` | `stripe.js`, `express-checkout.js` | `stripe.js`, `upe-classic.js` |
| aucun emplacement | aucun | aucun | `stripe.js` | `stripe.js` | `stripe.js`, `upe-classic.js` |
| aucun emplacement, filtres à false | aucun | aucun | aucun | aucun | `stripe.js`, `upe-classic.js` |

HTML ajouté par l'extension, emplacements par défaut (octets, avant compression) : accueil 0, boutique 0, fiche produit 21229, panier 21140, commande 22269.
Préconnexions et préchargements ajoutés, emplacements par défaut : accueil 0, boutique 0, fiche produit 5, panier 5, commande 0.

## Webhook

| Envoi | Réponse |
|---|---|
| sans signature | 204 |
| signé avec un autre secret | 204 |
| signé il y a dix minutes | 204 |
| bien signé | 200 |

## Affichage de la galerie

Série `affichage-2026-12-22T11-59.json`, HeadlessChrome/159.0.8154.59, écran de 412 × 823, sans bridage. « bloqué » : `single-product.min.js` n'arrive jamais.

| Variante | Script | Opacité | Images affichées | Hauteur (px) | Carrousel | Élément LCP | CLS |
|---|---|---|---|---|---|---|---|
| origine | bloqué | 0 | 4 sur 4 | 1467 | non | NAV | 0 |
| origine | exécuté | 1 | 4 sur 4 | 471 | oui | NAV | 0 |
| css | bloqué | 1 | 4 sur 4 | 1467 | non | IMG banc-0-768x768.jpg | 0 |
| css | exécuté | 1 | 4 sur 4 | 471 | oui | IMG banc-0-768x768.jpg | 0 |
| css, images suivantes cachées | bloqué | 1 | 1 sur 4 | 367 | non | IMG banc-0-768x768.jpg | 0 |
| css, images suivantes cachées | exécuté | 1 | 4 sur 4 | 471 | oui | IMG banc-0-768x768.jpg | 0 |
| sans zoom, carrousel ni visionneuse | bloqué | 0 | 4 sur 4 | 667 | non | NAV | 0 |
| sans zoom, carrousel ni visionneuse | exécuté | 1 | 4 sur 4 | 667 | non | IMG banc-0-768x768.jpg | 0 |

## Élément LCP sous bridage

Série `elements-bride-2026-12-22T13-08.json`, HeadlessChrome/159.0.8154.59, réseau 1,6 Mbit/s et 150 ms, processeur ×8, un passage par cas. Éléments seulement : aucun temps, le processeur était occupé.

| Variante | Opacité à la première image | Candidats successifs | Élément retenu |
|---|---|---|---|
| origine | 0 | NAV, banc-0-768x768.jpg | banc-0-768x768.jpg |
| css | 1 | NAV, banc-0-768x768.jpg | banc-0-768x768.jpg |
| css2 | 1 | BUTTON, H1, banc-0-768x768.jpg | banc-0-768x768.jpg |
| sans-opacite | 1 | BUTTON, DIV, NAV, banc-0-768x768.jpg | banc-0-768x768.jpg |

## LCP

Aucun temps publié : premier lancement refusé (processeur occupé), second arrêté par le témoin positif (HTML lu avant la fin de la galerie). Abandonné après deux essais.
