# Résultats : `preconnect` vers une origine tierce, sur réseau mobile

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 154 chargements, 7 par case ; tous en h2 : oui ; connexion de la page toujours neuve : oui. Élément du LCP : {'hero.jpg': 154}. Police : 24 Ko.
- Connexion déjà ouverte quand la ressource est demandée : `img-sans` 0/14 ; `img-preconnect` 0/14 ; `fond-sans` 0/14 ; `fond-preconnect` 0/14 ; `police-sans` 0/14 ; `police-preconnect` 14/14 ; `police-oubli` 0/14.

## 1,6 Mbit/s et 150 ms : image

| Image principale | FCP | LCP | min à max | Requête de l’image envoyée | Attente de connexion de l’image |
|---|---|---|---|---|---|
| image principale dans le HTML, sur le domaine du site | 524 | 1224 | 1208 à 1240 | 495 | 0 |
| image principale dans le HTML, sur un autre domaine | 508 | 1540 | 1520 à 1564 | 809 | 321 |
| la même, avec `preconnect` | 508 | 1540 | 1528 à 1688 | 809 | 321 |
| la même, avec six `preconnect` vers des domaines inutilisés | 532 | 1576 | 1560 à 1648 | 818 | 323 |
| image principale en fond CSS, sur un autre domaine | 680 | 1704 | 1684 à 1724 | 978 | 323 |
| la même, avec `preconnect` | 668 | 1548 | 1532 à 1564 | 824 | 167 |
| la même, avec `preload` | 684 | 1556 | 1536 à 1628 | 816 | 325 |

## 1,6 Mbit/s et 150 ms : police

| Police | FCP | min à max | Police reçue | min à max | Attente de connexion de la feuille | de la police |
|---|---|---|---|---|---|---|
| police et sa feuille sur le domaine du site | 672 | 660 à 736 | 1335 | 1325 à 1387 | 0 | 0 |
| feuille et police sur deux autres domaines | 1424 | 1248 à 1432 | 2018 | 1843 à 2028 | 737 | 322 |
| les mêmes, avec deux `preconnect` | 1420 | 1284 à 1440 | 1681 | 1550 à 1721 | 735 | 0 |
| les mêmes, `crossorigin` oublié sur celui de la police | 1428 | 1272 à 1440 | 2017 | 1862 à 2037 | 743 | 323 |

## 9 Mbit/s et 60 ms : image

| Image principale | FCP | LCP | min à max | Requête de l’image envoyée | Attente de connexion de l’image |
|---|---|---|---|---|---|
| image principale dans le HTML, sur le domaine du site | 240 | 400 | 388 à 408 | 205 | 0 |
| image principale dans le HTML, sur un autre domaine | 232 | 536 | 520 à 600 | 337 | 131 |
| la même, avec `preconnect` | 228 | 532 | 516 à 540 | 333 | 132 |
| la même, avec six `preconnect` vers des domaines inutilisés | 240 | 552 | 528 à 584 | 349 | 135 |
| image principale en fond CSS, sur un autre domaine | 304 | 612 | 596 à 656 | 415 | 133 |
| la même, avec `preconnect` | 300 | 552 | 536 à 584 | 352 | 76 |
| la même, avec `preload` | 296 | 544 | 520 à 556 | 343 | 139 |

## 9 Mbit/s et 60 ms : police

| Police | FCP | min à max | Police reçue | min à max | Attente de connexion de la feuille | de la police |
|---|---|---|---|---|---|---|
| police et sa feuille sur le domaine du site | 300 | 288 à 308 | 416 | 396 à 421 | 0 | 0 |
| feuille et police sur deux autres domaines | 512 | 484 à 556 | 712 | 692 à 753 | 208 | 133 |
| les mêmes, avec deux `preconnect` | 504 | 424 à 660 | 575 | 498 à 732 | 202 | 0 |
| les mêmes, `crossorigin` oublié sur celui de la police | 496 | 432 à 524 | 705 | 633 à 736 | 200 | 132 |

Durées en millisecondes depuis le début de la navigation.
