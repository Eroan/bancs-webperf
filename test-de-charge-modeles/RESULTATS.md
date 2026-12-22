# Résultats : test de charge, deux modèles

k6 v2.4.0 ; ApacheBench, Version 2.3 <$Revision: 1923142 $> ; WordPress 7.2

## A. Blocage de 5 s dans un essai de 20 s

| Outil et modèle | requêtes | médiane (ms) | p90 | p95 | p99 | max |
|---|---|---|---|---|---|---|
| ab, fermé, 10 connexions | 11486 | 13 | 15 | 16 | 18 | 5018 |
| k6, fermé, 10 utilisateurs | 11293 | 13 | 15 | 16 | 22 | 5004 |
| k6, ouvert, 50 arrivées/s | 900 | 13 | 2372 | 4091 | 4807 | 4989 |

## B. Paliers de 6 s sur WordPress, 2 processeurs

| Cible | arrivées/s | requêtes servies | non lancées | échecs | médiane (ms) | p95 (ms) | processeur PHP |
|---|---|---|---|---|---|---|---|
| cache | 5 | 31 | 0 | 0 % | 1 | 1 | 0.01% |
| cache | 20 | 121 | 0 | 0 % | 1 | 2 | 0.01% |
| cache | 50 | 301 | 0 | 0 % | 1 | 2 | 0.01% |
| cache | 100 | 601 | 0 | 0 % | 1 | 2 | 0.01% |
| cache | 200 | 1201 | 0 | 0 % | 0 | 3 | 0.00% |
| parametre | 5 | 31 | 0 | 0 % | 47 | 59 | 21.05% |
| parametre | 20 | 121 | 0 | 0 % | 27 | 31 | 51.27% |
| parametre | 50 | 301 | 0 | 0 % | 27 | 31 | 130.95% |
| parametre | 100 | 509 | 92 | 0 % | 2008 | 4873 | 198.65% |
| recherche | 5 | 31 | 0 | 0 % | 35 | 46 | 13.63% |
| recherche | 20 | 121 | 0 | 0 % | 19 | 21 | 34.60% |
| recherche | 50 | 301 | 0 | 0 % | 15 | 17 | 67.68% |
| recherche | 100 | 601 | 0 | 0 % | 16 | 17 | 140.89% |
| recherche | 200 | 959 | 242 | 0 % | 1736 | 4101 | 199.96% |

Premier palier hors seuils : parametre 100; recherche 200
