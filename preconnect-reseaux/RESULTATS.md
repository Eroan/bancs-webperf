# Résultats : `preconnect` vers une origine tierce, sur réseau mobile

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 154 chargements, 7 par case ; tous en h2 : oui ; connexion de la page toujours neuve : oui. Élément du LCP : {'hero.jpg': 154}. Police : 24 Ko.
- Connexion déjà ouverte quand la ressource est demandée : `img-sans` 0/14 ; `img-preconnect` 0/14 ; `fond-sans` 0/14 ; `fond-preconnect` 0/14 ; `police-sans` 0/14 ; `police-preconnect` 14/14 ; `police-oubli` 0/14.

## 1,6 Mbit/s et 150 ms : image

| Image principale | FCP | LCP | min à max | Requête de l’image envoyée | Attente de connexion de l’image |
|---|---|---|---|---|---|
| image principale dans le HTML, sur le domaine du site | 524 | 1348 | 1332 à 1368 | 489 | 0 |
| image principale dans le HTML, sur un autre domaine | 520 | 1680 | 1660 à 1700 | 813 | 324 |
| la même, avec `preconnect` | 524 | 1680 | 1664 à 1692 | 819 | 322 |
| la même, avec six `preconnect` vers des domaines inutilisés | 532 | 1700 | 1668 à 1756 | 840 | 333 |
| image principale en fond CSS, sur un autre domaine | 668 | 1832 | 1828 à 1840 | 970 | 322 |
| la même, avec `preconnect` | 676 | 1680 | 1668 à 1696 | 826 | 167 |
| la même, avec `preload` | 684 | 1696 | 1668 à 1716 | 826 | 326 |

## 1,6 Mbit/s et 150 ms : police

| Police | FCP | min à max | Police reçue | min à max | Attente de connexion de la feuille | de la police |
|---|---|---|---|---|---|---|
| police et sa feuille sur le domaine du site | 668 | 652 à 700 | 1470 | 1458 à 1489 | 0 | 0 |
| feuille et police sur deux autres domaines | 1272 | 976 à 1384 | 1976 | 1826 à 2085 | 482 | 340 |
| les mêmes, avec deux `preconnect` | 1292 | 988 à 1316 | 1671 | 1517 à 1699 | 482 | 0 |
| les mêmes, `crossorigin` oublié sur celui de la police | 1312 | 992 à 1336 | 2024 | 1850 à 2042 | 486 | 332 |

## 9 Mbit/s et 60 ms : image

| Image principale | FCP | LCP | min à max | Requête de l’image envoyée | Attente de connexion de l’image |
|---|---|---|---|---|---|
| image principale dans le HTML, sur le domaine du site | 236 | 492 | 468 à 516 | 210 | 0 |
| image principale dans le HTML, sur un autre domaine | 232 | 616 | 600 à 688 | 338 | 133 |
| la même, avec `preconnect` | 228 | 616 | 608 à 668 | 332 | 132 |
| la même, avec six `preconnect` vers des domaines inutilisés | 224 | 612 | 604 à 640 | 330 | 135 |
| image principale en fond CSS, sur un autre domaine | 296 | 676 | 660 à 740 | 401 | 132 |
| la même, avec `preconnect` | 296 | 620 | 612 à 664 | 341 | 66 |
| la même, avec `preload` | 304 | 628 | 616 à 672 | 349 | 136 |

## 9 Mbit/s et 60 ms : police

| Police | FCP | min à max | Police reçue | min à max | Attente de connexion de la feuille | de la police |
|---|---|---|---|---|---|---|
| police et sa feuille sur le domaine du site | 288 | 280 à 372 | 494 | 486 à 571 | 0 | 0 |
| feuille et police sur deux autres domaines | 492 | 464 à 500 | 746 | 732 à 764 | 156 | 129 |
| les mêmes, avec deux `preconnect` | 488 | 456 à 500 | 611 | 598 à 630 | 157 | 0 |
| les mêmes, `crossorigin` oublié sur celui de la police | 468 | 420 à 480 | 728 | 687 à 747 | 156 | 132 |

Durées en millisecondes depuis le début de la navigation.
