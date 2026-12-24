# Résultats : coût des options de `WP_Query` et latence de la base

Série du 2026-12-23. WordPress 7.2 ; PHP 8.4.29 ; mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper. 20 000 articles, 200 000 métadonnées.

Témoins : conformes.

## `WP_Query` (ms, médiane et étendue, cache objet vide)

| Requête | Durée (ms) | Requêtes SQL | Articles rendus | Total compté | Mémoire (Mo) |
|---|---|---|---|---|---|
| 10 articles, réglages d'usine | 4,5 (4,4 à 4,7) | 6 | 10 | 20001 | moins de 1 |
| `no_found_rows => true` | 0,7 (0,6 à 1,6) | 5 | 10 | non | moins de 1 |
| `no_found_rows`, `fields => ids` | 0,2 (0,1 à 0,3) | 1 | 10 | non | moins de 1 |
| `no_found_rows`, caches de métadonnées et de termes coupés, rien lu ensuite | 0,3 (0,2 à 0,3) | 2 | 10 | non | moins de 1 |
| `no_found_rows`, puis une métadonnée et les termes lus par article | 0,8 (0,7 à 1,3) | 5 | 10 | non | moins de 1 |
| même usage, caches coupés | 1,7 (1,6 à 2,0) | 31 | 10 | non | moins de 1 |
| page 1 000, réglages d'usine | 4,5 (4,4 à 4,9) | 6 | 10 | 20001 | moins de 1 |
| page 1 000, `no_found_rows` | 2,6 (2,5 à 3,6) | 5 | 10 | non | moins de 1 |
| `orderby => rand` | 3,8 (3,6 à 4,3) | 5 | 10 | non | moins de 1 |
| filtre par taxonomie (1 valeur sur 20) | 1,7 (1,6 à 2,3) | 7 | 10 | 1000 | moins de 1 |
| filtre par métadonnée (même répartition) | 24,6 (24,0 à 27,9) | 6 | 10 | 1000 | moins de 1 |
| métadonnée `NOT EXISTS` | 14,8 (14,5 à 19,3) | 6 | 10 | 20001 | moins de 1 |
| tri par métadonnée numérique | 38,1 (36,6 à 44,8) | 6 | 10 | 20000 | moins de 1 |
| `post__not_in` de 50 articles | 0,8 (0,7 à 1,0) | 5 | 10 | non | moins de 1 |
| `posts_per_page => -1`, `fields => ids` | 9,3 (9,2 à 12,0) | 1 | 20001 | 20001 | 10 |
| `posts_per_page => -1` | 363,3 (334,6 à 421,2) | 4 | 20001 | 20001 | 299 |

## Une requête, une connexion (médianes)

| Chemin | Requête (µs) | Requête, TLS (µs) | Connexion neuve (µs) | Connexion neuve, TLS (µs) | Connexion persistante (µs) |
|---|---|---|---|---|---|
| socket Unix | 22 | sans objet | 56 | sans objet | 29 |
| TCP, 127.0.0.1 | 20 | 22 | 83 | 2521 | 28 |
| TCP, autre hôte, + 0 ms | 26 | 25 | 166 | 2644 | 29 |
| TCP, autre hôte, + 0,5 ms | 877 | 968 | 3193 | 7249 | 1781 |
| TCP, autre hôte, + 1 ms | 1743 | 1852 | 5915 | 10992 | 2998 |
| TCP, autre hôte, + 2 ms | 2845 | 2879 | 8338 | 15457 | 5528 |

## Page d'accueil (Twenty Twenty-Five, 25 requêtes SQL comptées par WordPress), premier octet

| Aller-retour ajouté, mesuré par requête (ms) | Premier octet (ms) | Écart (ms) | Écart rapporté à l'aller-retour |
|---|---|---|---|
| 0,00 (délai posé : 0) | 27,3 (26,8 à 31,2) | 0,0 | sans objet |
| 0,85 (délai posé : 0,5) | 63,3 (61,3 à 66,0) | 36,0 | 42 |
| 1,72 (délai posé : 1) | 92,6 (80,5 à 101,9) | 65,2 | 38 |
| 2,82 (délai posé : 2) | 135,3 (126,7 à 140,0) | 107,9 | 38 |
