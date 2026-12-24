# Résultats : boutique WooCommerce, base de données et Redis à distance

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; Redis Object Cache 3.1.2 ; PHP 8.4.26 ; phpredis 6.3.0 ; MariaDB 11.4.14 ; Redis 8.10.2.

## Témoins

- 600 pages, 15 par case ; en 200 : 600 ; page complète, produit présent au panier et à la commande : 600.
- Aller-retour mesuré d’une requête `SELECT 1`, retard ajouté de 0, 0,5 puis 1,5 ms : 0,02, 0,89, 2,00 ms.
- Commandes Redis reçues quand il est coupé : 0 au plus.

## Requêtes par page

| Page | SQL, sans Redis | SQL, avec Redis | Commandes Redis |
|---|---|---|---|
| accueil | 68 | 15 | 95 |
| catégorie | 82 | 15 | 174 |
| fiche produit | 94 | 18 | 218 |
| panier | 109 | 19 | 173 |
| commande | 86 | 22 | 111 |

## Durée de la page (ms)

| Base | Redis | accueil | catégorie | fiche produit | panier | commande |
|---|---|---|---|---|---|---|
| sur place | sans Redis | 22 (21 à 25) | 30 (29 à 36) | 29 (28 à 34) | 35 (34 à 39) | 30 (29 à 34) |
| sur place | Redis voisin de PHP | 23 (22 à 24) | 31 (30 à 33) | 30 (29 à 36) | 35 (34 à 39) | 30 (29 à 52) |
| à 0,5 ms | sans Redis | 109 (94 à 123) | 139 (126 à 153) | 146 (124 à 152) | 169 (151 à 192) | 138 (117 à 145) |
| à 0,5 ms | Redis voisin de PHP | 44 (43 à 45) | 53 (52 à 57) | 52 (51 à 59) | 61 (59 à 65) | 58 (57 à 63) |
| à 0,5 ms | Redis à la même distance que la base | 157 (126 à 177) | 251 (190 à 278) | 308 (250 à 431) | 276 (224 à 303) | 193 (155 à 206) |
| à 1,5 ms | sans Redis | 219 (197 à 242) | 266 (239 à 280) | 297 (240 à 317) | 345 (310 à 418) | 275 (225 à 342) |
| à 1,5 ms | Redis voisin de PHP | 74 (71 à 75) | 83 (80 à 92) | 81 (78 à 83) | 96 (92 à 106) | 95 (89 à 98) |
| à 1,5 ms | Redis à la même distance que la base | 314 (257 à 336) | 508 (444 à 621) | 582 (512 à 613) | 557 (498 à 586) | 383 (304 à 408) |

## Écart dû à la distance, en allers-retours de la base (sans Redis)

| Page | Requêtes SQL | Écart à 0,5 ms (ms) | en allers-retours | Écart à 1,5 ms (ms) | en allers-retours | dont au-delà des requêtes |
|---|---|---|---|---|---|---|
| accueil | 68 | 87 | 100 | 197 | 99 | 31 |
| catégorie | 82 | 109 | 125 | 236 | 119 | 37 |
| fiche produit | 94 | 117 | 134 | 268 | 135 | 41 |
| panier | 109 | 134 | 154 | 310 | 156 | 47 |
| commande | 86 | 108 | 124 | 245 | 123 | 37 |

Médiane, puis minimum et maximum. Aucun cache de pages.
