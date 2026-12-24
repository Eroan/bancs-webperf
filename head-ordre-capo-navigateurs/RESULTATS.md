# Résultats : blocages évités par l’ordre CAPO, dans trois moteurs

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; firefox 159.0 ; nginx 1.30.9 ; webkit 27.2.

## Témoins

- 595 premières visites, 7 par case ; protocole : h2 ; largeur de page : 390 px ; scripts exécutés : ordres complets 5, ordres avec tiers 3.

## Ordres complets, 1,6 Mbit/s et 150 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 1568 | 1548 à 1580 | 507 | 1192 | 1023 | 1011 à 1042 | 521 | 2336 | 1578 | 1556 à 1591 | 522 | 1201 |
| CAPO, photo et script `async` après les feuilles | 988 | 964 à 992 | 508 | 1506 | 890 | 882 à 911 | 517 | 2318 | 902 | 880 à 933 | 528 | 1539 |
| ordre courant d’un CMS | 984 | 976 à 1000 | 510 | 1502 | 891 | 880 à 918 | 515 | 2387 | 871 | 861 à 898 | 513 | 2356 |
| ordre exactement inverse | 1528 | 1524 à 1568 | 1508 | 1771 | 1542 | 1522 à 1589 | 1534 | 2190 | 1533 | 1518 à 1562 | 1527 | 2183 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 1728 | 1712 à 1736 | 569 | 1707 | 1102 | 1071 à 1127 | 585 | 2250 | 1752 | 1740 à 1769 | 573 | 1729 |
| CAPO, les mêmes 30 Ko en haut | 1816 | 1800 à 1832 | 654 | 1347 | 2043 | 1760 à 2065 | 657 | 2021 | 1842 | 1819 à 1864 | 659 | 1357 |

## Ordres complets, 9 Mbit/s et 60 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 488 | 480 à 512 | 220 | 388 | 354 | 338 à 379 | 215 | 636 | 480 | 460 à 598 | 205 | 361 |
| CAPO, photo et script `async` après les feuilles | 424 | 412 à 444 | 205 | 446 | 323 | 319 à 331 | 204 | 670 | 316 | 314 à 335 | 209 | 440 |
| ordre courant d’un CMS | 432 | 420 à 444 | 212 | 440 | 336 | 316 à 347 | 205 | 672 | 323 | 306 à 354 | 207 | 684 |
| ordre exactement inverse | 460 | 448 à 476 | 445 | 551 | 471 | 453 à 513 | 453 | 605 | 467 | 462 à 489 | 461 | 596 |
| CAPO, 30 Ko de JSON-LD à la fin du `head` | 500 | 488 à 512 | 216 | 387 | 371 | 363 à 390 | 223 | 551 | 529 | 486 à 544 | 236 | 407 |
| CAPO, les mêmes 30 Ko en haut | 520 | 508 à 528 | 232 | 400 | 517 | 401 à 586 | 236 | 507 | 535 | 488 à 618 | 229 | 402 |

## Ordres avec un script tiers synchrone de 600 ms, 1,6 Mbit/s et 150 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 2084 | 2060 à 2284 | 509 | 1459 | 2008 | 1975 à 2038 | 517 | 1871 | 2815 | 2798 à 2826 | 525 | 1863 |
| ordre courant d’un CMS | 2076 | 1968 à 2356 | 516 | 1462 | 2040 | 1988 à 2686 | 519 | 2000 | 2025 | 2017 à 2032 | 516 | 2009 |
| ordre exactement inverse | 2296 | 2036 à 2500 | 2274 | 1715 | 2325 | 2023 à 2675 | 2309 | 2006 | 2320 | 2019 à 2341 | 2304 | 2024 |

## Ordres avec un script tiers synchrone de 600 ms, 9 Mbit/s et 60 ms

| Ordre | Chrome : premier affichage | min à max | titre | photo reçue | Firefox : premier affichage | min à max | titre | photo reçue | WebKit : premier affichage | min à max | titre | photo reçue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CAPO | 1080 | 1056 à 1096 | 212 | 451 | 1066 | 1054 à 1202 | 206 | 514 | 1285 | 1249 à 1314 | 212 | 517 |
| ordre courant d’un CMS | 1076 | 1048 à 1144 | 206 | 448 | 1094 | 1070 à 1244 | 208 | 562 | 1086 | 1052 à 1146 | 216 | 574 |
| ordre exactement inverse | 1140 | 1060 à 1240 | 1116 | 475 | 1141 | 1059 à 1199 | 1128 | 574 | 1144 | 1057 à 1177 | 1134 | 621 |

## Un blocage par page, 1,6 Mbit/s et 150 ms

| Blocage | Mesure | Chrome, bon ordre | mauvais ordre | écart | Firefox, bon ordre | mauvais ordre | écart | WebKit, bon ordre | mauvais ordre | écart |
|---|---|---|---|---|---|---|---|---|---|---|
| titre après un script synchrone de 1 s | titre lu | 493 | 1670 | +1177 | 504 | 1690 | +1186 | 504 | 1676 | +1172 |
| script injecteur après une feuille de 1 s | script injecté demandé | 499 | 1674 | +1175 | 509 | 1684 | +1175 | 500 | 1680 | +1180 |
| script injecteur après une feuille de 1 s | premier affichage | 1684 | 1696 | +12 | 1699 | 1696 | -3 | 1687 | 1683 | -4 |
| `meta charset` après 1 024 octets | premier affichage | 732 | 732 | +0 | 743 | 740 | -3 | 735 | 740 | +5 |
| `meta charset` après 1 024 octets | demandes du document | 1 | 1 | +0 | 1 | 1 | +0 | 1 | 1 | +0 |

Texte accentué lu juste dans les pages « codage » : 42 visites sur 42.

| Image choisie par un préchargement à `imagesrcset` (390 ou 980 px) | Chrome | WebKit |
|---|---|---|
| balise viewport avant | petite.jpg (7) | petite.jpg (7) |
| balise viewport après | moyenne.jpg (7) | moyenne.jpg (7) |

## Ce qui est demandé pendant qu’un script synchrone de 1 s bloque l’analyse, 1,6 Mbit/s et 150 ms

| Balise placée après le script | Chrome, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` | Firefox, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` | WebKit, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>` |
|---|---|---|---|---|---|---|---|---|---|
| `<script async>` | 177 | 182 | 1345 | 189 | 191 | 193 | 181 | 181 | 183 |
| `@import` dans un `<style>` | 177 | 182 | 1345 | 189 | 191 | 194 | 181 | 182 | 183 |
| feuille de style | 177 | 182 | 1345 | 189 | 192 | 194 | 181 | 182 | 185 |
| `preload` de police | 177 | 182 | 1345 | 189 | 192 | 194 | 182 | 182 | 185 |
| `preload` d’image | 179 | 648 | 1345 | 189 | 193 | 197 | 480 | 648 | 648 |
| `modulepreload` | 177 | 186 | 1345 | 189 | 193 | 195 | 183 | 1354 | 1353 |
| `<script defer>` | 179 | 886 | 1347 | 189 | 193 | 196 | 183 | 182 | 185 |
| image du corps, `fetchpriority="high"` | 177 | 186 | 1347 | 189 | 193 | 196 | 183 | 182 | 185 |

## `preconnect` et script synchrone de 1 s, serveurs locaux sans bridage

| Page | Chrome : connexion ouverte à | Firefox | WebKit |
|---|---|---|---|
| `preconnect` seul | 10 (5 sur 5) | 15 (5 sur 5) | 17 (5 sur 5) |
| `preconnect` avant le script | 11 (5 sur 5) | 15 (5 sur 5) | 16 (5 sur 5) |
| `preconnect` après le script | 11 (5 sur 5) | 15 (5 sur 5) | 1028 (5 sur 5) |
| script seul, témoin sans `preconnect` | aucune connexion | aucune connexion | aucune connexion |

## `preconnect` vers le tiers dont le script est déjà dans le `head`, 1,6 Mbit/s et 150 ms, série complémentaire

105 visites, 7 par case.

| Ordre | Chrome : script tiers reçu | premier affichage | min à max | Firefox : script tiers reçu | premier affichage | min à max | WebKit : script tiers reçu | premier affichage | min à max |
|---|---|---|---|---|---|---|---|---|---|
| CAPO, `preconnect` en tête | 2073 | 2096 | 1960 à 2140 | 2010 | 2020 | 1958 à 2662 | 2797 | 2820 | 2786 à 2847 |
| CAPO, sans `preconnect` | 2059 | 2088 | 2068 à 2136 | 2013 | 2034 | 1979 à 2061 | 1976 | 1996 | 1970 à 2294 |
| CMS, `preconnect` en tête | 2066 | 2084 | 2052 à 2356 | 1994 | 2018 | 1984 à 2055 | 2794 | 2810 | 2795 à 2833 |
| CMS, `preconnect` après le script | 2060 | 2072 | 1976 à 2264 | 2018 | 2044 | 1999 à 2657 | 2013 | 2028 | 2011 à 2313 |
| CMS, sans `preconnect` | 2062 | 2080 | 1984 à 2096 | 2014 | 2037 | 1999 à 2045 | 2009 | 2016 | 1970 à 2326 |

Durées en millisecondes, médianes. Premier affichage, titre, script injecté et photo : depuis le début de la navigation. Tableaux de découverte et de `preconnect` : instant vu par le serveur, depuis l’arrivée de la demande du document.
