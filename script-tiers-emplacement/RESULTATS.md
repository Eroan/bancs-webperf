# Résultats : où placer un script tiers (100 Ko transmis, 120 ms de travail)

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 280 pages, 7 par case ; tous en h2 : oui ; élément du LCP : {'hero1.jpg': 140, 'hero2.jpg': 140} ; script tiers sorti du cache à la seconde page : 126 sur 126, à la première : 0 ; exécuté partout où il est posé : oui.
- Transmis : script tiers 100 Ko, feuille 14 Ko, HTML 26 Ko.

## 1,6 Mbit/s et 150 ms, première page

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 840 | 836 à 856 | 1524 | 1520 à 1524 | 1512 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 844 | 840 à 868 | 1532 | 1524 à 1552 | 2179 | 2051 | 2173 | 2171 à 2328 |
| `async` dans le `<head>`, après la feuille | 844 | 832 à 848 | 1528 | 1524 à 1544 | 2179 | 2051 | 2173 | 2162 à 2342 |
| `async fetchpriority="low"` dans le `<head>` | 844 | 836 à 848 | 1528 | 1520 à 1544 | 2181 | 2052 | 2175 | 2169 à 2322 |
| `defer` dans le `<head>` | 840 | 836 à 844 | 1528 | 1520 à 1540 | 2179 | 2050 | 2173 | 2161 à 2338 |
| `async` en fin de `<body>` | 840 | 832 à 856 | 1520 | 1520 à 1528 | 2329 | 2200 | 2323 | 2318 à 2329 |
| inséré après `load` | 840 | 836 à 860 | 1524 | 1520 à 1544 | 1510 | 2518 | 2641 | 2638 à 2663 |
| inséré après `load`, au repos (`requestIdleCallback`) | 844 | 836 à 904 | 1524 | 1520 à 1528 | 1512 | 2531 | 2653 | 2634 à 2660 |
| servi par le domaine du site, `async` dans le `<head>` | 840 | 832 à 856 | 2032 | 2020 à 2040 | 2031 | 1510 | 1632 | 1629 à 1648 |
| servi par le domaine du site, `defer` | 848 | 836 à 896 | 2028 | 2020 à 2044 | 2033 | 1514 | 1636 | 1627 à 1648 |

## 1,6 Mbit/s et 150 ms, page suivante, script et feuille en cache

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 284 | 264 à 288 | 980 | 972 à 988 | 973 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 408 | 272 à 420 | 980 | 964 à 992 | 974 | 260 | 389 | 383 à 399 |
| `async` dans le `<head>`, après la feuille | 280 | 268 à 412 | 980 | 968 à 988 | 971 | 254 | 388 | 381 à 394 |
| `async fetchpriority="low"` dans le `<head>` | 276 | 268 à 408 | 976 | 968 à 984 | 966 | 247 | 386 | 384 à 390 |
| `defer` dans le `<head>` | 272 | 268 à 292 | 968 | 964 à 992 | 963 | 245 | 418 | 416 à 426 |
| `async` en fin de `<body>` | 280 | 264 à 292 | 980 | 968 à 992 | 968 | 296 | 422 | 417 à 429 |
| inséré après `load` | 284 | 276 à 300 | 980 | 972 à 1000 | 974 | 975 | 1098 | 1090 à 1117 |
| inséré après `load`, au repos (`requestIdleCallback`) | 288 | 268 à 316 | 988 | 968 à 996 | 977 | 983 | 1108 | 1100 à 1115 |
| servi par le domaine du site, `async` dans le `<head>` | 280 | 268 à 400 | 972 | 964 à 980 | 966 | 247 | 384 | 373 à 390 |
| servi par le domaine du site, `defer` | 280 | 264 à 304 | 980 | 968 à 1004 | 966 | 247 | 417 | 414 à 427 |

## 9 Mbit/s et 60 ms, première page

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 340 | 336 à 356 | 456 | 444 à 456 | 441 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 340 | 336 à 356 | 432 | 424 à 452 | 742 | 612 | 735 | 677 à 785 |
| `async` dans le `<head>`, après la feuille | 340 | 336 à 372 | 432 | 424 à 456 | 708 | 578 | 701 | 687 à 767 |
| `async fetchpriority="low"` dans le `<head>` | 340 | 336 à 356 | 432 | 420 à 444 | 748 | 618 | 741 | 691 à 771 |
| `defer` dans le `<head>` | 340 | 336 à 340 | 428 | 424 à 436 | 686 | 557 | 680 | 674 à 745 |
| `async` en fin de `<body>` | 340 | 336 à 340 | 444 | 440 à 448 | 755 | 626 | 748 | 740 à 753 |
| inséré après `load` | 340 | 336 à 360 | 456 | 444 à 464 | 442 | 751 | 874 | 869 à 902 |
| inséré après `load`, au repos (`requestIdleCallback`) | 340 | 336 à 376 | 448 | 444 à 472 | 441 | 759 | 882 | 861 à 902 |
| servi par le domaine du site, `async` dans le `<head>` | 344 | 336 à 356 | 548 | 512 à 556 | 664 | 532 | 656 | 629 à 668 |
| servi par le domaine du site, `defer` | 340 | 336 à 356 | 540 | 536 à 564 | 662 | 531 | 655 | 653 à 680 |

## 9 Mbit/s et 60 ms, page suivante, script et feuille en cache

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 124 | 112 à 140 | 276 | 264 à 288 | 267 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 256 | 104 à 264 | 276 | 268 à 296 | 261 | 91 | 229 | 217 à 237 |
| `async` dans le `<head>`, après la feuille | 120 | 104 à 136 | 272 | 260 à 292 | 257 | 88 | 233 | 222 à 242 |
| `async fetchpriority="low"` dans le `<head>` | 120 | 112 à 260 | 276 | 264 à 296 | 266 | 89 | 231 | 228 à 239 |
| `defer` dans le `<head>` | 124 | 120 à 276 | 276 | 272 à 292 | 267 | 92 | 235 | 229 à 237 |
| `async` en fin de `<body>` | 260 | 116 à 276 | 276 | 256 à 292 | 265 | 102 | 232 | 230 à 234 |
| inséré après `load` | 124 | 116 à 144 | 276 | 256 à 280 | 269 | 270 | 394 | 374 à 398 |
| inséré après `load`, au repos (`requestIdleCallback`) | 124 | 112 à 140 | 264 | 260 à 280 | 254 | 269 | 392 | 375 à 399 |
| servi par le domaine du site, `async` dans le `<head>` | 120 | 104 à 276 | 276 | 272 à 292 | 267 | 91 | 231 | 223 à 235 |
| servi par le domaine du site, `defer` | 264 | 132 à 276 | 280 | 272 à 292 | 267 | 102 | 233 | 213 à 235 |

## Page suivante : premiers affichages retardés par le script sorti du cache

Critère : plus de 50 ms au-delà du plus lent des chargements sans script tiers.

| Place du script | 1,6 Mbit/s et 150 ms | 9 Mbit/s et 60 ms |
|---|---|---|
| aucun script tiers | 0 sur 7 | 0 sur 7 |
| `async` dans le `<head>`, avant la feuille de style | 5 sur 7 | 4 sur 7 |
| `async` dans le `<head>`, après la feuille | 3 sur 7 | 0 sur 7 |
| `async fetchpriority="low"` dans le `<head>` | 2 sur 7 | 2 sur 7 |
| `defer` dans le `<head>` | 0 sur 7 | 3 sur 7 |
| `async` en fin de `<body>` | 0 sur 7 | 5 sur 7 |
| inséré après `load` | 0 sur 7 | 0 sur 7 |
| inséré après `load`, au repos (`requestIdleCallback`) | 0 sur 7 | 0 sur 7 |
| servi par le domaine du site, `async` dans le `<head>` | 2 sur 7 | 3 sur 7 |
| servi par le domaine du site, `defer` | 0 sur 7 | 6 sur 7 |

Durées en millisecondes depuis le début de la navigation. « Mesure envoyée » : instant où le script tiers a fini son travail et envoie sa requête.
