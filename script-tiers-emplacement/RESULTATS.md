# Résultats : où placer un script tiers (100 Ko transmis, 120 ms de travail)

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 440 pages, 11 par case ; tous en h2 : oui ; élément du LCP : {'hero1.jpg': 220, 'hero2.jpg': 220} ; script tiers sorti du cache à la seconde page : 198 sur 198, à la première : 0 ; exécuté partout où il est posé : oui.
- Transmis : script tiers 100 Ko, feuille 14 Ko, HTML 26 Ko.

## 1,6 Mbit/s et 150 ms, première page

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 948 | 940 à 960 | 1664 | 1656 à 1680 | 1656 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 956 | 948 à 1000 | 1524 | 1504 à 1552 | 2444 | 2316 | 2438 | 2347 à 2465 |
| `async` dans le `<head>`, après la feuille | 956 | 940 à 988 | 1540 | 1508 à 1592 | 2445 | 2318 | 2440 | 2321 à 2484 |
| `async fetchpriority="low"` dans le `<head>` | 956 | 944 à 976 | 1524 | 1508 à 1588 | 2437 | 2309 | 2431 | 2324 à 2464 |
| `defer` dans le `<head>` | 956 | 948 à 976 | 1540 | 1508 à 1596 | 2392 | 2264 | 2386 | 2323 à 2461 |
| `async` en fin de `<body>` | 952 | 940 à 980 | 1688 | 1672 à 1748 | 2452 | 2323 | 2444 | 2334 à 2473 |
| inséré après `load` | 956 | 948 à 968 | 1672 | 1660 à 1676 | 1656 | 2796 | 2918 | 2895 à 2925 |
| inséré après `load`, au repos (`requestIdleCallback`) | 952 | 944 à 956 | 1668 | 1660 à 1680 | 1653 | 2794 | 2917 | 2906 à 2949 |
| servi par le domaine du site, `async` dans le `<head>` | 960 | 940 à 972 | 2056 | 2040 à 2100 | 2198 | 1464 | 1587 | 1573 à 1604 |
| servi par le domaine du site, `defer` | 956 | 940 à 976 | 2056 | 2032 à 2088 | 2199 | 1464 | 1586 | 1570 à 1604 |

## 1,6 Mbit/s et 150 ms, page suivante, script et feuille en cache

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 276 | 264 à 292 | 996 | 988 à 1016 | 986 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 284 | 268 à 416 | 1004 | 988 à 1020 | 988 | 251 | 390 | 383 à 402 |
| `async` dans le `<head>`, après la feuille | 284 | 272 à 520 | 1000 | 992 à 1112 | 991 | 251 | 389 | 385 à 500 |
| `async fetchpriority="low"` dans le `<head>` | 408 | 268 à 512 | 1004 | 996 à 1112 | 997 | 262 | 392 | 378 à 494 |
| `defer` dans le `<head>` | 284 | 268 à 392 | 1008 | 984 à 1108 | 995 | 258 | 431 | 418 à 524 |
| `async` en fin de `<body>` | 292 | 276 à 396 | 1000 | 992 à 1104 | 997 | 370 | 503 | 425 à 526 |
| inséré après `load` | 380 | 272 à 404 | 1100 | 988 à 1120 | 1092 | 1093 | 1217 | 1106 à 1236 |
| inséré après `load`, au repos (`requestIdleCallback`) | 368 | 276 à 404 | 1076 | 992 à 1120 | 1072 | 1075 | 1210 | 1108 à 1232 |
| servi par le domaine du site, `async` dans le `<head>` | 280 | 268 à 412 | 996 | 984 à 1012 | 985 | 249 | 387 | 384 à 392 |
| servi par le domaine du site, `defer` | 284 | 264 à 292 | 1000 | 988 à 1008 | 994 | 259 | 423 | 420 à 452 |

## 9 Mbit/s et 60 ms, première page

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 392 | 380 à 452 | 520 | 512 à 588 | 513 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 392 | 380 à 416 | 492 | 472 à 580 | 842 | 712 | 835 | 790 à 880 |
| `async` dans le `<head>`, après la feuille | 392 | 380 à 460 | 496 | 480 à 512 | 835 | 705 | 828 | 786 à 858 |
| `async fetchpriority="low"` dans le `<head>` | 396 | 384 à 416 | 496 | 472 à 564 | 850 | 721 | 844 | 821 à 919 |
| `defer` dans le `<head>` | 392 | 384 à 464 | 496 | 480 à 580 | 841 | 712 | 833 | 816 à 914 |
| `async` en fin de `<body>` | 392 | 376 à 440 | 516 | 500 à 576 | 856 | 728 | 850 | 807 à 879 |
| inséré après `load` | 404 | 384 à 424 | 524 | 508 à 600 | 517 | 918 | 1040 | 1023 à 1126 |
| inséré après `load`, au repos (`requestIdleCallback`) | 392 | 384 à 408 | 508 | 504 à 528 | 501 | 917 | 1039 | 1009 à 1068 |
| servi par le domaine du site, `async` dans le `<head>` | 392 | 380 à 424 | 616 | 596 à 700 | 604 | 470 | 592 | 582 à 642 |
| servi par le domaine du site, `defer` | 392 | 372 à 408 | 616 | 596 à 624 | 603 | 470 | 593 | 581 à 611 |

## 9 Mbit/s et 60 ms, page suivante, script et feuille en cache

| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |
|---|---|---|---|---|---|---|---|---|
| aucun script tiers | 120 | 108 à 140 | 272 | 260 à 336 | 253 |  |  |  |
| `async` dans le `<head>`, avant la feuille de style | 268 | 104 à 312 | 304 | 268 à 384 | 284 | 101 | 231 | 222 à 291 |
| `async` dans le `<head>`, après la feuille | 260 | 108 à 288 | 304 | 272 à 316 | 282 | 93 | 231 | 221 à 251 |
| `async fetchpriority="low"` dans le `<head>` | 252 | 116 à 272 | 288 | 264 à 376 | 269 | 86 | 229 | 212 à 282 |
| `defer` dans le `<head>` | 132 | 104 à 276 | 292 | 272 à 384 | 280 | 100 | 231 | 222 à 286 |
| `async` en fin de `<body>` | 128 | 112 à 268 | 300 | 272 à 316 | 281 | 100 | 230 | 226 à 258 |
| inséré après `load` | 116 | 104 à 184 | 288 | 276 à 384 | 277 | 278 | 402 | 392 à 497 |
| inséré après `load`, au repos (`requestIdleCallback`) | 128 | 112 à 132 | 296 | 284 à 308 | 289 | 293 | 418 | 403 à 433 |
| servi par le domaine du site, `async` dans le `<head>` | 124 | 108 à 276 | 276 | 264 à 376 | 255 | 85 | 229 | 212 à 344 |
| servi par le domaine du site, `defer` | 120 | 108 à 268 | 272 | 260 à 284 | 254 | 86 | 230 | 226 à 231 |

## Page suivante : script exécuté en entier avant le premier affichage

Critère : le script sorti du cache a fini son travail, et envoyé sa mesure, au plus tard 8 ms après le premier affichage.

| Place du script | 1,6 Mbit/s et 150 ms | 9 Mbit/s et 60 ms |
|---|---|---|
| aucun script tiers | 0 sur 11 | 0 sur 11 |
| `async` dans le `<head>`, avant la feuille de style | 3 sur 11 | 6 sur 11 |
| `async` dans le `<head>`, après la feuille | 3 sur 11 | 6 sur 11 |
| `async fetchpriority="low"` dans le `<head>` | 7 sur 11 | 7 sur 11 |
| `defer` dans le `<head>` | 0 sur 11 | 3 sur 11 |
| `async` en fin de `<body>` | 0 sur 11 | 5 sur 11 |
| inséré après `load` | 0 sur 11 | 0 sur 11 |
| inséré après `load`, au repos (`requestIdleCallback`) | 0 sur 11 | 0 sur 11 |
| servi par le domaine du site, `async` dans le `<head>` | 4 sur 11 | 4 sur 11 |
| servi par le domaine du site, `defer` | 0 sur 11 | 4 sur 11 |

Durées en millisecondes depuis le début de la navigation. « Mesure envoyée » : instant où le script tiers a fini son travail et envoie sa requête.
