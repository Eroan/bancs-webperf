# Résultats : ordre des balises du `head`

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent caddy-h3 : 477 ms ligne libre ; sonde lent nginx : 477 ms ligne libre ; sonde rapide caddy-h3 : 203 ms ligne libre ; sonde rapide nginx : 206 ms ligne libre.

## Témoins

- 288 premières visites, 9 par case ; protocoles : caddy-h3 h3, nginx h2 ; ressources par visite : 10 ; scripts exécutés : 5 sur 5 fichiers et un en ligne ; photo principale en LCP : 288.

## 1,6 Mbit/s et 150 ms, nginx, HTTP/2

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 1607 | 1483 | 1270 | 1640 | 1616 à 1684 | +0 | 1640 | 1616 à 1684 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 1061 | 728 | 1608 | 1192 | 1184 à 1212 | -448 | 1616 | 1600 à 1636 | -24 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 920 | 770 | 1468 | 1040 | 1032 à 1060 | -600 | 1480 | 1468 à 1488 | -160 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 1546 | 1607 | 1274 | 1628 | 1624 à 1680 | -12 | 1628 | 1624 à 1680 | -12 |
| ordre courant d’un CMS | 46,2 % | 857 | 921 | 1465 | 1052 | 1028 à 1076 | -588 | 1476 | 1460 à 1508 | -164 |
| ordre exactement inverse | 67,5 % | 1280 | 1338 | 1886 | 1364 | 1344 à 1420 | -276 | 1892 | 1876 à 1924 | +252 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 1739 | 1606 | 1404 | 1760 | 1740 à 1784 | +120 | 1760 | 1740 à 1784 | +120 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 1811 | 1679 | 1479 | 1836 | 1812 à 1856 | +196 | 1836 | 1812 à 1856 | +196 |

## 1,6 Mbit/s et 150 ms, Caddy, HTTP/3

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 703 | 846 | 1465 | 964 | 920 à 1020 | +0 | 1480 | 1456 à 1540 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 680 | 813 | 1451 | 936 | 832 à 1000 | -28 | 1472 | 1416 à 1576 | -8 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 653 | 803 | 1447 | 924 | 864 à 1024 | -40 | 1456 | 1432 à 1500 | -24 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 699 | 848 | 1497 | 968 | 920 à 996 | +4 | 1504 | 1440 à 1548 | +24 |
| ordre courant d’un CMS | 46,2 % | 652 | 793 | 1458 | 920 | 896 à 932 | -44 | 1468 | 1440 à 1508 | -12 |
| ordre exactement inverse | 67,5 % | 718 | 1105 | 1485 | 1132 | 1056 à 1176 | +168 | 1496 | 1420 à 1568 | +16 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 748 | 844 | 1503 | 960 | 936 à 1064 | -4 | 1516 | 1464 à 1648 | +36 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 847 | 1000 | 1624 | 1128 | 1036 à 1148 | +164 | 1632 | 1596 à 1708 | +152 |

## 9 Mbit/s et 60 ms, nginx, HTTP/2

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 500 | 478 | 440 | 536 | 528 à 556 | +0 | 536 | 528 à 556 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 380 | 288 | 503 | 500 | 484 à 580 | -36 | 516 | 496 à 580 | -20 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 353 | 285 | 474 | 472 | 452 à 480 | -64 | 488 | 464 à 504 | -48 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 487 | 499 | 438 | 544 | 524 à 572 | +8 | 544 | 524 à 572 | +8 |
| ordre courant d’un CMS | 46,2 % | 346 | 357 | 477 | 484 | 464 à 500 | -52 | 500 | 484 à 516 | -36 |
| ordre exactement inverse | 67,5 % | 435 | 445 | 542 | 460 | 444 à 564 | -76 | 548 | 540 à 636 | +12 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 517 | 493 | 455 | 552 | 544 à 656 | +16 | 552 | 544 à 656 | +16 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 532 | 508 | 472 | 572 | 552 à 688 | +36 | 572 | 552 à 688 | +36 |

## 9 Mbit/s et 60 ms, Caddy, HTTP/3

| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |
|---|---|---|---|---|---|---|---|---|---|---|
| ordre CAPO | 0,0 % | 239 | 307 | 492 | 416 | 344 à 448 | +0 | 508 | 424 à 572 | +0 |
| CAPO, photo préchargée après les feuilles | 1,2 % | 244 | 307 | 487 | 392 | 360 à 440 | -24 | 496 | 448 à 564 | -12 |
| CAPO, photo et script `async` après les feuilles | 2,0 % | 238 | 306 | 485 | 360 | 344 à 424 | -56 | 492 | 420 à 512 | -16 |
| CAPO, feuilles avant le script synchrone | 1,2 % | 241 | 312 | 487 | 412 | 360 à 444 | -4 | 492 | 444 à 520 | -16 |
| ordre courant d’un CMS | 46,2 % | 239 | 306 | 485 | 380 | 356 à 416 | -36 | 496 | 412 à 556 | -12 |
| ordre exactement inverse | 67,5 % | 276 | 375 | 483 | 384 | 352 à 436 | -32 | 492 | 448 à 536 | -16 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 0,0 % | 251 | 274 | 496 | 376 | 356 à 384 | -40 | 512 | 448 à 516 | +4 |
| CAPO, les mêmes 30 Ko en haut du `head` | 2,3 % | 262 | 327 | 505 | 380 | 348 à 588 | -36 | 512 | 440 à 712 | +4 |

Durées en millisecondes, médianes, depuis le début de la navigation. Inversions : part des couples de balises placés à l’envers des poids de capo.js.
