# Résultats : pagination profonde et comptage sur un million de lignes

Série du 2026-12-23, MySQL 8.4.13 (table de 539 Mo), MariaDB 11.4.14 (table de 517 Mo), tout en mémoire (buffer pool de 2 Go), 900 000 lignes répondent au filtre. Médiane de sept exécutions, en ms, temps vu par PHP.

Témoins : conformes (chaque écriture rend les mêmes dix lignes).

## Dix lignes, MySQL 8.4.13 (ms)

| Écriture | première page | après 1 000 lignes | après 10 000 lignes | après 100 000 lignes | après 890 000 lignes |
|---|---|---|---|---|---|
| `LIMIT 10 OFFSET n` | 0,1 | 0,7 | 5,0 | 50,6 | 434 |
| identifiants d'abord, lignes ensuite (jointure) | 0,4 | 0,2 | 1,2 | 10,6 | 95,1 |
| repère : `cree <= ? AND (cree < ? OR id < ?)` | 0,1 | 0,0 | 0,1 | 0,0 | 0,1 |
| repère : `(cree, id) < (?, ?)` | sans objet | 0,6 | 5,1 | 51,8 | 438 |

## Dix lignes, MariaDB 11.4.14 (ms)

| Écriture | première page | après 1 000 lignes | après 10 000 lignes | après 100 000 lignes | après 890 000 lignes |
|---|---|---|---|---|---|
| `LIMIT 10 OFFSET n` | 0,1 | 0,6 | 5,9 | 57,8 | 497 |
| identifiants d'abord, lignes ensuite (jointure) | 0,2 | 0,3 | 1,9 | 16,8 | 154 |
| repère : `cree <= ? AND (cree < ? OR id < ?)` | 0,0 | 0,1 | 0,1 | 0,1 | 0,1 |
| repère : `(cree, id) < (?, ?)` | sans objet | 0,8 | 6,2 | 56,7 | 484 |

## Compter (ms)

| Requête | MySQL 8.4.13 | MariaDB 11.4.14 |
|---|---|---|
| `COUNT(*)` de toute la table | 32,8 | 66,2 |
| `COUNT(*)` filtré sur une colonne indexée (900 000 lignes) | 60,2 | 90,8 |
| `COUNT(*)` filtré sur une colonne sans index | 76,0 | 78,6 |
| comptage arrêté à 1 001 lignes | 0,2 | 0,3 |
| `SQL_CALC_FOUND_ROWS` et la première page | 451 | 142 |

Lignes annoncées par `information_schema.tables` pour 1 000 000 réelles : MySQL 943 840, MariaDB 943 780.

## Plans des deux écritures du repère (`plans.sh`, 100 000 lignes)

```
8.4.13	55
développée : type range, clé statut_date, key_len 87, rows 48453, Using index condition; Backward index scan
couple : type ref, clé statut_date, key_len 82, rows 48453, Using where; Backward index scan
11.4.14-MariaDB-ubu2404	53
développée : type range, clé statut_date, key_len 87, rows 73780, Using where
couple : type range, clé statut_date, key_len 82, rows 96906, Using where
```

`key_len` à 87 octets : statut et date servent à se placer dans l'index ; à 82, le statut seul.
