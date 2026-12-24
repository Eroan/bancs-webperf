# Résultats : scripts tiers, poids, domaines ou calcul

Médianes de 7 visites par cas et par réseau. chrome 159.0.8154.113 chrome 159.0.8154.113, firefox 159.0, webkit 27.2 nginx version: nginx/1.30.9

## Réseau lent (1,6 Mbit/s, 150 ms)

### Photo dans le HTML : poids, sur dix domaines

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 744 | 1 452 | +0 % | 1 518 | 1 518 | 0 | 0 sur 7 |
| 250 Ko, 10 domaines | 748 | 1 376 | -5 % | 1 529 | 2 940 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 760 | 1 428 | -2 % | 1 576 | 4 244 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines | 756 | 1 384 | -5 % | 1 536 | 6 835 | 0 | 0 sur 7 |
| 2 000 Ko, 10 domaines | 752 | 1 404 | -3 % | 1 555 | 11 989 | 0 | 0 sur 7 |

### Photo dans le HTML : nombre de domaines, à 500 Ko

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 500 Ko, 1 domaine | 752 | 1 376 | -5 % | 1 535 | 4 764 | 0 | 0 sur 7 |
| 500 Ko, 5 domaines | 752 | 1 408 | -3 % | 1 555 | 4 180 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 760 | 1 428 | -2 % | 1 576 | 4 244 | 0 | 0 sur 7 |
| 500 Ko, 15 domaines | 756 | 1 392 | -4 % | 1 545 | 4 558 | 0 | 0 sur 7 |
| 500 Ko, 30 domaines | 760 | 1 400 | -4 % | 1 543 | 5 019 | 0 | 0 sur 7 |

### Photo dans le HTML : moment et calcul

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 1 000 Ko, 10 domaines | 756 | 1 384 | -5 % | 1 536 | 6 835 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines, en fin de corps | 752 | 1 464 | +1 % | 1 537 | 6 885 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines, après `load` | 748 | 1 440 | -1 % | 1 515 | 1 516 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 760 | 1 428 | -2 % | 1 576 | 4 244 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 744 | 1 412 | -3 % | 1 568 | 4 341 | 501 | 0 sur 7 |

### Photo insérée par un script maison

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 752 | 1 700 | +0 % | 997 | 1 689 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 764 | 1 960 | +15 % | 1 001 | 4 316 | 0 | 5 sur 7 |
| 2 000 Ko, 10 domaines | 760 | 2 104 | +24 % | 999 | 12 058 | 0 | 4 sur 7 |
| 2 000 Ko, 10 domaines, après `load` | 748 | 1 696 | -0 % | 994 | 1 683 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 752 | 1 752 | +3 % | 994 | 4 410 | 500 | 3 sur 7 |
| 500 Ko, 10 domaines, après `load`, 100 ms de calcul par script | 748 | 1 688 | -1 % | 990 | 1 681 | 501 | 0 sur 7 |

## Réseau rapide (9 Mbit/s, 60 ms)

### Photo dans le HTML : poids, sur dix domaines

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 308 | 468 | +0 % | 463 | 463 | 0 | 1 sur 7 |
| 250 Ko, 10 domaines | 292 | 420 | -10 % | 442 | 709 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 308 | 420 | -10 % | 444 | 923 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines | 304 | 424 | -9 % | 443 | 1 380 | 0 | 0 sur 7 |
| 2 000 Ko, 10 domaines | 304 | 432 | -8 % | 448 | 2 317 | 0 | 0 sur 7 |

### Photo dans le HTML : nombre de domaines, à 500 Ko

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 500 Ko, 1 domaine | 308 | 428 | -9 % | 449 | 1 233 | 0 | 0 sur 7 |
| 500 Ko, 5 domaines | 312 | 432 | -8 % | 454 | 923 | 0 | 1 sur 7 |
| 500 Ko, 10 domaines | 308 | 420 | -10 % | 444 | 923 | 0 | 0 sur 7 |
| 500 Ko, 15 domaines | 300 | 432 | -8 % | 444 | 1 041 | 0 | 0 sur 7 |
| 500 Ko, 30 domaines | 308 | 424 | -9 % | 445 | 1 221 | 0 | 0 sur 7 |

### Photo dans le HTML : moment et calcul

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| 1 000 Ko, 10 domaines | 304 | 424 | -9 % | 443 | 1 380 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines, en fin de corps | 300 | 464 | -1 % | 454 | 1 447 | 0 | 0 sur 7 |
| 1 000 Ko, 10 domaines, après `load` | 292 | 460 | -2 % | 460 | 460 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 308 | 420 | -10 % | 444 | 923 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 296 | 420 | -10 % | 441 | 1 499 | 500 | 0 sur 7 |

### Photo insérée par un script maison

| Tiers | Premier affichage (ms) | LCP (ms) | Écart de LCP | Scripts maison exécutés (ms) | `load` (ms) | Tâches longues, au-delà de 50 ms (ms) | Visites au LCP retardé de plus de 10 % |
|---|---|---|---|---|---|---|---|
| aucun tiers | 296 | 508 | +0 % | 328 | 497 | 0 | 0 sur 7 |
| 500 Ko, 10 domaines | 312 | 512 | +1 % | 334 | 977 | 0 | 0 sur 7 |
| 2 000 Ko, 10 domaines | 296 | 496 | -2 % | 327 | 2 351 | 0 | 0 sur 7 |
| 2 000 Ko, 10 domaines, après `load` | 308 | 508 | +0 % | 330 | 496 | 0 | 1 sur 7 |
| 500 Ko, 10 domaines, 100 ms de calcul par script | 304 | 508 | +0 % | 329 | 1 555 | 500 | 0 sur 7 |
| 500 Ko, 10 domaines, après `load`, 100 ms de calcul par script | 304 | 512 | +1 % | 329 | 504 | 500 | 1 sur 7 |

## Les trois moteurs, chacun face à sa page sans tiers

### Réseau lent

| Moteur | Photo | Photo reçue, sans tiers (ms) | 500 Ko de tiers | 2 000 Ko de tiers | Photo demandée (ms) | Premier tiers demandé (ms) | Deuxième tiers, premier octet (ms) |
|---|---|---|---|---|---|---|---|
| Chrome | dans le HTML | 1 753 | 1 715 (-38) | 1 708 (-45) | 820 | 2 100 | 2 682 |
| Firefox | dans le HTML | 1 538 | 1 604 (+66) | 1 617 (+79) | 516 | 1 102 | 2 038 |
| WebKit | dans le HTML | 1 520 | 1 617 (+97) | 1 615 (+95) | 505 | 1 098 | 1 963 |
| Chrome | insérée par script | 2 014 | 2 006 (-8) | 2 010 (-4) | 1 317 | 2 172 | 2 746 |
| Firefox | insérée par script | 1 725 | 1 722 (-3) | 1 703 (-22) | 1 005 | 1 010 | 2 069 |
| WebKit | insérée par script | 1 687 | 1 754 (+67) | 1 690 (+3) | 1 006 | 1 010 | 2 028 |

### Réseau rapide

| Moteur | Photo | Photo reçue, sans tiers (ms) | 500 Ko de tiers | 2 000 Ko de tiers | Photo demandée (ms) | Premier tiers demandé (ms) | Deuxième tiers, premier octet (ms) |
|---|---|---|---|---|---|---|---|
| Chrome | dans le HTML | 584 | 557 (-27) | 551 (-33) | 343 | 651 | 780 |
| Firefox | dans le HTML | 446 | 454 (+8) | 457 (+11) | 224 | 369 | 514 |
| WebKit | dans le HTML | 446 | 445 (-1) | 450 (+4) | 210 | 356 | 481 |
| Chrome | insérée par script | 632 | 624 (-8) | 620 (-12) | 458 | 687 | 826 |
| Firefox | insérée par script | 506 | 508 (+2) | 495 (-11) | 336 | 355 | 570 |
| WebKit | insérée par script | 505 | 505 (+0) | 500 (-5) | 334 | 351 | 560 |

Médianes de 5 visites par moteur, page et réseau. Les tiers sont ceux de la page à 2 000 Ko dans les trois dernières colonnes.
