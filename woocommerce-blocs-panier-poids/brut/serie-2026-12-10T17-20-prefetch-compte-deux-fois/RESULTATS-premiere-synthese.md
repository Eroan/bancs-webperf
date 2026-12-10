# Résultats : poids JavaScript des pages panier et commande de WooCommerce 11.3.1, WordPress 7.1.5 contre 7.2.0

Série `serie-2026-12-10T17-20`. Protocole : `PROTOCOLE.md`. Images : mariadb:11.8 mariadb@sha256:f16d7a344413e519dff518f27bdb221388f84b0d274c97c4fb5f2cb0dc1b34fa; wordpress:7.1.5-php8.4-apache wordpress@sha256:7aa67f566e296026d1c318fd052d8d32dca54382cf834a8083c147a5ecc53f23; wordpress:7.2.0-php8.4-apache wordpress@sha256:9e466815ccce52582af902d0d3807555b50f3cbbaea0b3add2866d8a9f6a010a; wordpress:cli-php8.4 wordpress@sha256:c33cbd5fa6508a6515c57d6851edf15c3bf54583d41bb32c79190d2bf269534a.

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

Navigateur : HeadlessChrome/159.0.8154.59 (sans affichage), 3 passages par configuration, cache coupé. Charge au départ : inactivité médiane 79.8 %. Ko = 1 024 octets ; « gzip » = `encodedBodySize`, « décodé » = `decodedBodySize` (Resource Timing).

## Scripts par page (premier passage ; passages identiques : voir « Stabilité »)

| WordPress | Thème | Mode | Page | Statut | Scripts | Ko gzip | Ko décodés | `components.min.js` (octets) |
|---|---|---|---|---|---|---|---|---|
| 7.1.5 | storefront | blocs | panier (`/cart/`) | 200 | 118 | 1 355 | 4 258 | 836689, 836689 |
| 7.1.5 | storefront | blocs | commande (`/checkout/`) | 200 | 119 | 1 359 | 4 272 | 836689, 836689 |
| 7.1.5 | storefront | blocs | article (`/hello-world/`) | 200 | 67 | 711 | 2 234 | 836689 |
| 7.1.5 | storefront | codes-courts | panier (`/panier-cc/`) | 200 | 18 | 82 | 257 | absent |
| 7.1.5 | storefront | codes-courts | commande (`/commande-cc/`) | 200 | 19 | 86 | 271 | absent |
| 7.1.5 | storefront | codes-courts | article (`/hello-world/`) | 200 | 15 | 57 | 168 | absent |
| 7.1.5 | twentytwentyfive | blocs | panier (`/cart/`) | 200 | 112 | 1 344 | 4 205 | 836689, 836689 |
| 7.1.5 | twentytwentyfive | blocs | commande (`/checkout/`) | 200 | 109 | 1 326 | 4 158 | 836689, 836689 |
| 7.1.5 | twentytwentyfive | blocs | article (`/hello-world/`) | 200 | 70 | 737 | 2 306 | 836689 |
| 7.1.5 | twentytwentyfive | codes-courts | panier (`/panier-cc/`) | 200 | 16 | 96 | 296 | absent |
| 7.1.5 | twentytwentyfive | codes-courts | commande (`/commande-cc/`) | 200 | 14 | 83 | 264 | absent |
| 7.1.5 | twentytwentyfive | codes-courts | article (`/hello-world/`) | 200 | 18 | 84 | 240 | absent |
| 7.2.0 | storefront | blocs | panier (`/cart/`) | 200 | 118 | 1 661 | 6 608 | 1805380, 1805380 |
| 7.2.0 | storefront | blocs | commande (`/checkout/`) | 200 | 119 | 1 665 | 6 622 | 1805380, 1805380 |
| 7.2.0 | storefront | blocs | article (`/hello-world/`) | 200 | 66 | 859 | 3 390 | 1805380 |
| 7.2.0 | storefront | codes-courts | panier (`/panier-cc/`) | 200 | 17 | 78 | 241 | absent |
| 7.2.0 | storefront | codes-courts | commande (`/commande-cc/`) | 200 | 18 | 82 | 255 | absent |
| 7.2.0 | storefront | codes-courts | article (`/hello-world/`) | 200 | 14 | 54 | 152 | absent |
| 7.2.0 | twentytwentyfive | blocs | panier (`/cart/`) | 200 | 112 | 1 651 | 6 558 | 1805380, 1805380 |
| 7.2.0 | twentytwentyfive | blocs | commande (`/checkout/`) | 200 | 109 | 1 632 | 6 508 | 1805380, 1805380 |
| 7.2.0 | twentytwentyfive | blocs | article (`/hello-world/`) | 200 | 69 | 887 | 3 466 | 1805380 |
| 7.2.0 | twentytwentyfive | codes-courts | panier (`/panier-cc/`) | 200 | 15 | 94 | 283 | absent |
| 7.2.0 | twentytwentyfive | codes-courts | commande (`/commande-cc/`) | 200 | 13 | 79 | 247 | absent |
| 7.2.0 | twentytwentyfive | codes-courts | article (`/hello-world/`) | 200 | 17 | 81 | 227 | absent |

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

## Écart WordPress 7.2.0 moins 7.1.5

| Thème | Mode | Page | Scripts | Ko gzip | Ko décodés | Écart décodé |
|---|---|---|---|---|---|---|
| storefront | blocs | panier | 118 → 118 | 1 355 → 1 661 | 4 258 → 6 608 | +2 350 Ko (+55.2 %) |
| storefront | blocs | commande | 119 → 119 | 1 359 → 1 665 | 4 272 → 6 622 | +2 350 Ko (+55.0 %) |
| storefront | blocs | article | 67 → 66 | 711 → 859 | 2 234 → 3 390 | +1 156 Ko (+51.7 %) |
| storefront | codes-courts | panier | 18 → 17 | 82 → 78 | 257 → 241 | -17 Ko (-6.4 %) |
| storefront | codes-courts | commande | 19 → 18 | 86 → 82 | 271 → 255 | -17 Ko (-6.1 %) |
| storefront | codes-courts | article | 15 → 14 | 57 → 54 | 168 → 152 | -17 Ko (-9.9 %) |
| twentytwentyfive | blocs | panier | 112 → 112 | 1 344 → 1 651 | 4 205 → 6 558 | +2 354 Ko (+56.0 %) |
| twentytwentyfive | blocs | commande | 109 → 109 | 1 326 → 1 632 | 4 158 → 6 508 | +2 350 Ko (+56.5 %) |
| twentytwentyfive | blocs | article | 70 → 69 | 737 → 887 | 2 306 → 3 466 | +1 159 Ko (+50.3 %) |
| twentytwentyfive | codes-courts | panier | 16 → 15 | 96 → 94 | 296 → 283 | -13 Ko (-4.4 %) |
| twentytwentyfive | codes-courts | commande | 14 → 13 | 83 → 79 | 264 → 247 | -17 Ko (-6.3 %) |
| twentytwentyfive | codes-courts | article | 18 → 17 | 84 → 81 | 240 → 227 | -13 Ko (-5.4 %) |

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
