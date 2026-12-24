# Résultats : navigation au clic, sans préparation, avec prefetch, avec prerender

Fichier produit par `synthese.py`. Google Chrome 159.0.8154.113 ; v24.24.0.

## Témoins

- 140 navigations, 5 par case ; protocole : {'h2': 140}.
- Pages pré-rendues activées : 60 sur 60 ; `deliveryType` des pages préchargées : {'navigational-prefetch': 60}.
- Requêtes reçues par le serveur (`Sec-Purpose`) : {'aucune': {'navigation': 20}, 'prefetch': {'prefetch': 60}, 'prerender': {'prefetch;prerender': 60}} ; page demandée deux fois : jamais.
- Transmis à l'avance : prefetch 5 Ko (HTML), prerender 113 Ko (HTML et image, feuille et script déjà en cache).

## 1,6 Mbit/s et 150 ms, serveur qui répond en 50 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 243 | 260 | 1100 | 1088 à 1121 | 1100 |
| prefetch | 100 ms | 139 | 156 | 1004 | 996 à 1064 | 1004 |
| prefetch | 500 ms | 7 | 21 | 869 | 869 à 873 | 868 |
| prefetch | 2000 ms | 5 | 28 | 868 | 857 à 876 | 868 |
| prerender | 100 ms | 139 | 163 | 1004 | 1001 à 1019 | 1004 |
| prerender | 500 ms | 0 | 26 | 597 | 587 à 618 | 597 |
| prerender | 2000 ms | 0 | 34 | 34 | 22 à 35 | 33 |

## 1,6 Mbit/s et 150 ms, serveur qui répond en 800 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 1002 | 1025 | 1867 | 1849 à 2424 | 1864 |
| prefetch | 100 ms | 890 | 916 | 1748 | 1744 à 1765 | 1748 |
| prefetch | 500 ms | 484 | 500 | 1344 | 1332 à 1365 | 1344 |
| prefetch | 2000 ms | 4 | 29 | 868 | 864 à 880 | 868 |
| prerender | 100 ms | 892 | 920 | 1759 | 1739 à 1772 | 1759 |
| prerender | 500 ms | 486 | 511 | 1355 | 1342 à 1364 | 1354 |
| prerender | 2000 ms | 0 | 33 | 33 | 27 à 34 | 33 |

## 9 Mbit/s et 60 ms, serveur qui répond en 50 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 134 | 157 | 425 | 408 à 437 | 424 |
| prefetch | 100 ms | 23 | 41 | 316 | 301 à 353 | 316 |
| prefetch | 500 ms | 6 | 21 | 289 | 284 à 300 | 288 |
| prefetch | 2000 ms | 7 | 32 | 305 | 296 à 324 | 304 |
| prerender | 100 ms | 29 | 45 | 309 | 295 à 337 | 309 |
| prerender | 500 ms | 0 | 30 | 30 | 26 à 34 | 30 |
| prerender | 2000 ms | 0 | 33 | 33 | 17 à 37 | 32 |

## 9 Mbit/s et 60 ms, serveur qui répond en 800 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 888 | 905 | 1177 | 1165 à 1201 | 1176 |
| prefetch | 100 ms | 780 | 804 | 1072 | 1065 à 1200 | 1072 |
| prefetch | 500 ms | 377 | 396 | 661 | 656 à 693 | 660 |
| prefetch | 2000 ms | 5 | 29 | 300 | 292 à 313 | 300 |
| prerender | 100 ms | 779 | 798 | 1063 | 1055 à 1099 | 1063 |
| prerender | 500 ms | 384 | 405 | 673 | 662 à 685 | 673 |
| prerender | 2000 ms | 0 | 29 | 29 | 22 à 37 | 29 |

Durées en millisecondes depuis le clic. « LCP compté par CrUX » : depuis le début de la navigation, ou depuis l'activation pour une page pré-rendue.
