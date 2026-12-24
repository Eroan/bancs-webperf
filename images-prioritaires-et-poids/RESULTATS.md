# Résultats : combien d'images en priorité haute, et quel poids pour l'image principale

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 168 chargements, 7 par case ; tous en h2 : oui ; dix ressources à chaque chargement : oui ; élément du LCP toujours l'image principale : oui ; CLS le plus fort : 0.

## Priorité, 1,6 Mbit/s et 150 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 3180 | 3152 à 3192 | 992 | 4454 |
| image principale seule | 3024 | 2992 à 3060 | 1004 | 4463 |
| image principale ; les trois images du menu fermé en `low` | 2688 | 2672 à 2712 | 988 | 4448 |
| image principale et 1 carte | 3020 | 2992 à 3032 | 996 | 4459 |
| image principale et 2 cartes | 3032 | 3008 à 3040 | 1008 | 4467 |
| image principale et 4 cartes | 3020 | 2988 à 3064 | 996 | 4309 |

## Priorité, 9 Mbit/s et 60 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 880 | 876 à 888 | 408 | 1104 |
| image principale seule | 876 | 840 à 1012 | 428 | 1112 |
| image principale ; les trois images du menu fermé en `low` | 800 | 784 à 856 | 428 | 1104 |
| image principale et 1 carte | 864 | 844 à 916 | 432 | 1106 |
| image principale et 2 cartes | 860 | 852 à 876 | 432 | 1109 |
| image principale et 4 cartes | 864 | 860 à 932 | 428 | 1089 |

## Autres images en priorité haute, placées avant ou après l’image principale (seconde série)

| Images en `fetchpriority="high"` | LCP, 1,6 Mbit/s et 150 ms | min à max | LCP, 9 Mbit/s et 60 ms | min à max |
|---|---|---|---|---|
| aucune | 3184 | 3168 à 3196 | 908 | 892 à 1084 |
| image principale seule | 3032 | 3016 à 3064 | 864 | 852 à 904 |
| image principale et trois images placées avant elle | 3196 | 3184 à 3212 | 896 | 876 à 976 |

## Poids de l'image principale, 1,6 Mbit/s et 150 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 2216 | 2188 à 2228 | 1216 |
| 100 Ko | 2480 | 2464 à 2508 | 1484 |
| 200 Ko | 3024 | 2992 à 3060 | 2020 |
| 300 Ko | 3560 | 3524 à 3580 | 2552 |
| 500 Ko | 4628 | 4608 à 4648 | 3632 |
| 1000 Ko | 7320 | 7296 à 7360 | 6324 |

## Poids de l'image principale, 9 Mbit/s et 60 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 728 | 696 à 744 | 284 |
| 100 Ko | 760 | 752 à 780 | 336 |
| 200 Ko | 876 | 840 à 1012 | 436 |
| 300 Ko | 964 | 940 à 1000 | 532 |
| 500 Ko | 1144 | 1124 à 1196 | 716 |
| 1000 Ko | 1616 | 1608 à 1648 | 1184 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
