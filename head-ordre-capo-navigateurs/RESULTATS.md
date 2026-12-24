# Résultats : blocages évités par l’ordre CAPO, dans trois moteurs

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; firefox 159.0 ; nginx 1.30.9 ; webkit 27.2.

## Témoins

- 595 premières visites, 7 par case ; protocole : h2 ; largeur de page : 390 px ; scripts exécutés : ordres complets 5, ordres avec tiers 3.

## Ordres complets, 1,6 Mbit/s et 150 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 1624 | 1612 à 1636 | 503 | 1267 | 1093 | 1082 à 1170 | 514 | 2161 | 1626 | 1612 à 1636 | 514 | 1282 |
| CAPO, photo et script `async` après les feuilles | 1044 | 1024 à 1072 | 501 | 1465 | 953 | 940 à 964 | 515 | 2153 | 943 | 934 à 981 | 518 | 1480 |
| ordre courant d’un CMS | 1052 | 1036 à 1068 | 511 | 1478 | 954 | 938 à 982 | 515 | 2155 | 940 | 930 à 963 | 517 | 2018 |
| ordre exactement inverse | 1344 | 1328 à 1360 | 1322 | 1875 | 1494 | 1474 à 1543 | 1482 | 2164 | 1479 | 1468 à 1498 | 1470 | 2150 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 1748 | 1732 à 1816 | 680 | 1391 | 1213 | 1191 à 1274 | 690 | 2272 | 1736 | 1729 à 1748 | 689 | 1393 |
| CAPO, les mêmes 30 Ko en haut | 1848 | 1828 à 1876 | 772 | 1485 | 1826 | 1814 à 1850 | 766 | 1602 | 1835 | 1829 à 1846 | 776 | 1480 |

## Ordres complets, 9 Mbit/s et 60 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 528 | 520 à 532 | 205 | 430 | 410 | 381 à 483 | 212 | 598 | 505 | 494 à 525 | 211 | 436 |
| CAPO, photo et script `async` après les feuilles | 468 | 456 à 476 | 206 | 468 | 376 | 369 à 390 | 209 | 601 | 364 | 355 à 383 | 207 | 475 |
| ordre courant d’un CMS | 472 | 452 à 492 | 210 | 474 | 372 | 361 à 378 | 209 | 598 | 355 | 344 à 369 | 205 | 566 |
| ordre exactement inverse | 468 | 448 à 488 | 447 | 542 | 506 | 486 à 514 | 486 | 599 | 481 | 478 à 527 | 475 | 594 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 568 | 552 à 644 | 273 | 463 | 435 | 425 à 470 | 280 | 609 | 526 | 506 à 546 | 282 | 460 |
| CAPO, les mêmes 30 Ko en haut | 560 | 552 à 648 | 284 | 466 | 547 | 527 à 552 | 288 | 475 | 536 | 521 à 551 | 289 | 467 |

## Ordres avec un script tiers synchrone de 600 ms, 1,6 Mbit/s et 150 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 1616 | 1584 à 1644 | 506 | 1531 | 1897 | 1806 à 1989 | 512 | 1950 | 2289 | 2246 à 2313 | 504 | 1942 |
| ordre courant d’un CMS | 1844 | 1644 à 1876 | 504 | 1541 | 1979 | 1963 à 1990 | 513 | 1960 | 1968 | 1962 à 1980 | 516 | 1950 |
| ordre exactement inverse | 1840 | 1820 à 1880 | 1819 | 1815 | 1986 | 1961 à 2004 | 1967 | 1964 | 1966 | 1951 à 1993 | 1955 | 1944 |

## Ordres avec un script tiers synchrone de 600 ms, 9 Mbit/s et 60 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 1024 | 1012 à 1048 | 203 | 481 | 1052 | 1029 à 1085 | 208 | 565 | 1243 | 1196 à 1355 | 207 | 566 |
| ordre courant d’un CMS | 1068 | 1060 à 1088 | 208 | 480 | 1070 | 1047 à 1090 | 207 | 558 | 1086 | 1049 à 1163 | 217 | 560 |
| ordre exactement inverse | 1084 | 1056 à 1200 | 1062 | 533 | 1068 | 1056 à 1090 | 1051 | 558 | 1066 | 1055 à 1083 | 1059 | 557 |

## Un blocage par page, 1,6 Mbit/s et 150 ms

| Blocage | Mesure | Chrome, bon ordre | mauvais ordre | écart | Firefox, bon ordre | mauvais ordre | écart | WebKit, bon ordre | mauvais ordre | écart |
|---|---|---|---|---|---|---|---|---|---|---|
| titre après un script synchrone de 1 s | titre lu | 494 | 1663 | +1169 | 508 | 1673 | +1165 | 505 | 1668 | +1163 |
| script injecteur après une feuille de 1 s | script injecté demandé | 495 | 1660 | +1165 | 508 | 1677 | +1169 | 503 | 1680 | +1177 |
| script injecteur après une feuille de 1 s | premier affichage | 1696 | 1684 | -12 | 1694 | 1691 | -3 | 1679 | 1684 | +5 |
| `meta charset` après 1 024 octets | premier affichage | 724 | 748 | +24 | 738 | 733 | -5 | 719 | 722 | +3 |
| `meta charset` après 1 024 octets | demandes du document | 1 | 1 | +0 | 1 | 1 | +0 | 1 | 1 | +0 |

Texte accentué lu juste dans les pages « codage » : 42 visites sur 42.

| Image choisie par un préchargement à `imagesrcset` (390 ou 980 px) | Chrome | WebKit |
|---|---|---|
| balise viewport avant | petite.jpg (7) | petite.jpg (7) |
| balise viewport après | moyenne.jpg (7) | moyenne.jpg (7) |

## Ce qui est demandé pendant qu’un script synchrone de 1 s bloque l’analyse, 1,6 Mbit/s et 150 ms

| Balise placée après le script | Chrome, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` | Firefox, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` | WebKit, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` |
|---|---|---|---|---|---|---|---|---|---|
| `<script async>` | 176 | 178 | 1342 | 188 | 188 | 189 | 179 | 180 | 180 |
| `@import` dans un `<style>` | 176 | 178 | 1342 | 188 | 189 | 190 | 179 | 181 | 182 |
| feuille de style | 176 | 178 | 1342 | 189 | 189 | 190 | 180 | 181 | 182 |
| `preload` de police | 176 | 178 | 1343 | 189 | 189 | 190 | 180 | 181 | 182 |
| `preload` d’image | 176 | 720 | 1343 | 190 | 192 | 192 | 553 | 708 | 709 |
| `modulepreload` | 176 | 180 | 1343 | 189 | 189 | 191 | 181 | 1345 | 1351 |
| `<script defer>` | 176 | 943 | 1343 | 189 | 189 | 191 | 183 | 182 | 183 |
| image du corps, `fetchpriority="high"` | 176 | 180 | 1343 | 189 | 189 | 191 | 183 | 182 | 183 |

## `preconnect` et script synchrone de 1 s, serveurs locaux sans bridage

| Page | Chrome : connexion ouverte à | Firefox | WebKit |
|---|---|---|---|
| `preconnect` seul | 11 (5 sur 5) | 14 (5 sur 5) | 11 (5 sur 5) |
| `preconnect` avant le script | 9 (5 sur 5) | 16 (5 sur 5) | 18 (5 sur 5) |
| `preconnect` après le script | 10 (5 sur 5) | 15 (5 sur 5) | 1019 (5 sur 5) |
| script seul, témoin sans `preconnect` | aucune connexion | aucune connexion | aucune connexion |

## `preconnect` vers le tiers dont le script est déjà dans le `head`, 1,6 Mbit/s et 150 ms, série complémentaire

105 visites, 7 par case.

| Ordre | Chrome : script tiers reçu | premier affichage | min à max | Firefox : script tiers reçu | premier affichage | min à max | WebKit : script tiers reçu | premier affichage | min à max |
|---|---|---|---|---|---|---|---|---|---|
| CAPO, `preconnect` en tête | 1622 | 1640 | 1592 à 1888 | 1853 | 1874 | 1815 à 2005 | 2289 | 2303 | 2193 à 2668 |
| CAPO, sans `preconnect` | 1583 | 1604 | 1596 à 1856 | 1856 | 1877 | 1792 à 1982 | 1854 | 1874 | 1854 à 1979 |
| CMS, `preconnect` en tête | 1695 | 1720 | 1616 à 1896 | 1969 | 1995 | 1922 à 2003 | 2289 | 2334 | 2253 à 2698 |
| CMS, `preconnect` après le script | 1690 | 1716 | 1612 à 1900 | 1955 | 1976 | 1945 à 2021 | 1947 | 1962 | 1920 à 2015 |
| CMS, sans `preconnect` | 1839 | 1860 | 1604 à 1908 | 1951 | 1970 | 1956 à 2025 | 1956 | 1968 | 1958 à 2000 |

Durées en millisecondes, médianes. Premier affichage, titre, script injecté et photo : depuis le début de la navigation. Tableaux de découverte et de `preconnect` : instant vu par le serveur, depuis l’arrivée de la demande du document.
