# Résultats

MySQL 8.4.13 for Linux on aarch64 (MySQL Community Server - GPL).

Données : 15 bases, 1428 Mo et 1305 tables au total ; la grosse fait 1078 Mo et 110000 articles, les autres 25 à 25 Mo.

## Taille du buffer pool

Témoins : 9000 pages mesurées, 0 sans l'article attendu.

Durée des requêtes d'une page (ms), connexion comprise ; entre parenthèses, les deux passages.

| Buffer pool | petits sites : médiane | 95e centile | gros site : médiane | 95e centile | pages InnoDB lues sur disque par page web | taux de succès du pool | lecture moyenne (µs) |
|---|---|---|---|---|---|---|---|
| 128M | 1.15 (1.18 ; 1.14) | 4.11 (4.11 ; 4.12) | 1.32 (1.32 ; 1.32) | 1.95 (1.67 ; 2.13) | 14.2 | 99.25 % | 11 |
| 512M | 1.07 (1.06 ; 1.08) | 1.64 (1.59 ; 1.67) | 1.21 (1.19 ; 1.22) | 1.52 (1.43 ; 1.62) | 0.9 | 99.95 % | 21 |
| 2G | 1.07 (1.08 ; 1.06) | 1.67 (1.73 ; 1.64) | 1.18 (1.20 ; 1.17) | 1.53 (1.57 ; 1.49) | 0.9 | 99.95 % | 21 |

## Cache des tables ouvertes

Réglages lus sur le serveur (table_open_cache, instances, table_definition_cache, open_files_limit) : 4000 16 2000 1048576 ; 4000 1 2000 1048576 ; 400 16 2000 1048576 ; 24000 16 2000 1048576.

Témoins : 12000 pages, 0 sans les 25 lignes attendues. Une page lit une ligne dans 25 tables d'un site.

| table_open_cache / instances | médiane (ms) | passages | 95e centile (ms) | tables ouvertes par page | débordements par page | échecs du cache |
|---|---|---|---|---|---|---|
| 4000 / 16 | 2.43 | 2.37 ; 2.57 | 3.30 | 19.9 | 19.9 | 7.0 % |
| 4000 / 1 | 0.63 | 0.62 ; 0.64 | 0.78 | 0.0 | 0.0 | 0.0 % |
| 400 / 16 | 2.68 | 2.58 ; 2.81 | 3.30 | 26.5 | 26.5 | 7.6 % |
| 24000 / 16 | 0.71 | 0.64 ; 0.83 | 1.45 | 0.8 | 0.0 | 2.2 % |

Coût d'une table rouverte, déduit de l'écart avec 24000 / 16 : 4000 / 16 : 89 µs, 400 / 16 : 76 µs.

## Recherche WordPress sur la grosse base (`LIKE` sur le titre et le contenu)

Témoins : 24 recherches ; les 600 articles du petit site relus après chacune : oui.

| Buffer pool | recherche | durée médiane (ms) | pages lues sur disque (médiane) | relecture du petit site ensuite (ms) | pages relues |
|---|---|---|---|---|---|
| 128M | première | 1826 | 55297 | 6.18 | 112 |
| 128M | suivantes | 1965 | 51255 | 6.29 | 112 |
| 2G | première | 2014 | 55292 | 4.61 | 0 |
| 2G | suivantes | 1751 | 0 | 3.39 | 0 |

## Cache des tables ouvertes, huit clients simultanés

Témoins : 72000 pages, 0 incomplètes.

| table_open_cache / instances | médiane (ms) | 95e centile (ms) | mémoire de mysqld en fin de série (Mo, deux passages) |
|---|---|---|---|
| 4000 / 16 | 3.50 | 4.48 | 920 ; 908 |
| 4000 / 1 | 0.90 | 2.24 | 731 ; 730 |
| 24000 / 16 | 0.86 | 1.80 | 1113 ; 1085 |
