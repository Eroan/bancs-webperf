# Résultats : combien de polices précharger, et où

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 224 chargements, 7 par case ; tous en h2 : oui ; cinq polices demandées une seule fois à chaque chargement : oui.
- Élément du LCP, page de texte : {'P': 112} ; page à image : {'IMG': 112}.
- CLS le plus fort : 0.0007.

## Poids

- `style.css.gz` : 27990 octets
- `app.js.gz` : 92951 octets
- `f1.woff2` : 27364 octets
- `hero.jpg` : 110284 octets
- `texte0avant.html.gz` : 12237 octets

## Page de texte, 1,6 Mbit/s et 150 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 1277 | 1296 | 1276 à 1356 | 1296 | 1276 à 1356 | 1926 |
| 1 | avant la feuille | 1271 | 1396 | 1376 à 1408 | 1396 | 1376 à 1408 | 1442 |
| 2 | avant la feuille | 1572 | 1592 | 1580 à 1688 | 1592 | 1580 à 1688 | 1260 |
| 3 | avant la feuille | 1713 | 1736 | 1716 à 1808 | 1736 | 1716 à 1808 | 1261 |
| 5 | avant la feuille | 1999 | 2024 | 2008 à 2040 | 2024 | 2008 à 2040 | 1262 |
| 1 | après la feuille | 1263 | 1396 | 1368 à 1412 | 1396 | 1368 à 1412 | 1436 |
| 2 | après la feuille | 1271 | 1404 | 1380 à 1412 | 1404 | 1380 à 1412 | 1443 |
| 5 | après la feuille | 1280 | 1400 | 1384 à 1424 | 1400 | 1384 à 1424 | 1450 |

## Page à grande image, 1,6 Mbit/s et 150 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 1270 | 1308 | 1276 à 1312 | 2364 | 2356 à 2392 | 2499 |
| 1 | avant la feuille | 1277 | 1400 | 1376 à 1408 | 2040 | 2008 à 2044 | 1451 |
| 2 | avant la feuille | 1577 | 1596 | 1576 à 1612 | 2168 | 2148 à 2244 | 1262 |
| 3 | avant la feuille | 1714 | 1728 | 1708 à 1756 | 2312 | 2292 à 2328 | 1275 |
| 5 | avant la feuille | 1995 | 2008 | 2000 à 2032 | 2592 | 2572 à 2612 | 1257 |
| 1 | après la feuille | 1266 | 1400 | 1372 à 1436 | 2008 | 2008 à 2056 | 1428 |
| 2 | après la feuille | 1261 | 1384 | 1372 à 1412 | 2156 | 2144 à 2192 | 1430 |
| 5 | après la feuille | 1265 | 1392 | 1376 à 1400 | 2584 | 2576 à 2620 | 1430 |

## Page de texte, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 511 | 544 | 504 à 580 | 544 | 504 à 580 | 675 |
| 1 | avant la feuille | 488 | 568 | 548 à 612 | 568 | 548 à 612 | 553 |
| 2 | avant la feuille | 580 | 596 | 572 à 640 | 596 | 572 à 640 | 489 |
| 3 | avant la feuille | 626 | 644 | 596 à 672 | 644 | 596 à 672 | 507 |
| 5 | avant la feuille | 655 | 668 | 656 à 696 | 668 | 656 à 696 | 484 |
| 1 | après la feuille | 497 | 580 | 560 à 648 | 580 | 560 à 648 | 566 |
| 2 | après la feuille | 485 | 608 | 580 à 684 | 608 | 580 à 684 | 550 |
| 5 | après la feuille | 485 | 612 | 596 à 692 | 612 | 596 à 692 | 550 |

## Page à grande image, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 486 | 508 | 488 à 584 | 728 | 716 à 800 | 744 |
| 1 | avant la feuille | 489 | 568 | 556 à 640 | 676 | 660 à 760 | 556 |
| 2 | avant la feuille | 582 | 604 | 576 à 624 | 696 | 672 à 724 | 492 |
| 3 | avant la feuille | 594 | 620 | 600 à 692 | 704 | 696 à 780 | 471 |
| 5 | avant la feuille | 657 | 676 | 648 à 720 | 772 | 756 à 820 | 481 |
| 1 | après la feuille | 491 | 576 | 560 à 592 | 676 | 656 à 692 | 558 |
| 2 | après la feuille | 485 | 592 | 576 à 624 | 692 | 668 à 736 | 550 |
| 5 | après la feuille | 497 | 616 | 584 à 716 | 780 | 756 à 872 | 561 |

## Où WordPress écrit le préchargement

Numéro de ligne dans le `<head>`, WordPress 7.2 (`place-wordpress.sh`).

| Thème | Filtre `wp_preload_resources` | `wp_head`, priorité 9 | Première feuille externe | Dernière feuille externe | Feuilles externes |
|---|---|---|---|---|---|
| twentytwentyfive 1.6 | 6 | 184 | 26 | 26 | 1 |
| twentytwentyone 2.9 | 7 | 56 | 54 | 55 | 2 |
| generatepress 3.6.1 | 6 | 59 | 53 | 54 | 2 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
