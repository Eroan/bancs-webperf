# Résultats : 100 000 révisions, effet sur les pages et coût du nettoyage

Fichier produit par `synthese.py`. WordPress 7.2 ; PHP 8.4.29 ; mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper ; WP-CLI 2.12.0. Buffer pool de 128 Mo.

## Taille de `wp_posts`

| Moment | Lignes | dont révisions | Données et index (Mo) | Espace libre annoncé (Mo) | Fichier sur le disque (Mo) |
|---|---|---|---|---|---|
| avant | 102003 | 100000 | 588 | 5 | 577 |
| après suppression | 12005 | 10000 | 507 | 95 | 577 |
| après OPTIMIZE | 12005 | 10000 | 69 | 0 | 68 |

## Durée des gestes (s)

| Geste | Durée |
|---|---|
| remplissage | 3,8 |
| WP-CLI, 1 000 révisions par wp_delete_post_revision() | 1,3 |
| SQL, révisions au-delà des 5 dernières | 2,3 |
| SQL, métas orphelines | 0,8 |
| OPTIMIZE TABLE | 0,2 |

## Pages (ms, médiane, minimum à maximum)

20 chargements par case, codes 200.

| Moment | accueil | article | recherche | liste admin | éditeur |
|---|---|---|---|---|---|
| avant | 28,7 (26,8 à 32,5) | 21,2 (19,4 à 25,7) | 46,2 (44,3 à 53,7) | 26,3 (23,8 à 36,1) | 42,1 (40,0 à 57,9) |
| juste après suppression | 27,6 (26,8 à 37,9) | 21,2 (19,3 à 29,3) | 45,7 (44,0 à 95,8) | 24,5 (23,4 à 35,9) | 41,8 (39,2 à 55,1) |
| une minute après suppression | 28,9 (25,7 à 37,5) | 21,1 (19,6 à 27,0) | 46,8 (43,8 à 52,4) | 25,7 (24,1 à 33,2) | 43,0 (38,8 à 57,7) |
| après OPTIMIZE | 28,1 (26,4 à 32,5) | 20,9 (19,7 à 27,3) | 46,1 (43,8 à 49,7) | 25,7 (23,5 à 31,4) | 41,5 (39,5 à 47,1) |
