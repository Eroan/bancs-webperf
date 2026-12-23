# Résultats : options autochargées lues en local ou par le réseau

Fichier produit par `synthese.py`. mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper ; PHP 8.4.28 ; phpredis 6.4.0 ; igbinary 3.2.17RC1 ; Redis 8.10.2.

## Témoins

- 960 lectures, 40 par case ; même nombre d'options rendu par les trois sources à chaque taille : oui.
- Lien distant : qdisc netem 803e:, 0,5 ms et 1 Gbit/s posés côté serveur.

## Jeux

- 100 Ko : 66 options, 100346 octets en base, 101861 en Redis (PHP), 101068 en Redis (igbinary)
- 800 Ko : 526 options, 800200 octets en base, 812722 en Redis (PHP), 806409 en Redis (igbinary)
- 3000 Ko : 1975 options, 3000117 octets en base, 3048391 en Redis (PHP), 3024689 en Redis (igbinary)
- 10000 Ko : 6578 options, 10000568 octets en base, 10163917 en Redis (PHP), 10084979 en Redis (igbinary)

## Durée d'une lecture complète (ms, médiane)

| Options | Base, locale | Redis, local | Redis igbinary, local | Base, distante | Redis, distant | Redis igbinary, distant |
|---|---|---|---|---|---|---|
| 100 Ko | 0,21 | 0,09 | 0,11 | 2,23 | 1,97 | 1,89 |
| 800 Ko | 0,51 | 0,23 | 0,25 | 8,44 | 8,10 | 8,15 |
| 3000 Ko | 1,51 | 0,79 | 0,72 | 27,5 | 27,5 | 27,0 |
| 10000 Ko | 4,68 | 2,14 | 2,13 | 89,4 | 88,5 | 88,0 |

## Surcoût du réseau, distant moins local (ms)

| Options | Base | Redis |
|---|---|---|
| 100 Ko | 2,02 | 1,88 |
| 800 Ko | 7,93 | 7,87 |
| 3000 Ko | 26,0 | 26,7 |
| 10000 Ko | 84,7 | 86,4 |
