# Résultats : exporter la base pendant que le site sert du trafic

5 exports par cas. MariaDB 11.4.14-MariaDB-ubu2404, 2 000 000 métadonnées, 1 085 Mo ; MySQL 8.4.13, 2 000 000 métadonnées, 1 089 Mo. Cent pages par seconde, une sur cinq écrit.

## MariaDB

| Export | Durée (s) | Fichier (Mo) | Lecture d’une page, médiane (ms) | 95e centile | Écriture, médiane (ms) | Écriture la plus longue (ms) | Pages rendues en plus d’une seconde |
|---|---|---|---|---|---|---|---|
| aucun export |  |  | 1,5 | 14,1 | 0,9 | 36 | 0 sur 3256 |
| options d’usine | 2,8 | 670 | 0,3 | 3,0 | 0,3 | 2 906 | 885 sur 1688 |
| `--single-transaction` | 2,8 | 670 | 0,3 | 2,2 | 0,3 | 5 | 0 sur 1676 |
| `--single-transaction`, gzip | 10,6 | 258 | 0,3 | 1,1 | 0,3 | 24 | 0 sur 5496 |
| `--single-transaction`, zstd -3 | 3,8 | 238 | 0,5 | 3,3 | 0,3 | 21 | 0 sur 2112 |
| le même sous `nice -n 19` | 3,6 | 238 | 0,5 | 2,9 | 0,3 | 5 | 0 sur 2088 |
| `mariadb-backup`, flux non compressé | 1,4 | 1 293 | 0,7 | 15,6 | 0,5 | 172 | 0 sur 944 |

## MySQL

| Export | Durée (s) | Fichier (Mo) | Lecture d’une page, médiane (ms) | 95e centile | Écriture, médiane (ms) | Écriture la plus longue (ms) | Pages rendues en plus d’une seconde |
|---|---|---|---|---|---|---|---|
| aucun export |  |  | 1,5 | 9,3 | 1,3 | 52 | 0 sur 3248 |
| options d’usine | 2,1 | 668 | 0,3 | 3,8 | 1,0 | 1 953 | 471 sur 1272 |
| `--single-transaction` | 2,1 | 668 | 0,4 | 2,8 | 0,4 | 25 | 0 sur 1296 |
| `--single-transaction`, gzip | 10,9 | 258 | 0,3 | 0,9 | 0,3 | 4 | 0 sur 5688 |
| `--single-transaction`, zstd -3 | 2,9 | 238 | 0,6 | 3,1 | 0,6 | 34 | 0 sur 1707 |
