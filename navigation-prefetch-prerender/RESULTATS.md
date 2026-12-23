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
| aucune | sans objet | 245 | 265 | 972 | 966 à 977 | 972 |
| prefetch | 100 ms | 140 | 160 | 868 | 861 à 876 | 868 |
| prefetch | 500 ms | 8 | 24 | 732 | 724 à 733 | 732 |
| prefetch | 2000 ms | 7 | 29 | 732 | 729 à 737 | 732 |
| prerender | 100 ms | 139 | 163 | 867 | 866 à 871 | 867 |
| prerender | 500 ms | 0 | 24 | 460 | 457 à 475 | 459 |
| prerender | 2000 ms | 0 | 34 | 34 | 28 à 38 | 33 |

## 1,6 Mbit/s et 150 ms, serveur qui répond en 800 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 1002 | 1022 | 1726 | 1721 à 2048 | 1724 |
| prefetch | 100 ms | 889 | 916 | 1621 | 1608 à 1628 | 1620 |
| prefetch | 500 ms | 488 | 508 | 1208 | 1200 à 1224 | 1208 |
| prefetch | 2000 ms | 5 | 29 | 732 | 728 à 736 | 732 |
| prerender | 100 ms | 888 | 912 | 1612 | 1608 à 1632 | 1612 |
| prerender | 500 ms | 488 | 516 | 1223 | 1208 à 1227 | 1223 |
| prerender | 2000 ms | 0 | 34 | 34 | 19 à 39 | 34 |

## 9 Mbit/s et 60 ms, serveur qui répond en 50 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 133 | 153 | 329 | 313 à 336 | 328 |
| prefetch | 100 ms | 27 | 41 | 209 | 204 à 221 | 208 |
| prefetch | 500 ms | 7 | 28 | 188 | 185 à 201 | 188 |
| prefetch | 2000 ms | 4 | 28 | 188 | 184 à 201 | 188 |
| prerender | 100 ms | 22 | 40 | 204 | 198 à 208 | 204 |
| prerender | 500 ms | 0 | 29 | 29 | 28 à 35 | 28 |
| prerender | 2000 ms | 0 | 29 | 29 | 20 à 36 | 29 |

## 9 Mbit/s et 60 ms, serveur qui répond en 800 ms

| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |
|---|---|---|---|---|---|---|
| aucune | sans objet | 884 | 905 | 1073 | 1044 à 1101 | 1072 |
| prefetch | 100 ms | 774 | 792 | 960 | 952 à 972 | 960 |
| prefetch | 500 ms | 375 | 401 | 556 | 552 à 573 | 556 |
| prefetch | 2000 ms | 8 | 33 | 193 | 180 à 208 | 192 |
| prerender | 100 ms | 781 | 812 | 964 | 952 à 984 | 964 |
| prerender | 500 ms | 378 | 411 | 571 | 560 à 577 | 570 |
| prerender | 2000 ms | 0 | 28 | 28 | 21 à 35 | 27 |

Durées en millisecondes depuis le clic. « LCP compté par CrUX » : depuis le début de la navigation, ou depuis l'activation pour une page pré-rendue.
