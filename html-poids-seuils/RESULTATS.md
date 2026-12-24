# Résultats : poids du HTML et premier écran

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 479 ms ligne libre ; sonde rapide : 195 ms ligne libre.

## Témoins

- 234 premières visites, 9 par case ; photo principale en LCP : 234 ; décalage de mise en page le plus haut : 0,0000.
- Feuille de style 10,0 Ko en gzip, photo 101,5 Ko.

## 1,6 Mbit/s et 150 ms

| Où est le surplus | HTML transféré (Ko) | HTML décodé (Ko) | Éléments | HTML reçu | FCP | min à max | Écart | LCP | min à max | Écart |
|---|---|---|---|---|---|---|---|---|---|---|
| page de base | 7 | 15 | 219 | 516 | 748 | 732 à 764 | +0 | 1260 | 1252 à 1280 | +0 |
| balises en fin de page | 26 | 69 | 1179 | 621 | 812 | 792 à 848 | +64 | 1328 | 1308 à 1356 | +68 |
| balises en fin de page | 56 | 152 | 2659 | 778 | 864 | 840 à 896 | +116 | 1364 | 1344 à 1380 | +104 |
| balises en fin de page | 96 | 263 | 4659 | 977 | 1064 | 1048 à 1088 | +316 | 1568 | 1556 à 1580 | +308 |
| balises en fin de page | 196 | 541 | 9619 | 1565 | 1616 | 1600 à 1812 | +868 | 2392 | 2376 à 2544 | +1132 |
| données JSON en fin de page | 27 | 58 | 220 | 617 | 804 | 792 à 856 | +56 | 1320 | 1316 à 1360 | +60 |
| données JSON en fin de page | 57 | 125 | 220 | 768 | 848 | 832 à 872 | +100 | 1356 | 1348 à 1364 | +96 |
| données JSON en fin de page | 96 | 213 | 220 | 975 | 1048 | 1032 à 1064 | +300 | 1564 | 1548 à 1580 | +304 |
| données JSON en fin de page | 196 | 434 | 220 | 1564 | 1580 | 1564 à 1772 | +832 | 2396 | 2368 à 2544 | +1136 |
| styles en ligne dans le `head` | 27 | 66 | 220 | 621 | 804 | 796 à 824 | +56 | 1328 | 1312 à 1348 | +68 |
| styles en ligne dans le `head` | 57 | 146 | 220 | 769 | 836 | 832 à 856 | +88 | 1472 | 1456 à 1484 | +212 |
| styles en ligne dans le `head` | 97 | 252 | 220 | 981 | 1056 | 1040 à 1072 | +308 | 1692 | 1680 à 1700 | +432 |
| styles en ligne dans le `head` | 197 | 517 | 220 | 1548 | 1572 | 1556 à 1732 | +824 | 2260 | 2240 à 2428 | +1000 |

## 9 Mbit/s et 60 ms

| Où est le surplus | HTML transféré (Ko) | HTML décodé (Ko) | Éléments | HTML reçu | FCP | min à max | Écart | LCP | min à max | Écart |
|---|---|---|---|---|---|---|---|---|---|---|
| page de base | 7 | 15 | 219 | 208 | 304 | 288 à 336 | +0 | 392 | 388 à 444 | +0 |
| balises en fin de page | 26 | 69 | 1179 | 221 | 312 | 308 à 340 | +8 | 396 | 384 à 424 | +4 |
| balises en fin de page | 56 | 152 | 2659 | 245 | 324 | 312 à 356 | +20 | 396 | 388 à 444 | +4 |
| balises en fin de page | 96 | 263 | 4659 | 300 | 340 | 324 à 392 | +36 | 420 | 412 à 468 | +28 |
| balises en fin de page | 196 | 541 | 9619 | 408 | 456 | 436 à 548 | +152 | 636 | 616 à 716 | +244 |
| données JSON en fin de page | 27 | 58 | 220 | 223 | 312 | 304 à 344 | +8 | 392 | 388 à 432 | +0 |
| données JSON en fin de page | 57 | 125 | 220 | 246 | 312 | 304 à 328 | +8 | 416 | 408 à 432 | +24 |
| données JSON en fin de page | 96 | 213 | 220 | 307 | 328 | 316 à 356 | +24 | 424 | 408 à 472 | +32 |
| données JSON en fin de page | 196 | 434 | 220 | 408 | 436 | 408 à 508 | +132 | 644 | 628 à 716 | +252 |
| styles en ligne dans le `head` | 27 | 66 | 220 | 218 | 308 | 300 à 328 | +4 | 396 | 384 à 404 | +4 |
| styles en ligne dans le `head` | 57 | 146 | 220 | 246 | 312 | 304 à 332 | +8 | 436 | 408 à 440 | +44 |
| styles en ligne dans le `head` | 97 | 252 | 220 | 303 | 332 | 320 à 336 | +28 | 480 | 464 à 492 | +88 |
| styles en ligne dans le `head` | 197 | 517 | 220 | 406 | 440 | 420 à 516 | +136 | 592 | 568 à 672 | +200 |

Durées en millisecondes, médianes, depuis le début de la navigation. Écart avec la page de base.
