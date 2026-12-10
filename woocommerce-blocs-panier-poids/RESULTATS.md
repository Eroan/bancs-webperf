# Résultats : poids JavaScript des pages panier et commande de WooCommerce 11.3.1, WordPress 7.1.5 contre 7.2.0

Série `serie-2026-12-10T17-28`. Protocole : `PROTOCOLE.md`. Images : mariadb:11.8 mariadb@sha256:f16d7a344413e519dff518f27bdb221388f84b0d274c97c4fb5f2cb0dc1b34fa; wordpress:7.1.5-php8.4-apache wordpress@sha256:7aa67f566e296026d1c318fd052d8d32dca54382cf834a8083c147a5ecc53f23; wordpress:7.2.0-php8.4-apache wordpress@sha256:9e466815ccce52582af902d0d3807555b50f3cbbaea0b3add2866d8a9f6a010a; wordpress:cli-php8.4 wordpress@sha256:c33cbd5fa6508a6515c57d6851edf15c3bf54583d41bb32c79190d2bf269534a.

Installation `installation-7.1.5.txt` :

```
WordPress 7.1.5 WooCommerce 11.3.1 coming_soon=no
produit=11 pages_blocs=6,7 pages_codes_courts=12,13
components.min.js Content-Encoding: gzip
components.min.js Content-Type: text/javascript
7.1.5 storefront 4.6.2 blocs panier=/cart/ commande=/checkout/
7.1.5 storefront 4.6.2 codes-courts panier=/panier-cc/ commande=/commande-cc/
7.1.5 twentytwentyfive 1.5 blocs panier=/cart/ commande=/checkout/
7.1.5 twentytwentyfive 1.5 codes-courts panier=/panier-cc/ commande=/commande-cc/
```

Installation `installation-7.2.0.txt` :

```
WordPress 7.2 WooCommerce 11.3.1 coming_soon=no
produit=11 pages_blocs=6,7 pages_codes_courts=12,13
components.min.js Content-Encoding: gzip
components.min.js Content-Type: text/javascript
7.2.0 storefront 4.6.2 blocs panier=/cart/ commande=/checkout/
7.2.0 storefront 4.6.2 codes-courts panier=/panier-cc/ commande=/commande-cc/
7.2.0 twentytwentyfive 1.6 blocs panier=/cart/ commande=/checkout/
7.2.0 twentytwentyfive 1.6 codes-courts panier=/panier-cc/ commande=/commande-cc/
```

Navigateur : HeadlessChrome/159.0.8154.59 (sans affichage), 3 passages par configuration, cache coupé. Charge au départ : inactivité médiane 83.5 %. Ko = 1 024 octets ; « gzip » = `encodedBodySize`, « décodé » = `decodedBodySize` (Resource Timing).

## Scripts par page (premier passage ; passages identiques : voir « Stabilité »)

« Exécutés » : scripts chargés par la page (initiateur autre que `link`), chemins uniques. « Préchargés » : fichiers demandés par un `<link rel=prefetch|preload|modulepreload>` et non exécutés sur la page. Cache coupé, un fichier préchargé puis exécuté sur la même page n'est compté qu'une fois.

| WordPress | Thème | Mode | Page | Statut | Exécutés | Ko gzip | Ko décodés | Préchargés | Ko gzip | Ko décodés | `components.min.js` (octets, initiateur) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1.5 | storefront | blocs | panier (`/cart/`) | 200 | 68 | 715 | 2 240 | 1 | 15 | 61 | 836689 (script), 836689 (link) |
| 7.1.5 | storefront | blocs | commande (`/checkout/`) | 200 | 68 | 720 | 2 267 | 2 | 13 | 48 | 836689 (link), 836689 (script) |
| 7.1.5 | storefront | blocs | article (`/hello-world/`) | 200 | 15 | 57 | 168 | 52 | 653 | 2 066 | 836689 (link) |
| 7.1.5 | storefront | codes-courts | panier (`/panier-cc/`) | 200 | 18 | 82 | 257 | 0 | 0 | 0 | absent |
| 7.1.5 | storefront | codes-courts | commande (`/commande-cc/`) | 200 | 19 | 86 | 271 | 0 | 0 | 0 | absent |
| 7.1.5 | storefront | codes-courts | article (`/hello-world/`) | 200 | 15 | 57 | 168 | 0 | 0 | 0 | absent |
| 7.1.5 | twentytwentyfive | blocs | panier (`/cart/`) | 200 | 62 | 704 | 2 187 | 1 | 15 | 61 | 836689 (script), 836689 (link) |
| 7.1.5 | twentytwentyfive | blocs | commande (`/checkout/`) | 200 | 58 | 688 | 2 153 | 2 | 13 | 48 | 836689 (script), 836689 (link) |
| 7.1.5 | twentytwentyfive | blocs | article (`/hello-world/`) | 200 | 18 | 84 | 240 | 51 | 652 | 2 061 | 836689 (link) |
| 7.1.5 | twentytwentyfive | codes-courts | panier (`/panier-cc/`) | 200 | 16 | 96 | 296 | 0 | 0 | 0 | absent |
| 7.1.5 | twentytwentyfive | codes-courts | commande (`/commande-cc/`) | 200 | 14 | 83 | 264 | 0 | 0 | 0 | absent |
| 7.1.5 | twentytwentyfive | codes-courts | article (`/hello-world/`) | 200 | 18 | 84 | 240 | 0 | 0 | 0 | absent |
| 7.2.0 | storefront | blocs | panier (`/cart/`) | 200 | 68 | 869 | 3 418 | 1 | 15 | 61 | 1805380 (link), 1805380 (script) |
| 7.2.0 | storefront | blocs | commande (`/checkout/`) | 200 | 68 | 874 | 3 444 | 2 | 14 | 49 | 1805380 (link), 1805380 (script) |
| 7.2.0 | storefront | blocs | article (`/hello-world/`) | 200 | 14 | 54 | 152 | 52 | 806 | 3 238 | 1805380 (link) |
| 7.2.0 | storefront | codes-courts | panier (`/panier-cc/`) | 200 | 17 | 78 | 241 | 0 | 0 | 0 | absent |
| 7.2.0 | storefront | codes-courts | commande (`/commande-cc/`) | 200 | 18 | 82 | 255 | 0 | 0 | 0 | absent |
| 7.2.0 | storefront | codes-courts | article (`/hello-world/`) | 200 | 14 | 54 | 152 | 0 | 0 | 0 | absent |
| 7.2.0 | twentytwentyfive | blocs | panier (`/cart/`) | 200 | 62 | 859 | 3 369 | 1 | 15 | 61 | 1805380 (script), 1805380 (link) |
| 7.2.0 | twentytwentyfive | blocs | commande (`/checkout/`) | 200 | 58 | 841 | 3 331 | 2 | 14 | 49 | 1805380 (script), 1805380 (link) |
| 7.2.0 | twentytwentyfive | blocs | article (`/hello-world/`) | 200 | 17 | 81 | 227 | 51 | 804 | 3 233 | 1805380 (link) |
| 7.2.0 | twentytwentyfive | codes-courts | panier (`/panier-cc/`) | 200 | 15 | 94 | 283 | 0 | 0 | 0 | absent |
| 7.2.0 | twentytwentyfive | codes-courts | commande (`/commande-cc/`) | 200 | 13 | 79 | 247 | 0 | 0 | 0 | absent |
| 7.2.0 | twentytwentyfive | codes-courts | article (`/hello-world/`) | 200 | 17 | 81 | 227 | 0 | 0 | 0 | absent |

## Stabilité

24/24 couples configuration-page donnent le même nombre de scripts et les mêmes octets aux 3 passages.

## Témoins

| Témoin | Verdict |
|---|---|
| 7.1.5 storefront blocs panier | passé |
| 7.1.5 storefront blocs commande | passé |
| 7.1.5 storefront blocs article | passé |
| 7.1.5 storefront codes-courts panier | passé |
| 7.1.5 storefront codes-courts commande | passé |
| 7.1.5 storefront codes-courts article | passé |
| 7.1.5 twentytwentyfive blocs panier | passé |
| 7.1.5 twentytwentyfive blocs commande | passé |
| 7.1.5 twentytwentyfive blocs article | passé |
| 7.1.5 twentytwentyfive codes-courts panier | passé |
| 7.1.5 twentytwentyfive codes-courts commande | passé |
| 7.1.5 twentytwentyfive codes-courts article | passé |
| 7.2.0 storefront blocs panier | passé |
| 7.2.0 storefront blocs commande | passé |
| 7.2.0 storefront blocs article | passé |
| 7.2.0 storefront codes-courts panier | passé |
| 7.2.0 storefront codes-courts commande | passé |
| 7.2.0 storefront codes-courts article | passé |
| 7.2.0 twentytwentyfive blocs panier | passé |
| 7.2.0 twentytwentyfive blocs commande | passé |
| 7.2.0 twentytwentyfive blocs article | passé |
| 7.2.0 twentytwentyfive codes-courts panier | passé |
| 7.2.0 twentytwentyfive codes-courts commande | passé |
| 7.2.0 twentytwentyfive codes-courts article | passé |

## Écart WordPress 7.2.0 moins 7.1.5, scripts exécutés

| Thème | Mode | Page | Scripts | Ko gzip | Ko décodés | Écart décodé |
|---|---|---|---|---|---|---|
| storefront | blocs | panier | 68 → 68 | 715 → 869 | 2 240 → 3 418 | +1 178 Ko (+52.6 %) |
| storefront | blocs | commande | 68 → 68 | 720 → 874 | 2 267 → 3 444 | +1 178 Ko (+51.9 %) |
| storefront | blocs | article | 15 → 14 | 57 → 54 | 168 → 152 | -17 Ko (-9.9 %) |
| storefront | codes-courts | panier | 18 → 17 | 82 → 78 | 257 → 241 | -17 Ko (-6.4 %) |
| storefront | codes-courts | commande | 19 → 18 | 86 → 82 | 271 → 255 | -17 Ko (-6.1 %) |
| storefront | codes-courts | article | 15 → 14 | 57 → 54 | 168 → 152 | -17 Ko (-9.9 %) |
| twentytwentyfive | blocs | panier | 62 → 62 | 704 → 859 | 2 187 → 3 369 | +1 182 Ko (+54.0 %) |
| twentytwentyfive | blocs | commande | 58 → 58 | 688 → 841 | 2 153 → 3 331 | +1 178 Ko (+54.7 %) |
| twentytwentyfive | blocs | article | 18 → 17 | 84 → 81 | 240 → 227 | -13 Ko (-5.4 %) |
| twentytwentyfive | codes-courts | panier | 16 → 15 | 96 → 94 | 296 → 283 | -13 Ko (-4.4 %) |
| twentytwentyfive | codes-courts | commande | 14 → 13 | 83 → 79 | 264 → 247 | -17 Ko (-6.3 %) |
| twentytwentyfive | codes-courts | article | 18 → 17 | 84 → 81 | 240 → 227 | -13 Ko (-5.4 %) |

## Scripts exécutés qui changent entre 7.1.5 et 7.2.0 (Storefront)

| Mode | Page | Fichier | Octets décodés 7.1.5 | Octets décodés 7.2.0 |
|---|---|---|---|---|
| blocs | panier | `components.min.js` | 836689 | 1805380 |
| blocs | panier | `notices.min.js` | 3947 | 219239 |
| blocs | panier | `theme.min.js` | 61144 | 72428 |
| blocs | panier | `jquery-migrate.min.js` | 13577 | 19346 |
| blocs | panier | `moment.min.js` | 58812 | 60798 |
| blocs | panier | `rich-text.min.js` | 43182 | 44489 |
| blocs | panier | `url.min.js` | 10423 | 9185 |
| codes-courts | article | `wp-emoji-release.min.js` | 22752 | absent |
| codes-courts | article | `jquery-migrate.min.js` | 13577 | 19346 |

## Attendus du protocole

| Attendu | Verdict |
|---|---|
| storefront blocs panier : + 900 Ko décodés au moins | conforme |
| storefront blocs commande : + 900 Ko décodés au moins | conforme |
| storefront blocs article : inchangé à 5 % près | NON conforme |
| storefront codes-courts panier : inchangé à 5 % près | NON conforme |
| storefront codes-courts commande : inchangé à 5 % près | NON conforme |
| storefront codes-courts article : inchangé à 5 % près | NON conforme |
| twentytwentyfive blocs panier : + 900 Ko décodés au moins | conforme |
| twentytwentyfive blocs commande : + 900 Ko décodés au moins | conforme |
| twentytwentyfive blocs article : inchangé à 5 % près | NON conforme |
| twentytwentyfive codes-courts panier : inchangé à 5 % près | conforme |
| twentytwentyfive codes-courts commande : inchangé à 5 % près | NON conforme |
| twentytwentyfive codes-courts article : inchangé à 5 % près | NON conforme |
