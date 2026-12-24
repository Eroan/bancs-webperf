# Résultats : ordre des balises du `head`

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent caddy-h3 : 476 ms ligne libre ; sonde lent nginx : 482 ms ligne libre ; sonde rapide caddy-h3 : 195 ms ligne libre ; sonde rapide nginx : 202 ms ligne libre.

## Témoins

- 288 premières visites, 9 par case ; protocoles : caddy-h3 h3, nginx h2 ; ressources par visite : 10 ; scripts exécutés : 5 sur 5 fichiers et un en ligne ; photo principale en LCP : 288.

## 1,6 Mbit/s et 150 ms, nginx, HTTP/2

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 1553 | 1551 | 1200 | 1572 | 1548 à 1584 | +0 | 1572 | 1548 à 1584 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 997 | 736 | 1533 | 1124 | 1100 à 1148 | -448 | 1544 | 1536 à 1964 | -28 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 863 | 779 | 1513 | 992 | 964 à 1028 | -580 | 1528 | 1496 à 1544 | -44 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 1552 | 1554 | 1192 | 1580 | 1560 à 1600 | +8 | 1580 | 1560 à 1600 | +8 |
| ordre courant d’un CMS | 46,2 % | 801 | 863 | 1500 | 992 | 976 à 1024 | -580 | 1512 | 1500 à 1528 | -60 |
| ordre exactement inverse | 67,5 % | 1184 | 1511 | 1924 | 1536 | 1520 à 1556 | -36 | 1928 | 1776 à 1964 | +356 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 1709 | 1708 | 1706 | 1728 | 1716 à 1748 | +156 | 1728 | 1716 à 1748 | +156 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 1791 | 1790 | 1345 | 1816 | 1796 à 1832 | +244 | 1816 | 1796 à 1832 | +244 |

## 1,6 Mbit/s et 150 ms, Caddy, HTTP/3

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 708 | 852 | 1459 | 984 | 840 à 1044 | +0 | 1468 | 1440 à 1508 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 702 | 708 | 1479 | 872 | 820 à 984 | -112 | 1492 | 1452 à 1540 | +24 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 667 | 804 | 1476 | 936 | 840 à 1000 | -48 | 1492 | 1444 à 1536 | +24 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 702 | 834 | 1457 | 948 | 920 à 1004 | -36 | 1464 | 1416 à 1500 | -4 |
| ordre courant d’un CMS | 46,2 % | 668 | 813 | 1454 | 932 | 916 à 976 | -52 | 1468 | 1440 à 1516 | +0 |
| ordre exactement inverse | 67,5 % | 719 | 1111 | 1494 | 1132 | 1024 à 1196 | +148 | 1512 | 1448 à 1572 | +44 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 760 | 911 | 1505 | 1040 | 892 à 1064 | +56 | 1516 | 1468 à 1552 | +48 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 845 | 999 | 1606 | 1124 | 980 à 1152 | +140 | 1616 | 1592 à 1668 | +148 |

## 9 Mbit/s et 60 ms, nginx, HTTP/2

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 468 | 468 | 366 | 492 | 476 à 508 | +0 | 492 | 476 à 508 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 336 | 290 | 545 | 460 | 444 à 576 | -32 | 560 | 480 à 648 | +68 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 305 | 291 | 448 | 436 | 420 à 476 | -56 | 460 | 444 à 516 | -32 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 467 | 469 | 371 | 496 | 476 à 516 | +4 | 496 | 476 à 516 | +4 |
| ordre courant d’un CMS | 46,2 % | 299 | 313 | 443 | 444 | 416 à 476 | -48 | 460 | 428 à 532 | -32 |
| ordre exactement inverse | 67,5 % | 362 | 437 | 544 | 460 | 444 à 476 | -32 | 556 | 500 à 572 | +64 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 490 | 490 | 387 | 508 | 492 à 564 | +16 | 508 | 492 à 564 | +16 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 505 | 503 | 405 | 544 | 504 à 568 | +52 | 544 | 504 à 568 | +52 |

## 9 Mbit/s et 60 ms, Caddy, HTTP/3

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 285 | 315 | 519 | 412 | 364 à 472 | +0 | 524 | 424 à 560 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 250 | 318 | 490 | 408 | 360 à 448 | -4 | 508 | 420 à 532 | -16 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 233 | 308 | 482 | 404 | 344 à 428 | -8 | 492 | 416 à 544 | -32 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 247 | 313 | 483 | 412 | 352 à 452 | +0 | 492 | 432 à 540 | -32 |
| ordre courant d’un CMS | 46,2 % | 235 | 308 | 470 | 392 | 360 à 444 | -20 | 484 | 428 à 532 | -40 |
| ordre exactement inverse | 67,5 % | 275 | 403 | 503 | 424 | 336 à 428 | +12 | 512 | 476 à 528 | -12 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 255 | 323 | 508 | 380 | 332 à 444 | -32 | 516 | 404 à 520 | -8 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 270 | 337 | 545 | 400 | 368 à 472 | -12 | 556 | 504 à 576 | +32 |

Durées en millisecondes, médianes, depuis le début de la navigation. Inversions : part des couples de balises placés à l’envers des poids de capo.js.
