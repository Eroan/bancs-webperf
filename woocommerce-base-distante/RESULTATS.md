# Résultats : boutique WooCommerce, base de données et Redis à distance

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; Redis Object Cache 3.1.2 ; PHP 8.4.26 ; phpredis 6.3.0 ; MariaDB 11.4.14 ; Redis 8.10.2.

## Témoins

- 600 pages, 15 par case ; en 200 : 600 ; page complète, produit présent au panier et à la commande : 600.
- Aller-retour mesuré d’une requête `SELECT 1`, retard ajouté de 0, 0,5 puis 1,5 ms : 0,02, 0,75, 1,99 ms.
- Commandes Redis reçues quand il est coupé : 0 au plus.

## Requêtes par page

| Page | SQL, sans Redis | SQL, avec Redis | Commandes Redis |
|---|---|---|---|
| accueil | 68 | 15 | 95 |
| catégorie | 82 | 15 | 174 |
| fiche produit | 94 | 15 | 204 |
| panier | 109 | 19 | 173 |
| commande | 86 | 22 | 111 |

## Durée de la page (ms)

| Base | Redis | accueil | catégorie | fiche produit | panier | commande |
|---|---|---|---|---|---|---|
| sur place | sans Redis | 24 (22 à 27) | 32 (30 à 37) | 31 (29 à 33) | 39 (35 à 41) | 32 (29 à 34) |
| sur place | Redis voisin de PHP | 26 (24 à 29) | 36 (34 à 46) | 36 (31 à 46) | 41 (39 à 56) | 35 (32 à 37) |
| à 0,5 ms | sans Redis | 96 (92 à 102) | 119 (108 à 128) | 129 (125 à 132) | 150 (129 à 160) | 125 (117 à 130) |
| à 0,5 ms | Redis voisin de PHP | 43 (42 à 48) | 52 (50 à 66) | 50 (49 à 57) | 58 (58 à 73) | 57 (54 à 69) |
| à 0,5 ms | Redis à la même distance que la base | 132 (112 à 143) | 201 (172 à 220) | 237 (215 à 260) | 227 (199 à 243) | 168 (147 à 177) |
| à 1,5 ms | sans Redis | 202 (172 à 212) | 248 (214 à 255) | 271 (244 à 286) | 320 (274 à 430) | 260 (237 à 284) |
| à 1,5 ms | Redis voisin de PHP | 75 (73 à 77) | 85 (81 à 105) | 83 (81 à 86) | 99 (91 à 109) | 97 (95 à 103) |
| à 1,5 ms | Redis à la même distance que la base | 297 (245 à 331) | 460 (399 à 733) | 560 (510 à 659) | 509 (453 à 559) | 363 (330 à 402) |

## Écart dû à la distance, en allers-retours de la base (sans Redis)

| Page | Requêtes SQL | Écart à 0,5 ms (ms) | en allers-retours | Écart à 1,5 ms (ms) | en allers-retours | dont au-delà des requêtes |
|---|---|---|---|---|---|---|
| accueil | 68 | 72 | 98 | 178 | 90 | 22 |
| catégorie | 82 | 87 | 117 | 215 | 109 | 27 |
| fiche produit | 94 | 98 | 132 | 240 | 121 | 27 |
| panier | 109 | 112 | 151 | 281 | 142 | 33 |
| commande | 86 | 93 | 126 | 228 | 115 | 29 |

Médiane, puis minimum et maximum. Aucun cache de pages.
