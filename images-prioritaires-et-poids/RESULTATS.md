# Résultats : combien d'images en priorité haute, et quel poids pour l'image principale

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 168 chargements, 7 par case ; tous en h2 : oui ; dix ressources à chaque chargement : oui ; élément du LCP toujours l'image principale : oui ; CLS le plus fort : 0.

## Priorité, 1,6 Mbit/s et 150 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 2888 | 2844 à 2932 | 692 | 4154 |
| image principale seule | 2696 | 2680 à 2740 | 676 | 4140 |
| image principale ; les trois images du menu fermé en `low` | 2376 | 2352 à 2408 | 668 | 4132 |
| image principale et 1 carte | 2688 | 2672 à 2752 | 676 | 4123 |
| image principale et 2 cartes | 2696 | 2672 à 2708 | 660 | 4130 |
| image principale et 4 cartes | 2696 | 2680 à 2732 | 676 | 3986 |

## Priorité, 9 Mbit/s et 60 ms (image principale de 200 Ko)

| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |
|---|---|---|---|---|
| aucune | 760 | 752 à 808 | 296 | 979 |
| image principale seule | 740 | 720 à 844 | 308 | 988 |
| image principale ; les trois images du menu fermé en `low` | 668 | 656 à 692 | 292 | 974 |
| image principale et 1 carte | 744 | 728 à 764 | 308 | 991 |
| image principale et 2 cartes | 740 | 708 à 764 | 308 | 986 |
| image principale et 4 cartes | 732 | 704 à 748 | 304 | 953 |

## Autres images en priorité haute, placées avant ou après l’image principale (seconde série)

| Images en `fetchpriority="high"` | LCP, 1,6 Mbit/s et 150 ms | min à max | LCP, 9 Mbit/s et 60 ms | min à max |
|---|---|---|---|---|
| aucune | 2868 | 2856 à 2896 | 756 | 744 à 772 |
| image principale seule | 2688 | 2672 à 2708 | 724 | 716 à 732 |
| image principale et trois images placées avant elle | 2864 | 2836 à 2876 | 764 | 740 à 884 |

## Poids de l'image principale, 1,6 Mbit/s et 150 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 1892 | 1880 à 1924 | 1216 |
| 100 Ko | 2176 | 2144 à 2196 | 1484 |
| 200 Ko | 2696 | 2680 à 2740 | 2016 |
| 300 Ko | 3228 | 3224 à 3260 | 2564 |
| 500 Ko | 4328 | 4292 à 4384 | 3644 |
| 1000 Ko | 7012 | 6976 à 7052 | 6328 |

## Poids de l'image principale, 9 Mbit/s et 60 ms

| Poids | LCP | min à max | LCP moins FCP |
|---|---|---|---|
| 50 Ko | 580 | 572 à 608 | 284 |
| 100 Ko | 632 | 620 à 660 | 332 |
| 200 Ko | 740 | 720 à 844 | 432 |
| 300 Ko | 848 | 816 à 864 | 532 |
| 500 Ko | 1028 | 996 à 1128 | 720 |
| 1000 Ko | 1520 | 1476 à 1596 | 1204 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
