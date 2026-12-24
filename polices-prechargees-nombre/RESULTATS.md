# Résultats : combien de polices précharger, et où

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113.

## Témoins

- 224 chargements, 7 par case ; tous en h2 : oui ; cinq polices demandées une seule fois à chaque chargement : oui.
- Élément du LCP, page de texte : {'P': 112} ; page à image : {'IMG': 112}.
- CLS le plus fort : 0.0007.

## Poids

- `style.css.gz` : 27990 octets
- `app.js.gz` : 92951 octets
- `f1.woff2` : 24836 octets
- `hero.jpg` : 110284 octets
- `texte0avant.html.gz` : 12237 octets

## Page de texte, 1,6 Mbit/s et 150 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 941 | 972 | 960 à 1000 | 972 | 960 à 1000 | 1581 |
| 1 | avant la feuille | 949 | 1088 | 1056 à 1100 | 1088 | 1056 à 1100 | 1099 |
| 2 | avant la feuille | 1220 | 1244 | 1228 à 1284 | 1244 | 1228 à 1284 | 929 |
| 3 | avant la feuille | 1356 | 1380 | 1360 à 1404 | 1380 | 1360 à 1404 | 928 |
| 5 | avant la feuille | 1616 | 1644 | 1616 à 1692 | 1644 | 1616 à 1692 | 928 |
| 1 | après la feuille | 963 | 1104 | 1060 à 1144 | 1104 | 1060 à 1144 | 1117 |
| 2 | après la feuille | 949 | 1088 | 1052 à 1124 | 1088 | 1052 à 1124 | 1090 |
| 5 | après la feuille | 948 | 1080 | 1060 à 1112 | 1080 | 1060 à 1112 | 1100 |

## Page à grande image, 1,6 Mbit/s et 150 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 955 | 980 | 952 à 1016 | 2056 | 2040 à 2088 | 2177 |
| 1 | avant la feuille | 955 | 1084 | 1064 à 1140 | 1692 | 1672 à 1720 | 1098 |
| 2 | avant la feuille | 1220 | 1256 | 1224 à 1304 | 1812 | 1808 à 1864 | 930 |
| 3 | avant la feuille | 1366 | 1392 | 1360 à 1400 | 1948 | 1928 à 1960 | 937 |
| 5 | avant la feuille | 1626 | 1652 | 1632 à 1684 | 2228 | 2192 à 2256 | 952 |
| 1 | après la feuille | 945 | 1064 | 1052 à 1104 | 1688 | 1676 à 1728 | 1102 |
| 2 | après la feuille | 949 | 1080 | 1052 à 1104 | 1824 | 1820 à 1844 | 1105 |
| 5 | après la feuille | 946 | 1076 | 1056 à 1124 | 2216 | 2196 à 2260 | 1109 |

## Page de texte, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 344 | 360 | 356 à 384 | 360 | 356 à 384 | 495 |
| 1 | avant la feuille | 345 | 424 | 420 à 508 | 424 | 420 à 508 | 406 |
| 2 | avant la feuille | 429 | 444 | 432 à 456 | 444 | 432 à 456 | 343 |
| 3 | avant la feuille | 455 | 488 | 468 à 528 | 488 | 468 à 528 | 340 |
| 5 | avant la feuille | 501 | 520 | 508 à 544 | 520 | 508 à 544 | 342 |
| 1 | après la feuille | 343 | 424 | 420 à 476 | 424 | 420 à 476 | 405 |
| 2 | après la feuille | 358 | 456 | 440 à 520 | 456 | 440 à 520 | 418 |
| 5 | après la feuille | 347 | 468 | 456 à 472 | 468 | 456 à 472 | 409 |

## Page à grande image, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 348 | 372 | 360 à 380 | 592 | 576 à 596 | 603 |
| 1 | avant la feuille | 349 | 476 | 420 à 516 | 528 | 520 à 624 | 410 |
| 2 | avant la feuille | 428 | 452 | 436 à 460 | 544 | 536 à 556 | 341 |
| 3 | avant la feuille | 469 | 504 | 460 à 524 | 580 | 556 à 624 | 357 |
| 5 | avant la feuille | 504 | 520 | 508 à 536 | 616 | 608 à 624 | 344 |
| 1 | après la feuille | 347 | 424 | 420 à 432 | 524 | 516 à 536 | 407 |
| 2 | après la feuille | 344 | 456 | 436 à 492 | 548 | 540 à 572 | 407 |
| 5 | après la feuille | 351 | 472 | 464 à 532 | 620 | 604 à 688 | 411 |

## Où WordPress écrit le préchargement

Numéro de ligne dans le `<head>`, WordPress 7.2 (`place-wordpress.sh`).

| Thème | Filtre `wp_preload_resources` | `wp_head`, priorité 9 | Première feuille externe | Dernière feuille externe | Feuilles externes |
|---|---|---|---|---|---|
| twentytwentyfive 1.6 | 6 | 184 | 26 | 26 | 1 |
| twentytwentyone 2.9 | 7 | 56 | 54 | 55 | 2 |
| generatepress 3.6.1 | 6 | 59 | 53 | 54 | 2 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
