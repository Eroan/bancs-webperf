# Résultats : modes de PHP-FPM, première page après une pause et rafales

Série du 2026-12-23, WordPress 7.2 sans extension, PHP 8.4.28 avec OPcache, `pm.max_children = 20`, quatre cœurs par pool. Médianes, en ms, premier octet.

Témoins : conformes (réponses 200, un processus neuf à chaque reprise en `ondemand`).

## Temps d'une page selon l'ancienneté du processus (20 processus)

| Requête servie par le processus | Temps | Écart avec un processus rodé |
|---|---|---|
| 1re | 26,9 | +3,0 |
| 2e | 23,5 | +0,0 |
| 3e | 23,6 | +0,0 |
| 5e | 23,4 | +0,0 |
| 10e | 23,8 | +0,0 |
| 11e à 20e | 23,9 | |

## Après 3 s sans visite (5 reprises)

| Mode | Première page | Page suivante | Rafale de 20 pages : médiane | Rafale : la plus lente | 20 pages qui attendent 500 ms : médiane | La plus lente |
|---|---|---|---|---|---|---|
| `static`, 20 processus | 43,3 | 22,6 | 84,0 | 112 | 583 | 594 |
| `dynamic`, 1 à 3 en réserve | 42,4 | 21,9 | 104 | 156 | 1 749 | 2 760 |
| `ondemand` | 54,6 | 24,0 | 230 | 320 | 1 642 | 2 792 |
