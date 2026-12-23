# Résultats : coût des options de `WP_Query` et latence de la base

Série du 2026-12-23. WordPress 7.2 ; PHP 8.4.29 ; mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper. 20 000 articles, 200 000 métadonnées.

Témoins : conformes.

## `WP_Query` (ms, médiane et étendue, cache objet vide)

| Requête | Durée (ms) | Requêtes SQL | Articles rendus | Total compté | Mémoire (Mo) |
|---|---|---|---|---|---|
| 10 articles, réglages d'usine | 4,7 (4,6 à 5,9) | 6 | 10 | 20001 | moins de 1 |
| `no_found_rows => true` | 0,8 (0,7 à 1,9) | 5 | 10 | non | moins de 1 |
| `no_found_rows`, `fields => ids` | 0,2 (0,1 à 0,3) | 1 | 10 | non | moins de 1 |
| `no_found_rows`, caches de métadonnées et de termes coupés, rien lu ensuite | 0,3 (0,2 à 0,4) | 2 | 10 | non | moins de 1 |
| `no_found_rows`, puis une métadonnée et les termes lus par article | 0,8 (0,7 à 1,3) | 5 | 10 | non | moins de 1 |
| même usage, caches coupés | 1,9 (1,6 à 2,3) | 31 | 10 | non | moins de 1 |
| page 1 000, réglages d'usine | 4,8 (4,4 à 5,1) | 6 | 10 | 20001 | moins de 1 |
| page 1 000, `no_found_rows` | 2,7 (2,6 à 3,3) | 5 | 10 | non | moins de 1 |
| `orderby => rand` | 4,0 (3,9 à 4,4) | 5 | 10 | non | moins de 1 |
| filtre par taxonomie (1 valeur sur 20) | 1,9 (1,7 à 2,6) | 7 | 10 | 1000 | moins de 1 |
| filtre par métadonnée (même répartition) | 25,7 (24,5 à 26,7) | 6 | 10 | 1000 | moins de 1 |
| métadonnée `NOT EXISTS` | 15,2 (14,5 à 16,4) | 6 | 10 | 20001 | moins de 1 |
| tri par métadonnée numérique | 38,7 (37,9 à 40,5) | 6 | 10 | 20000 | moins de 1 |
| `post__not_in` de 50 articles | 0,8 (0,7 à 1,2) | 5 | 10 | non | moins de 1 |
| `posts_per_page => -1`, `fields => ids` | 10,2 (9,7 à 11,4) | 1 | 20001 | 20001 | 10 |
| `posts_per_page => -1` | 390,9 (369,4 à 441,0) | 4 | 20001 | 20001 | 299 |

## Une requête, une connexion (médianes)

| Chemin | Requête (µs) | Requête, TLS (µs) | Connexion neuve (µs) | Connexion neuve, TLS (µs) | Connexion persistante (µs) |
|---|---|---|---|---|---|
| socket Unix | 19 | sans objet | 56 | sans objet | 26 |
| TCP, 127.0.0.1 | 23 | 26 | 102 | 2733 | 28 |
| TCP, autre hôte, + 0 ms | 22 | 27 | 221 | 3104 | 32 |
| TCP, autre hôte, + 0,5 ms | 782 | 842 | 3315 | 7693 | 1559 |
| TCP, autre hôte, + 1 ms | 1522 | 1838 | 4449 | 9020 | 2996 |
| TCP, autre hôte, + 2 ms | 2657 | 2793 | 8460 | 13421 | 5170 |

## Page d'accueil (Twenty Twenty-Five, 25 requêtes SQL comptées par WordPress), premier octet

| Aller-retour ajouté, mesuré par requête (ms) | Premier octet (ms) | Écart (ms) | Écart rapporté à l'aller-retour |
|---|---|---|---|
| 0,00 (délai posé : 0) | 33,5 (29,7 à 41,7) | 0,0 | sans objet |
| 0,76 (délai posé : 0,5) | 60,1 (57,3 à 63,5) | 26,6 | 35 |
| 1,50 (délai posé : 1) | 89,4 (85,9 à 101,4) | 55,9 | 37 |
| 2,63 (délai posé : 2) | 129,8 (119,5 à 136,0) | 96,3 | 37 |
