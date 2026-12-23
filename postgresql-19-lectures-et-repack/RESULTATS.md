# Résultats : PostgreSQL 19.0 contre 18.7

Synthèse du 2026-12-23 ; 5 tours enregistrés après un tour d'échauffement ; durées en millisecondes.

Témoins : conformes.

- 19.0 : PostgreSQL 19.0, 10000000 lignes, 1281 MB, sommes de contrôle on, jit off
- 18.7 : PostgreSQL 18.7, 10000000 lignes, 1281 MB, sommes de contrôle on, jit on

## Scan séquentiel complet de 10 millions de lignes

| Variante | Workers d'E/S réglés | Froid, sans parallélisme | Cache noyau chaud, sans parallélisme | Froid, 2 workers parallèles |
|---|---|---|---|---|
| 18.7 sync | 3 | 459 à 500 | 314 à 336 | 221 à 264 |
| 18.7 sync, jit off | 3 | 394 à 415 | 279 à 345 | 203 à 223 |
| 19.0 sync | min 2 max 8 | 371 à 388 | 264 à 301 | 189 à 210 |
| 18.7 worker | 3 | 374 à 416 | 261 à 289 | 230 à 258 |
| 18.7 worker, jit off | 3 | 301 à 379 | 232 à 257 | 183 à 238 |
| 19.0 worker | min 2 max 8 | 275 à 302 | 212 à 228 | 185 à 219 |
| 19.0 io_uring | min 2 max 8 | 322 à 367 | 272 à 309 | 191 à 232 |

Comparaisons :

- froid sans parallélisme : 19.0 worker plus rapide que 18.7 worker, plages disjointes.
- froid sans parallélisme : 18.7 worker, jit off et 19.0 worker : plages qui se recouvrent, pas d'écart lisible.
- froid sans parallélisme : 19.0 sync plus rapide que 18.7 sync, plages disjointes.
- froid sans parallélisme : 19.0 sync plus rapide que 18.7 sync, jit off, plages disjointes.
- froid sans parallélisme : 18.7 sync, jit off plus rapide que 18.7 sync, plages disjointes.
- froid sans parallélisme : 18.7 worker et 18.7 worker, jit off : plages qui se recouvrent, pas d'écart lisible.
- froid sans parallélisme : 19.0 worker plus rapide que 19.0 sync, plages disjointes.
- froid sans parallélisme : 19.0 io_uring plus rapide que 19.0 sync, plages disjointes.
- chaud sans parallélisme : 19.0 worker plus rapide que 18.7 worker, plages disjointes.
- chaud sans parallélisme : 19.0 worker plus rapide que 18.7 worker, jit off, plages disjointes.
- chaud sans parallélisme : 19.0 sync plus rapide que 18.7 sync, plages disjointes.
- chaud sans parallélisme : 18.7 sync, jit off et 19.0 sync : plages qui se recouvrent, pas d'écart lisible.
- chaud sans parallélisme : 18.7 sync et 18.7 sync, jit off : plages qui se recouvrent, pas d'écart lisible.
- chaud sans parallélisme : 18.7 worker, jit off plus rapide que 18.7 worker, plages disjointes.
- chaud sans parallélisme : 19.0 worker plus rapide que 19.0 sync, plages disjointes.
- chaud sans parallélisme : 19.0 sync et 19.0 io_uring : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 19.0 worker plus rapide que 18.7 worker, plages disjointes.
- froid avec 2 workers : 18.7 worker, jit off et 19.0 worker : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 19.0 sync plus rapide que 18.7 sync, plages disjointes.
- froid avec 2 workers : 18.7 sync, jit off et 19.0 sync : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 18.7 sync et 18.7 sync, jit off : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 18.7 worker et 18.7 worker, jit off : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 19.0 sync et 19.0 worker : plages qui se recouvrent, pas d'écart lisible.
- froid avec 2 workers : 19.0 sync et 19.0 io_uring : plages qui se recouvrent, pas d'écart lisible.

## Réorganiser une table de 2 millions de lignes pendant que deux clients y écrivent (19.0)

| Commande | Durée de la commande | Écriture la plus lente | Écritures passées en 12 s | Lecture |
|---|---|---|---|---|
| aucune (témoin) | — | 16 à 313 | 166242 à 257962 | repère |
| `VACUUM FULL` | 844 à 1533 | 846 à 1539 | 139467 à 262791 | écritures bloquées |
| `REPACK` | 754 à 819 | 742 à 807 | 179195 à 229377 | écritures bloquées |
| `REPACK (CONCURRENTLY)` | 1032 à 1948 | 24 à 38 | 228055 à 240256 | écritures non bloquées |

## `EXPLAIN (ANALYZE, IO)` sur la 19.0

```
SET
Aggregate  (cost=58773.26..58773.28 rows=1 width=8) (actual time=211.313..211.313 rows=1.00 loops=1)
  Buffers: shared hit=2479 read=30931 dirtied=29680 written=28866
  ->  Seq Scan on pgbench_accounts  (cost=0.00..58773.26 rows=1 width=0) (actual time=0.083..176.432 rows=1465025.00 loops=1)
        Filter: (abalance <> 0)
        Rows Removed by Filter: 534975
        Prefetch: avg=28.98 max=64 capacity=94
        I/O: count=3160 waits=11 size=9.79 in-progress=3.04
        Buffers: shared hit=2479 read=30931 dirtied=29680 written=28866
Planning:
  Buffers: shared hit=45 read=15
Planning Time: 0.231 ms
Execution Time: 211.418 ms
```
