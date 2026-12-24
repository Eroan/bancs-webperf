# Résultats : ce que coûte un journal de requêtes

Médianes de 9 passages. mariadb 11.4.14-MariaDB-ubu2404 ; mysql 8.4.13. Huit connexions, dix requêtes de WordPress, base en mémoire, deux processeurs.

## MariaDB

| Réglage | Requêtes par seconde | Écart | Étendue | Journal, octets par requête |
|---|---|---|---|---|
| aucun journal | 16 073 |  | 15 171 à 16 620 | 0 |
| journal lent, seuil 0,5 s | 15 773 | -2 % | 14 567 à 16 138 | 0 |
| journal lent, seuil 0 (toutes les requêtes) | 15 781 | -2 % | 14 663 à 16 125 | 321 |
| seuil 0, entrées détaillées | 15 666 | -3 % | 14 238 à 15 911 | 548 |
| journal général | 15 974 | -1 % | 15 068 à 16 474 | 114 |
| `performance_schema` activé (coupé d’usine) | 15 621 | -3 % | 14 749 à 16 155 | 0 |

Au rythme mesuré, le seuil 0 écrit 18,2 Go par heure ; à 200 requêtes par seconde, 5,5 Go par jour.

## MySQL

| Réglage | Requêtes par seconde | Écart | Étendue | Journal, octets par requête |
|---|---|---|---|---|
| aucun journal | 13 510 |  | 12 471 à 14 094 | 0 |
| journal lent, seuil 0,5 s | 13 593 | +1 % | 12 717 à 14 088 | 0 |
| journal lent, seuil 0 (toutes les requêtes) | 13 630 | +1 % | 12 448 à 14 025 | 289 |
| seuil 0, entrées détaillées | 13 677 | +1 % | 12 097 à 14 058 | 644 |
| journal général | 13 599 | +1 % | 12 550 à 14 075 | 139 |
| `performance_schema` coupé (activé d’usine) | 13 330 | -1 % | 11 304 à 13 717 | 0 |

Au rythme mesuré, le seuil 0 écrit 14,2 Go par heure ; à 200 requêtes par seconde, 5,0 Go par jour.
