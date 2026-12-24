# Résultats : cache des tables ouvertes de MariaDB

MariaDB 11.4.14-MariaDB-ubu2404 ; usine : table_open_cache 2000, instances 8, table_definition_cache 400. 14 bases, 1302 tables.

## Un client

Témoins : 18000 pages, 0 sans les 25 lignes attendues. Une page lit une ligne dans 25 tables d’un site. Deux passages séparés par « et ».

| `table_open_cache` / instances / `table_definition_cache` | médiane (ms) | 95e centile (ms) | tables rouvertes par page | instances actives en fin de passage | mémoire de `mariadbd` (Mo) |
|---|---|---|---|---|---|
| 2000 / 8 / 400 | 0,60 et 0,62 | 0,72 et 0,76 | 0,0 et 0,0 | 1 et 1 | 512 et 514 |
| 2000 / 8 / 2000 | 0,62 et 0,59 | 0,77 et 0,75 | 0,0 et 0,0 | 1 et 1 | 512 et 513 |
| 2000 / 1 / 2000 | 0,66 et 0,59 | 0,77 et 0,77 | 0,0 et 0,0 | 1 et 1 | 511 et 511 |
| 400 / 8 / 2000 | 0,65 et 0,64 | 0,83 et 0,81 | 15,8 et 15,8 | 1 et 1 | 505 et 506 |
| 400 / 1 / 2000 | 0,66 et 0,66 | 0,81 et 0,84 | 15,8 et 15,8 | 1 et 1 | 502 et 504 |
| 8000 / 8 / 2000 | 0,57 et 0,56 | 0,74 et 0,74 | 0,0 et 0,0 | 1 et 1 | 514 et 513 |

## Huit clients simultanés

Témoins : 144000 pages, 0 sans les 25 lignes attendues. Une page lit une ligne dans 25 tables d’un site. Deux passages séparés par « et ».

| `table_open_cache` / instances / `table_definition_cache` | médiane (ms) | 95e centile (ms) | tables rouvertes par page | instances actives en fin de passage | mémoire de `mariadbd` (Mo) |
|---|---|---|---|---|---|
| 2000 / 8 / 400 | 0,66 et 0,63 | 1,17 et 1,12 | 0,0 et 0,0 | 1 et 1 | 518 et 519 |
| 2000 / 8 / 2000 | 0,71 et 0,63 | 1,36 et 1,12 | 0,0 et 0,0 | 1 et 1 | 520 et 518 |
| 2000 / 1 / 2000 | 0,63 et 0,64 | 1,16 et 1,14 | 0,0 et 0,0 | 1 et 1 | 518 et 516 |
| 400 / 8 / 2000 | 0,73 et 0,71 | 1,25 et 1,29 | 11,9 et 10,9 | 1 et 1 | 521 et 516 |
| 400 / 1 / 2000 | 0,67 et 0,69 | 1,19 et 1,18 | 8,1 et 7,8 | 1 et 1 | 517 et 517 |
| 8000 / 8 / 2000 | 0,65 et 0,64 | 1,15 et 1,16 | 0,0 et 0,0 | 1 et 1 | 520 et 519 |

Huit clients : les réouvertures comptent aussi les 200 pages de chauffe de chaque client.
