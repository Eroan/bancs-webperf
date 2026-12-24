# Résultats : combien d’images sans `loading="lazy"` ?

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 478 ms ligne libre ; sonde rapide : 198 ms ligne libre.

## Témoins

- 168 premières visites ; par case, 3 au repos et 9 avec défilement ; photo principale en LCP : 168 ; vignettes toutes chargées en fin de défilement : 126 visites sur 126 ; connexion estimée par Chrome : 4g.
- Photo principale 101,5 Ko, vignette 24,1 Ko ; vignettes visibles sans défiler : 4.

## 1,6 Mbit/s et 150 ms

| Images | LCP | min à max | Écart | Quatre premières vignettes reçues | Octets sans défiler (Ko) | Vignettes en retard à l’écran, sur 24 | Retard médian | Pire retard, médiane des visites | Décalage de mise en page, le plus haut |
|---|---|---|---|---|---|---|---|---|---|
| aucune différée | 1416 | 1400 à 1448 | +0 | 1920 | 697 | 22 | 528 | 997 | 0,000 |
| aucune différée, photo principale en `fetchpriority="high"` | 1420 | 1392 à 1452 | +4 | 1924 | 697 | 22 | 495 | 926 | 0,000 |
| toutes en `loading="lazy"`, photo principale comprise | 1572 | 1548 à 1644 | +156 | 2087 | 455 | 22 | 541 | 986 | 0,000 |
| photo principale directe et prioritaire, vignettes en `lazy` | 1416 | 1384 à 1468 | +0 | 1918 | 455 | 22 | 553 | 1018 | 0,000 |
| la même, quatre premières vignettes directes | 1418 | 1392 à 1444 | +2 | 1918 | 407 | 22 | 498 | 926 | 0,000 |
| photo principale directe, vignettes par script | 1408 | 1388 à 1440 | -8 | 2112 | 268 | 23 | 704 | 1150 | 0,000 |
| toutes par script | 1602 | 1568 à 1652 | +186 | 2099 | 268 | 22 | 548 | 1040 | 0,000 |

## 9 Mbit/s et 60 ms

| Images | LCP | min à max | Écart | Quatre premières vignettes reçues | Octets sans défiler (Ko) | Vignettes en retard à l’écran, sur 24 | Retard médian | Pire retard, médiane des visites | Décalage de mise en page, le plus haut |
|---|---|---|---|---|---|---|---|---|---|
| aucune différée | 492 | 480 à 548 | -16 | 576 | 697 | 0 | 0 | 0 | 0,000 |
| aucune différée, photo principale en `fetchpriority="high"` | 506 | 496 à 556 | -2 | 588 | 697 | 0 | 0 | 0 | 0,000 |
| toutes en `loading="lazy"`, photo principale comprise | 576 | 556 à 604 | +68 | 658 | 455 | 0 | 0 | 0 | 0,000 |
| photo principale directe et prioritaire, vignettes en `lazy` | 508 | 484 à 564 | +0 | 584 | 455 | 0 | 0 | 0 | 0,000 |
| la même, quatre premières vignettes directes | 502 | 476 à 532 | -6 | 587 | 407 | 0 | 0 | 0 | 0,000 |
| photo principale directe, vignettes par script | 496 | 476 à 520 | -12 | 669 | 268 | 0 | 0 | 0 | 0,000 |
| toutes par script | 572 | 544 à 628 | +64 | 650 | 268 | 0 | 0 | 0 | 0,000 |

Durées en millisecondes, médianes, depuis le début de la navigation. Écart avec la quatrième ligne. Défilement d’un écran toutes les 600 ms, commencé dès la photo principale arrivée ; retard : temps entre l’entrée de la vignette à l’écran et son arrivée.
