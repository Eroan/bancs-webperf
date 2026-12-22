# Protocole : poids JavaScript des pages panier et commande de WooCommerce, en blocs et en codes courts, sous WordPress 7.1.5 et 7.2.0

Écrit le 2026-12-10, avant la série. Banc précédent non publié : 2026-10-17, WooCommerce 11.2.1, WordPress 7.1.3,
Storefront 4.6.2, Chrome 155 ; repris dans la fiche du wiki `woocommerce-blocs-panier-commande-ou-codes-courts-poids-javascript`
(page panier en blocs : 68 scripts, 737 Ko gzip, 2 236 Ko décompressés ; en codes courts : 19 scripts, 88 Ko gzip,
257 Ko).

## Question

Les blocs Panier et Commande dépendent de `wp-notices`. Dans les manifestes de dépendances de WordPress
(`wp-includes/assets/script-loader-packages.php`), `wp-notices` dépend de `wp-data` seul en 6.9, de `react-jsx-runtime`,
`wp-components` et `wp-data` en 7.1.3, et de quatorze paquets en 7.2 (dont `wp-components`, `wp-compose`,
`wp-private-apis`, `wp-theme`). Le fichier `wp-includes/js/dist/components.min.js` passe de 836 689 octets (7.1.3) à
1 805 380 octets (7.2), lus le 2026-12-10 sur `core.svn.wordpress.org`. WordPress 7.2.0 (sortie le 2026-12-08)
alourdit-il le JavaScript des pages panier et commande en blocs, toutes choses égales par ailleurs, et les pages en
codes courts ou sans produit restent-elles inchangées ?

## Montage

- Docker, conteneurs préfixés `banc-wcbp-` sur un réseau dédié, supprimés à la fin de chaque version :
  `wordpress:7.1.5-php8.4-apache` puis `wordpress:7.2.0-php8.4-apache`, `mariadb:11.8`, `wordpress:cli-php8.4`.
- Par version de WordPress : installation neuve (`wp core install`), WooCommerce 11.3.1 et Storefront 4.6.2 installés
  depuis les archives de wordpress.org (empreintes dans `vendor/SHA256SUMS-zips`), `WC_Install::install()` puis
  `WC_Install::newly_installed()` (ce que ferait la première visite de l'administration), boutique lancée
  (`woocommerce_coming_soon` = `no`). Un produit simple à 10 €. Deux pages en codes courts créées à côté des pages en
  blocs de WooCommerce : `panier-cc` (`[woocommerce_cart]`) et `commande-cc` (`[woocommerce_checkout]`).
- Quatre configurations par version, dans cet ordre : Storefront en blocs, Storefront en codes courts, Twenty
  Twenty-Five en blocs, Twenty Twenty-Five en codes courts. « Codes courts » : les options `woocommerce_cart_page_id`
  et `woocommerce_checkout_page_id` pointent vers `panier-cc` et `commande-cc` ; « blocs » : vers les pages créées par
  WooCommerce.
- `banc.mjs` : `chrome-headless-shell` 159.0.8154.59, navigateur et profil neufs à chaque passage, cache du navigateur
  coupé (`Network.setCacheDisabled`) ; ajoute le produit au panier (`/?add-to-cart=<id>`), puis ouvre la page panier,
  la page commande et l'article « Hello world! » ; sur chacune, attend `load` puis 3 s, et relève par Resource Timing
  chaque ressource dont le chemin finit par `.js` (nombre, `encodedBodySize`, `decodedBodySize`), plus le code HTTP du
  document et des marqueurs du HTML. 3 passages par configuration (les octets ne varient pas d'un passage à l'autre ;
  les passages servent de témoin de stabilité).
- Banc de poids, sans mesure de durée : charge relevée au départ, pas gardée. Port remplacé par `<port>` dans le brut.
  `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Page | WordPress 7.1.5 | WordPress 7.2.0 |
|---|---|---|
| Panier et commande en blocs (Storefront) | proche du banc d'octobre (environ 68 scripts, 2 200 à 2 300 Ko décompressés) | plus lourde d'au moins 900 Ko décompressés (écart de `components.min.js`, 968 691 octets), nombre de scripts égal ou supérieur |
| Panier et commande en codes courts | environ 19 scripts, 250 à 280 Ko décompressés | inchangée à 5 % près (aucun paquet `wp-*` des blocs) |
| Article « Hello world! » | inchangé entre les deux versions à 5 % près | idem |

## Témoins

- Documents servis en 200 ; page en blocs : `wp-block-woocommerce-cart` ou `wp-block-woocommerce-checkout` dans le HTML ;
  page en codes courts : `woocommerce-cart-form` (panier) ou `woocommerce-checkout` (formulaire `name="checkout"`) dans
  le HTML et aucun bloc panier ou commande.
- Panier non vide : le HTML de la page panier contient « Produit du banc ».
- `components.min.js` présent dans les ressources de la page panier en blocs, absent des pages en codes courts ; sa taille
  décodée égale à la taille du fichier de la version (836 689 ou 1 805 380 octets).
- Compression : la réponse de `components.min.js` porte `Content-Encoding: gzip` (relevé par `curl`).
- Versions relevées dans `installation-<version>.txt` (WordPress, WooCommerce, thème actif à chaque configuration).

## Limites

- Apache de l'image officielle, gzip par `mod_deflate` à son réglage par défaut : un serveur en Brotli ou à un autre
  niveau change les octets transférés, pas les octets décodés.
- Aucune extension de paiement ou de livraison : une boutique réelle en ajoute.
- Poids seulement : le coût d'analyse et d'exécution sur mobile n'est pas mesuré ici.

## Écarts

- **Série `serie-2026-12-10T17-20-prefetch-compte-deux-fois`** (gardée, avec sa première synthèse
  `RESULTATS-premiere-synthese.md`) : la page panier en blocs y compte 118 scripts, dont 49 chemins en double, et l'article
  « Hello world! » 67 scripts dont `components.min.js`, en mode blocs seulement. Lu dans le brut : panier non vide et pages
  panier et commande en blocs, WooCommerce pose sur les autres pages des `<link>` de préchargement des scripts des blocs
  Panier et Commande (`cart-frontend.js`, `checkout-frontend.js` et leurs dépendances `wp-*`). Cache du navigateur coupé,
  chaque fichier préchargé puis exécuté sur la page panier est téléchargé deux fois, et l'article télécharge les scripts
  préchargés sans les exécuter. Le relevé ne gardait pas le type d'initiateur : impossible de séparer les deux après coup.
- **Correction du relevé, avant la série suivante** : `banc.mjs` garde `initiatorType` de chaque entrée et la liste des
  `<link rel=prefetch|preload|modulepreload>` du document ; `synthese.py` compte à part les scripts exécutés (chemins
  uniques, initiateur autre que `link`) et les fichiers seulement préchargés. Les attendus portent sur les scripts
  exécutés, comme l'écrivait la question ; le préchargement est rapporté à côté, sans attendu écrit avant la série.
