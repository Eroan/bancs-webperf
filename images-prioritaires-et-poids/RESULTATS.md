# Résultats : combien d'images en priorité haute, et quel poids pour l'image principale

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 154 chargements, 7 par case ; tous en h2 : oui ; dix ressources à chaque chargement : oui ; élément du LCP toujours l'image principale : oui ; CLS le plus fort : 0.

## Priorité, 1,6 Mbit/s et 150 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 3736 | 3716 à 3776 | 984 | 4970 |
| image principale seule | 3188 | 3164 à 3720 | 984 | 4959 |
| image principale ; les trois images du menu fermé en `low` | 3184 | 2960 à 3200 | 980 | 4962 |
| image principale et 1 carte | 3188 | 3176 à 3728 | 984 | 5095 |
| image principale et 2 cartes | 3184 | 3168 à 3584 | 984 | 4968 |
| image principale et 4 cartes | 3220 | 3188 à 3736 | 992 | 4964 |

## Priorité, 9 Mbit/s et 60 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 1068 | 940 à 1112 | 420 | 1406 |
| image principale seule | 940 | 928 à 956 | 424 | 1416 |
| image principale ; les trois images du menu fermé en `low` | 936 | 908 à 948 | 432 | 1404 |
| image principale et 1 carte | 940 | 928 à 980 | 424 | 1408 |
| image principale et 2 cartes | 928 | 908 à 1008 | 412 | 1389 |
| image principale et 4 cartes | 912 | 904 à 1004 | 440 | 1320 |

## Autres images en priorité haute, placées avant ou après l’image principale (seconde série)

| Images en `fetchpriority="high"` | LCP, 1,6 Mbit/s et 150 ms | min à max | LCP, 9 Mbit/s et 60 ms | min à max |
|---|---|---|---|---|
| aucune | 3764 | 3636 à 3780 | 1076 | 1028 à 1184 |
| image principale seule | 3272 | 3180 à 3712 | 960 | 944 à 1040 |
| image principale et trois images placées avant elle | 3760 | 3584 à 3788 | 1052 | 1028 à 1096 |

## Poids de l'image principale, 1,6 Mbit/s et 150 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 2084 | 2064 à 2952 | 1104 |
| 100 Ko | 2640 | 2628 à 2660 | 1652 |
| 200 Ko | 3188 | 3164 à 3720 | 2204 |
| 300 Ko | 4296 | 4088 à 4544 | 3308 |
| 500 Ko | 5472 | 5188 à 6044 | 4496 |
| 1000 Ko | 8140 | 7812 à 8556 | 7164 |

## Poids de l'image principale, 9 Mbit/s et 60 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 664 | 628 à 844 | 244 |
| 100 Ko | 792 | 772 à 808 | 368 |
| 200 Ko | 940 | 928 à 956 | 516 |
| 300 Ko | 1204 | 1072 à 1252 | 776 |
| 500 Ko | 1460 | 1424 à 1644 | 1016 |
| 1000 Ko | 2252 | 1728 à 2424 | 1832 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
