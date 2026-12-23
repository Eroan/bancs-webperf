# Résultats : modifier une table de 1,5 million de lignes pendant que le site l'utilise

Série du 2026-12-23, MySQL 8.4.13 (table de 387 Mo), MariaDB 11.4.14 (table de 281 Mo), MariaDB 10.11.19 (table de 281 Mo), base en mémoire (`tmpfs`), buffer pool de 1 Go. Pendant chaque modification, une lecture par clé et une insertion toutes les 10 ms.

Témoins : conformes.

## MySQL 8.4.13 (ms)

| Modification | Durée | Plus longue lecture | Plus longue écriture | Issue |
|---|---|---|---|---|
| ajouter un index | 1 091 | 3 | 11 | faite |
| supprimer un index | 3 | 0 | 0 | faite |
| ajouter un index, `ALGORITHM=COPY` | 4 562 | 11 | 4 560 | faite |
| ajouter une colonne | 4 | 0 | 0 | faite |
| allonger un `varchar` (50 à 60) | 3 | 0 | 0 | faite |
| changer un type (`varchar` en `int`) | 2 799 | 11 | 2 795 | faite |
| ajouter un index `FULLTEXT` | 7 528 | 17 | 7 526 | faite |
| `OPTIMIZE TABLE` | 1 287 | 9 | 9 | faite |
| témoin : `SELECT SLEEP(1)` | 1 001 | 4 | 5 | faite |
| ajouter une colonne pendant une transaction ouverte 5 s | 5 216 | 5 207 | 5 206 | faite |
| le même, `lock_wait_timeout = 1` | 1 044 | 1 039 | 1 036 | abandon : 1205 Lock wait timeout exceeded; try restarting transaction |

## MariaDB 11.4.14 (ms)

| Modification | Durée | Plus longue lecture | Plus longue écriture | Issue |
|---|---|---|---|---|
| ajouter un index | 1 091 | 0 | 2 | faite |
| supprimer un index | 6 | 0 | 2 | faite |
| ajouter un index, `ALGORITHM=COPY` | 4 418 | 13 | 55 | faite |
| ajouter une colonne | 4 | 0 | 0 | faite |
| allonger un `varchar` (50 à 60) | 4 | 1 | 4 | faite |
| changer un type (`varchar` en `int`) | 4 222 | 207 | 119 | faite |
| ajouter un index `FULLTEXT` | 5 912 | 157 | 5 903 | faite |
| `OPTIMIZE TABLE` | 1 768 | 25 | 31 | faite |
| témoin : `SELECT SLEEP(1)` | 1 002 | 13 | 9 | faite |
| ajouter une colonne pendant une transaction ouverte 5 s | 5 224 | 5 214 | 5 223 | faite |
| le même, `lock_wait_timeout = 1` | 1 001 | 991 | 989 | abandon : 1205 Lock wait timeout exceeded; try restarting transaction |

## MariaDB 10.11.19 (ms)

| Modification | Durée | Plus longue lecture | Plus longue écriture | Issue |
|---|---|---|---|---|
| ajouter un index | 1 222 | 1 | 5 | faite |
| supprimer un index | 1 | 0 | 0 | faite |
| ajouter un index, `ALGORITHM=COPY` | 3 925 | 4 | 3 925 | faite |
| ajouter une colonne | 4 | 0 | 0 | faite |
| allonger un `varchar` (50 à 60) | 2 | 0 | 0 | faite |
| changer un type (`varchar` en `int`) | 2 700 | 4 | 2 694 | faite |
| ajouter un index `FULLTEXT` | 2 533 | 14 | 2 526 | faite |
| `OPTIMIZE TABLE` | 861 | 10 | 10 | faite |
| témoin : `SELECT SLEEP(1)` | 1 002 | 3 | 4 | faite |
| ajouter une colonne pendant une transaction ouverte 5 s | 5 218 | 5 207 | 5 215 | faite |
| le même, `lock_wait_timeout = 1` | 1 001 | 995 | 996 | abandon : 1205 Lock wait timeout exceeded; try restarting transaction |
