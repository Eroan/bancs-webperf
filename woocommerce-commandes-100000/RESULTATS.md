# Résultats : WooCommerce à 1 000 et 100 000 commandes, HPOS contre stockage en articles

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.0 ; PHP 8.4.29 ; mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper.

## Témoins

- Réponses en 200 : 288 sur 288 ; 12 mesures par case.
- `hpos` : HPOS : yes ; synchronisation : no.
- `posts` : HPOS : no ; synchronisation : no.
- Commandes en base au début de chaque série, HPOS puis articles : 1 000 puis 1 000 ; 101 300 puis 101 300 (celles que la première série a créées sont recopiées avec les autres).

## Durée de la page

| Page | Commandes en base | HPOS (ms) | min à max | Articles (ms) | min à max | Requêtes SQL, HPOS puis articles | Commandes affichées, HPOS puis articles |
|---|---|---|---|---|---|---|---|
| Liste d'administration | 1 000 | 45,0 | 43,7 à 46,3 | 61,5 | 59,6 à 68,1 | 128 puis 145 | 20 puis 20 |
| Liste d'administration | 100 000 | 58,2 | 57,1 à 74,5 | 129,4 | 125,3 à 513,1 | 124 puis 141 | 20 puis 20 |
| Liste filtrée sur « en cours » | 1 000 | 44,5 | 43,7 à 45,5 | 60,4 | 59,3 à 64,6 | 128 puis 145 | 20 puis 20 |
| Liste filtrée sur « en cours » | 100 000 | 56,8 | 55,4 à 60,8 | 109,2 | 107,6 à 114,2 | 124 puis 141 | 20 puis 20 |
| Recherche par nom de client | 1 000 | 47,5 | 46,2 à 51,5 | 63,8 | 62,7 à 67,6 | 136 puis 148 | 20 puis 20 |
| Recherche par nom de client | 100 000 | 293,9 | 287,4 à 329,0 | 671,2 | 649,8 à 680,1 | 132 puis 144 | 20 puis 20 |
| Recherche par adresse électronique | 1 000 | 40,5 | 39,9 à 45,3 | 53,2 | 52,2 à 59,1 | 119 puis 118 | 5 puis 5 |
| Recherche par adresse électronique | 100 000 | 228,1 | 222,0 à 796,3 | 676,4 | 663,5 à 698,2 | 115 puis 114 | 5 puis 5 |
| Mon compte, commandes | 1 000 | 39,0 | 37,7 à 40,4 | 39,9 | 39,3 à 48,3 | 82 puis 79 | 5 puis 5 |
| Mon compte, commandes | 100 000 | 55,3 | 53,7 à 59,5 | 109,0 | 107,6 à 110,8 | 82 puis 79 | 10 puis 10 |
| Création par `wc_create_order()` | 1 000 | 56,8 | 55,6 à 59,8 | 77,2 | 57,6 à 80,0 | 323 puis 1086 | sans objet |
| Création par `wc_create_order()` | 100 000 | 56,7 | 55,5 à 72,5 | 62,4 | 59,7 à 66,0 | 323 puis 472 | sans objet |

## Place en base à 100 000 commandes

| Table | Lignes, HPOS | Mio | Lignes, articles | Mio |
|---|---|---|---|---|
| `posts` | 101 331 | 56,2 | 101 331 | 71,2 |
| `postmeta` | 344 | 0,1 | 3 272 844 | 397,3 |
| `comments` | 293 901 | 129,8 | 293 901 | 129,8 |
| `woocommerce_order_items` | 202 600 | 24,0 | 202 600 | 24,0 |
| `woocommerce_order_itemmeta` | 1 823 400 | 200,9 | 1 823 400 | 200,9 |
| `wc_orders` | 101 300 | 76,2 | 0 | 0,2 |
| `wc_order_addresses` | 101 300 | 35,6 | 0 | 0,1 |
| `wc_order_operational_data` | 101 300 | 27,6 | 0 | 0,0 |
| `wc_orders_meta` | 202 600 | 64,8 | 0 | 0,0 |
| Total | | 615,2 | | 823,5 |
