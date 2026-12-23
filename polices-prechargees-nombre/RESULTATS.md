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
| 0 | aucune | 1173 | 1188 | 1160 à 1220 | 1188 | 1160 à 1220 | 2330 |
| 1 | avant la feuille | 1164 | 1308 | 1268 à 1340 | 1308 | 1268 à 1340 | 1302 |
| 2 | avant la feuille | 1451 | 1488 | 1452 à 1576 | 1488 | 1452 à 1576 | 1171 |
| 3 | avant la feuille | 1863 | 1892 | 1872 à 1956 | 1892 | 1872 à 1956 | 1162 |
| 5 | avant la feuille | 1867 | 1896 | 1880 à 1940 | 1896 | 1880 à 1940 | 1163 |
| 1 | après la feuille | 1180 | 1304 | 1272 à 1340 | 1304 | 1272 à 1340 | 1319 |
| 2 | après la feuille | 1166 | 1288 | 1272 à 1300 | 1288 | 1272 à 1300 | 1305 |
| 5 | après la feuille | 1171 | 1304 | 1272 à 1320 | 1304 | 1272 à 1320 | 1309 |

## Page à grande image, 1,6 Mbit/s et 150 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 1160 | 1188 | 1176 à 1208 | 2340 | 2332 à 2348 | 3029 |
| 1 | avant la feuille | 1178 | 1296 | 1276 à 1336 | 1892 | 1876 à 1924 | 1316 |
| 2 | avant la feuille | 1449 | 1464 | 1444 à 1500 | 2272 | 2256 à 2308 | 1166 |
| 3 | avant la feuille | 1871 | 1908 | 1892 à 1940 | 2248 | 2240 à 2276 | 1167 |
| 5 | avant la feuille | 1873 | 1892 | 1872 à 1952 | 2872 | 2840 à 2896 | 1165 |
| 1 | après la feuille | 1170 | 1300 | 1276 à 1324 | 1884 | 1880 à 1916 | 1303 |
| 2 | après la feuille | 1168 | 1296 | 1276 à 1332 | 2224 | 2204 à 2332 | 1308 |
| 5 | après la feuille | 1173 | 1308 | 1276 à 1344 | 2908 | 2868 à 2924 | 1311 |

## Page de texte, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 446 | 472 | 460 à 596 | 472 | 460 à 596 | 558 |
| 1 | avant la feuille | 435 | 488 | 476 à 576 | 488 | 476 à 576 | 461 |
| 2 | avant la feuille | 489 | 512 | 500 à 556 | 512 | 500 à 556 | 441 |
| 3 | avant la feuille | 584 | 604 | 588 à 616 | 604 | 588 à 616 | 437 |
| 5 | avant la feuille | 597 | 608 | 588 à 652 | 608 | 588 à 652 | 448 |
| 1 | après la feuille | 434 | 488 | 472 à 560 | 488 | 472 à 560 | 459 |
| 2 | après la feuille | 436 | 512 | 504 à 536 | 512 | 504 à 536 | 462 |
| 5 | après la feuille | 438 | 560 | 540 à 596 | 560 | 540 à 596 | 464 |

## Page à grande image, 9 Mbit/s et 60 ms

| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |
|---|---|---|---|---|---|---|---|
| 0 | aucune | 426 | 444 | 440 à 528 | 668 | 660 à 688 | 664 |
| 1 | avant la feuille | 430 | 476 | 460 à 500 | 580 | 564 à 600 | 454 |
| 2 | avant la feuille | 489 | 516 | 484 à 544 | 668 | 644 à 692 | 441 |
| 3 | avant la feuille | 581 | 620 | 592 à 720 | 688 | 676 à 828 | 431 |
| 5 | avant la feuille | 578 | 592 | 584 à 612 | 792 | 768 à 820 | 438 |
| 1 | après la feuille | 432 | 484 | 468 à 504 | 588 | 572 à 620 | 457 |
| 2 | après la feuille | 431 | 492 | 488 à 676 | 644 | 636 à 824 | 455 |
| 5 | après la feuille | 445 | 568 | 552 à 576 | 812 | 800 à 844 | 473 |

## Où WordPress écrit le préchargement

Numéro de ligne dans le `<head>`, WordPress 7.2 (`place-wordpress.sh`).

| Thème | Filtre `wp_preload_resources` | `wp_head`, priorité 9 | Première feuille externe | Dernière feuille externe | Feuilles externes |
|---|---|---|---|---|---|
| twentytwentyfive 1.6 | 6 | 184 | 26 | 26 | 1 |
| twentytwentyone 2.9 | 7 | 56 | 54 | 55 | 2 |
| generatepress 3.6.1 | 6 | 59 | 53 | 54 | 2 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
