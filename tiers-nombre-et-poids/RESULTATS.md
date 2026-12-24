# Résultats : scripts tiers, poids, domaines ou calcul

Médianes de 7 visites par cas et par réseau. chrome 159.0.8154.113 chrome 159.0.8154.113, firefox 159.0, webkit 27.2 nginx version: nginx/1.30.9

## Réseau lent (1,6 Mbit/s, 150 ms)

### Photo dans le HTML : poids, sur dix domaines

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 836 | 1 528 | +0 % | 1 651 | 1 651 | 0 | 0 sur 7 |
| 250 Ko, 10 domaines | 868 | 2 040 | +34 % | 2 898 | 3 128 | 0 | 7 sur 7 |
| 500 Ko, 10 domaines | 772 | 2 040 | +34 % | 2 310 | 4 478 | 0 | 7 sur 7 |
| 1 000 Ko, 10 domaines | 884 | 2 048 | +34 % | 3 811 | 7 177 | 0 | 7 sur 7 |
| 2 000 Ko, 10 domaines | 860 | 2 036 | +33 % | 2 421 | 12 543 | 0 | 6 sur 7 |

### Photo dans le HTML : nombre de domaines, à 500 Ko

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 500 Ko, 1 domaine | 848 | 1 468 | -4 % | 1 722 | 4 367 | 0 | 0 sur 7 |
| 500 Ko, 5 domaines | 812 | 1 652 | +8 % | 1 954 | 4 396 | 0 | 2 sur 7 |
| 500 Ko, 10 domaines | 772 | 2 040 | +34 % | 2 310 | 4 478 | 0 | 7 sur 7 |
| 500 Ko, 15 domaines | 856 | 2 028 | +33 % | 3 495 | 4 771 | 0 | 6 sur 7 |
| 500 Ko, 30 domaines | 864 | 2 056 | +35 % | 2 334 | 5 260 | 0 | 6 sur 7 |

### Photo dans le HTML : moment et calcul

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 1 000 Ko, 10 domaines | 884 | 2 048 | +34 % | 3 811 | 7 177 | 0 | 7 sur 7 |
| 1 000 Ko, 10 domaines, en fin de corps | 852 | 2 176 | +42 % | 2 292 | 7 169 | 0 | 7 sur 7 |
| 1 000 Ko, 10 domaines, après `load` | 784 | 1 528 | +0 % | 1 640 | 1 641 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 772 | 2 040 | +34 % | 2 310 | 4 478 | 0 | 7 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 772 | 1 652 | +8 % | 2 281 | 4 857 | 501 | 3 sur 7 |

### Photo insérée par un script maison

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 852 | 1 824 | +0 % | 1 113 | 1 818 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 756 | 3 904 | +114 % | 1 225 | 4 457 | 0 | 7 sur 7 |
| 2 000 Ko, 10 domaines | 860 | 3 980 | +118 % | 1 212 | 12 540 | 0 | 7 sur 7 |
| 2 000 Ko, 10 domaines, après `load` | 836 | 1 820 | -0 % | 1 108 | 1 816 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 852 | 3 880 | +113 % | 1 196 | 4 836 | 501 | 7 sur 7 |
| 500 Ko, 10 domaines, après `load`, 100 ms de calcul par script | 860 | 1 836 | +1 % | 1 117 | 1 824 | 500 | 0 sur 7 |

## Réseau rapide (9 Mbit/s, 60 ms)

### Photo dans le HTML : poids, sur dix domaines

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 360 | 504 | +0 % | 524 | 524 | 0 | 1 sur 7 |
| 250 Ko, 10 domaines | 356 | 580 | +15 % | 627 | 762 | 0 | 6 sur 7 |
| 500 Ko, 10 domaines | 372 | 592 | +17 % | 634 | 1 020 | 0 | 7 sur 7 |
| 1 000 Ko, 10 domaines | 308 | 472 | -6 % | 605 | 1 469 | 0 | 1 sur 7 |
| 2 000 Ko, 10 domaines | 312 | 484 | -4 % | 616 | 2 437 | 0 | 3 sur 7 |

### Photo dans le HTML : nombre de domaines, à 500 Ko

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 500 Ko, 1 domaine | 348 | 488 | -3 % | 528 | 1 089 | 0 | 0 sur 7 |
| 500 Ko, 5 domaines | 356 | 532 | +6 % | 588 | 1 002 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 372 | 592 | +17 % | 634 | 1 020 | 0 | 7 sur 7 |
| 500 Ko, 15 domaines | 340 | 576 | +14 % | 621 | 1 147 | 0 | 5 sur 7 |
| 500 Ko, 30 domaines | 352 | 580 | +15 % | 617 | 1 283 | 0 | 5 sur 7 |

### Photo dans le HTML : moment et calcul

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 1 000 Ko, 10 domaines | 308 | 472 | -6 % | 605 | 1 469 | 0 | 1 sur 7 |
| 1 000 Ko, 10 domaines, en fin de corps | 356 | 592 | +17 % | 610 | 1 476 | 0 | 6 sur 7 |
| 1 000 Ko, 10 domaines, après `load` | 348 | 508 | +1 % | 519 | 519 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 372 | 592 | +17 % | 634 | 1 020 | 0 | 7 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 352 | 576 | +14 % | 628 | 1 901 | 500 | 5 sur 7 |

### Photo insérée par un script maison

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 352 | 596 | +0 % | 426 | 591 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 360 | 916 | +54 % | 432 | 1 020 | 0 | 7 sur 7 |
| 2 000 Ko, 10 domaines | 360 | 936 | +57 % | 432 | 2 451 | 0 | 7 sur 7 |
| 2 000 Ko, 10 domaines, après `load` | 356 | 596 | +0 % | 424 | 583 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 356 | 968 | +62 % | 428 | 1 898 | 500 | 7 sur 7 |
| 500 Ko, 10 domaines, après `load`, 100 ms de calcul par script | 352 | 588 | -1 % | 417 | 578 | 500 | 1 sur 7 |

## Contre-épreuve : file du réseau de 100 paquets au lieu de 1 000

Mêmes pages, Chrome seul ; écart de LCP avec la page sans tiers de la même série.

| Tiers | Lent, file de 1 000 (ms) | Lent, file de 100 (ms) | Rapide, file de 1 000 (ms) | Rapide, file de 100 (ms) |
|---|---|---|---|---|
| aucun tiers | 1 528 (+0 %, 0 sur 7) | 1 540 (+0 %, 0 sur 7) | 504 (+0 %, 1 sur 7) | 500 (+0 %, 0 sur 7) |
| 500 Ko, 1 domaine | 1 468 (-4 %, 0 sur 7) | 1 468 (-5 %, 0 sur 7) | 488 (-3 %, 0 sur 7) | 480 (-4 %, 0 sur 7) |
| 500 Ko, 5 domaines | 1 652 (+8 %, 2 sur 7) | 1 704 (+11 %, 6 sur 7) | 532 (+6 %, 0 sur 7) | 520 (+4 %, 0 sur 7) |
| 500 Ko, 10 domaines | 2 040 (+34 %, 7 sur 7) | 2 044 (+33 %, 5 sur 7) | 592 (+17 %, 7 sur 7) | 572 (+14 %, 5 sur 7) |
| 2 000 Ko, 10 domaines | 2 036 (+33 %, 6 sur 7) | 2 040 (+32 %, 5 sur 7) | 484 (-4 %, 3 sur 7) | 580 (+16 %, 6 sur 7) |
| aucun tiers, photo insérée par script | 1 824 (+0 %, 0 sur 7) | 1 828 (+0 %, 0 sur 7) | 596 (+0 %, 0 sur 7) | 596 (+0 %, 1 sur 7) |
| 500 Ko, 10 domaines, photo insérée par script | 3 904 (+114 %, 7 sur 7) | 3 432 (+88 %, 7 sur 7) | 916 (+54 %, 7 sur 7) | 832 (+40 %, 7 sur 7) |
| 2 000 Ko, 10 domaines, photo insérée par script | 3 980 (+118 %, 7 sur 7) | 3 640 (+99 %, 7 sur 7) | 936 (+57 %, 7 sur 7) | 816 (+37 %, 7 sur 7) |

Entre parenthèses : écart, puis visites au LCP retardé de plus de 10 %.

## Les trois moteurs, chacun face à sa page sans tiers

### Réseau lent

| Moteur | Photo | Photo reçue, sans tiers (ms) | 500 Ko de tiers | 2 000 Ko de tiers | Photo demandée (ms) | Premier tiers demandé (ms) | Deuxième tiers, premier octet (ms) |
|---|---|---|---|---|---|---|---|
| Chrome | dans le HTML | 1 521 | 2 042 (+521) | 2 027 (+506) | 500 | 986 | 1 455 |
| Firefox | dans le HTML | 1 659 | 2 268 (+609) | 2 277 (+618) | 520 | 1 004 | 1 492 |
| WebKit | dans le HTML | 1 620 | 2 234 (+614) | 2 235 (+615) | 513 | 994 | 1 483 |
| Chrome | insérée par script | 1 816 | 3 881 (+2065) | 3 907 (+2091) | 1 201 | 981 | 1 260 |
| Firefox | insérée par script | 1 815 | 3 870 (+2055) | 3 887 (+2072) | 1 203 | 1 001 | 1 253 |
| WebKit | insérée par script | 1 791 | 3 831 (+2040) | 3 876 (+2085) | 1 203 | 1 002 | 1 239 |

### Réseau rapide

| Moteur | Photo | Photo reçue, sans tiers (ms) | 500 Ko de tiers | 2 000 Ko de tiers | Photo demandée (ms) | Premier tiers demandé (ms) | Deuxième tiers, premier octet (ms) |
|---|---|---|---|---|---|---|---|
| Chrome | dans le HTML | 498 | 566 (+68) | 578 (+80) | 209 | 367 | 470 |
| Firefox | dans le HTML | 538 | 614 (+76) | 608 (+70) | 220 | 376 | 484 |
| WebKit | dans le HTML | 512 | 593 (+81) | 594 (+82) | 218 | 372 | 468 |
| Chrome | insérée par script | 574 | 905 (+331) | 908 (+334) | 422 | 360 | 437 |
| Firefox | insérée par script | 595 | 889 (+294) | 899 (+304) | 434 | 378 | 451 |
| WebKit | insérée par script | 580 | 885 (+305) | 889 (+309) | 412 | 375 | 445 |

Médianes de 7 visites par moteur, page et réseau. Les tiers sont ceux de la page à 2 000 Ko dans les trois dernières colonnes.
