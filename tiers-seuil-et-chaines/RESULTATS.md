# Résultats : nombre de domaines tiers, gestionnaire de balises et remèdes

Fichier produit par `synthese.py`. chrome 159.0.8154.113 chrome 159.0.8154.113, firefox 159.0, webkit 27.2 nginx version: nginx/1.30.9. Médianes de 9 visites par page et par réseau, scripts tiers de 50 Ko compressés.

Témoins : 270 visites ; scripts et domaines conformes à l'attendu sur 270 ; photo élément du LCP sur 270.

## 1,6 Mbit/s et 150 ms

| Page | Premier affichage (ms) | LCP (ms) | min à max | Écart de LCP (ms) | Écart | LCP retardé de plus de 10 % | Photo demandée (ms) | Dernier tiers reçu (ms) | `load` (ms) |
|---|---|---|---|---|---|---|---|---|---|
| aucun tiers | 856 | 1 536 | 1 488 à 1 552 | +0 | +0 % | 0 sur 9 | 493 | 0 | 1 658 |
| 1 domaine | 844 | 1 460 | 1 364 à 1 644 | -76 | -5 % | 0 sur 9 | 498 | 1 918 | 1 928 |
| 2 domaines | 844 | 1 528 | 1 428 à 1 680 | -8 | -1 % | 0 sur 9 | 500 | 2 193 | 2 197 |
| 3 domaines | 760 | 1 564 | 1 420 à 1 724 | +28 | +2 % | 1 sur 9 | 493 | 2 477 | 2 480 |
| 4 domaines | 844 | 1 644 | 1 400 à 1 812 | +108 | +7 % | 1 sur 9 | 497 | 2 765 | 2 768 |
| 6 domaines | 852 | 1 784 | 1 420 à 1 936 | +248 | +16 % | 7 sur 9 | 497 | 3 336 | 3 340 |
| 8 domaines | 852 | 1 900 | 1 496 à 2 056 | +364 | +24 % | 7 sur 9 | 495 | 3 894 | 3 898 |
| 10 domaines | 852 | 2 040 | 1 648 à 3 436 | +504 | +33 % | 8 sur 9 | 499 | 4 469 | 4 471 |
| gestionnaire de balises qui en insère neuf | 860 | 1 472 | 1 432 à 1 600 | -64 | -4 % | 0 sur 9 | 498 | 4 857 | 4 859 |
| le même gestionnaire, inséré après `load` | 764 | 1 516 | 1 496 à 1 588 | -20 | -1 % | 0 sur 9 | 507 | 5 465 | 1 636 |
| 10 domaines, `async fetchpriority="low"` | 776 | 1 988 | 1 460 à 2 052 | +452 | +29 % | 5 sur 9 | 495 | 4 468 | 4 471 |
| 10 domaines, `defer` | 860 | 2 040 | 1 688 à 2 480 | +504 | +33 % | 8 sur 9 | 497 | 4 470 | 4 479 |
| 10 scripts sur un seul domaine tiers | 860 | 1 524 | 1 464 à 1 672 | -12 | -1 % | 0 sur 9 | 497 | 4 402 | 4 404 |
| 10 scripts sur le domaine du site | 760 | 1 648 | 1 624 à 1 688 | +112 | +7 % | 0 sur 9 | 500 | 4 064 | 4 327 |
| 1 domaine, script synchrone avant la feuille | 1 824 | 1 824 | 1 656 à 1 900 | +288 | +19 % | 8 sur 9 | 501 | 1 793 | 2 024 |

## 9 Mbit/s et 60 ms

| Page | Premier affichage (ms) | LCP (ms) | min à max | Écart de LCP (ms) | Écart | LCP retardé de plus de 10 % | Photo demandée (ms) | Dernier tiers reçu (ms) | `load` (ms) |
|---|---|---|---|---|---|---|---|---|---|
| aucun tiers | 308 | 496 | 488 à 552 | +0 | +0 % | 1 sur 9 | 202 | 0 | 513 |
| 1 domaine | 352 | 492 | 456 à 552 | -4 | -1 % | 1 sur 9 | 212 | 609 | 613 |
| 2 domaines | 312 | 496 | 460 à 596 | +0 | +0 % | 1 sur 9 | 208 | 634 | 637 |
| 3 domaines | 356 | 512 | 496 à 532 | +16 | +3 % | 0 sur 9 | 204 | 671 | 673 |
| 4 domaines | 344 | 508 | 456 à 536 | +12 | +2 % | 0 sur 9 | 205 | 702 | 705 |
| 6 domaines | 356 | 544 | 456 à 612 | +48 | +10 % | 4 sur 9 | 209 | 810 | 812 |
| 8 domaines | 356 | 552 | 468 à 584 | +56 | +11 % | 6 sur 9 | 206 | 901 | 903 |
| 10 domaines | 360 | 576 | 456 à 704 | +80 | +16 % | 7 sur 9 | 205 | 1 004 | 1 006 |
| gestionnaire de balises qui en insère neuf | 368 | 496 | 456 à 524 | +0 | +0 % | 0 sur 9 | 210 | 1 257 | 1 260 |
| le même gestionnaire, inséré après `load` | 308 | 488 | 472 à 512 | -8 | -2 % | 0 sur 9 | 210 | 1 481 | 506 |
| 10 domaines, `async fetchpriority="low"` | 360 | 580 | 464 à 592 | +84 | +17 % | 7 sur 9 | 204 | 999 | 1 000 |
| 10 domaines, `defer` | 360 | 576 | 460 à 592 | +80 | +16 % | 6 sur 9 | 211 | 1 006 | 1 009 |
| 10 scripts sur un seul domaine tiers | 360 | 492 | 452 à 536 | -4 | -1 % | 0 sur 9 | 205 | 1 080 | 1 084 |
| 10 scripts sur le domaine du site | 348 | 544 | 504 à 564 | +48 | +10 % | 3 sur 9 | 213 | 958 | 1 011 |
| 1 domaine, script synchrone avant la feuille | 612 | 612 | 552 à 672 | +116 | +23 % | 9 sur 9 | 207 | 587 | 666 |

## Les trois moteurs, chacun face à sa page sans tiers

### 1,6 Mbit/s et 150 ms

| Page | Chrome : photo reçue (ms) | Chrome : premier affichage (ms) | Firefox : photo reçue (ms) | Firefox : premier affichage (ms) | WebKit : photo reçue (ms) | WebKit : premier affichage (ms) |
|---|---|---|---|---|---|---|
| aucun tiers | 1 529 (+0) | 856 | 1 633 (+0) | 773 | 1 630 (+0) | 756 |
| 2 domaines | 1 519 (-10) | 864 | 1 815 (+182) | 831 | 1 755 (+125) | 765 |
| 4 domaines | 1 671 (+142) | 872 | 1 923 (+290) | 885 | 1 882 (+252) | 766 |
| 10 domaines | 2 026 (+497) | 768 | 2 291 (+658) | 780 | 2 229 (+599) | 755 |
| gestionnaire de balises qui en insère neuf | 1 407 (-122) | 776 | 1 811 (+178) | 882 | 1 688 (+58) | 756 |
| 1 domaine, script synchrone avant la feuille | 1 424 (-105) | 1 832 | 1 843 (+210) | 1 972 | 1 839 (+209) | 1 940 |

### 9 Mbit/s et 60 ms

| Page | Chrome : photo reçue (ms) | Chrome : premier affichage (ms) | Firefox : photo reçue (ms) | Firefox : premier affichage (ms) | WebKit : photo reçue (ms) | WebKit : premier affichage (ms) |
|---|---|---|---|---|---|---|
| aucun tiers | 503 (+0) | 360 | 545 (+0) | 361 | 506 (+0) | 297 |
| 2 domaines | 505 (+2) | 360 | 545 (+0) | 362 | 523 (+17) | 302 |
| 4 domaines | 505 (+2) | 356 | 562 (+17) | 328 | 550 (+44) | 308 |
| 10 domaines | 577 (+74) | 364 | 614 (+69) | 363 | 599 (+93) | 302 |
| gestionnaire de balises qui en insère neuf | 476 (-27) | 352 | 541 (-4) | 361 | 528 (+22) | 319 |
| 1 domaine, script synchrone avant la feuille | 488 (-15) | 624 | 525 (-20) | 640 | 544 (+38) | 633 |

Médianes de 7 visites par moteur. Entre parenthèses : écart avec la page sans tiers du même moteur.
