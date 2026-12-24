# Résultats : combien d’images sans `loading="lazy"` ?

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 476 ms ligne libre ; sonde rapide : 209 ms ligne libre.

## Témoins

- 168 premières visites ; par case, 3 au repos et 9 avec défilement ; photo principale en LCP : 168 ; vignettes toutes chargées en fin de défilement : 126 visites sur 126 ; connexion estimée par Chrome : 4g.
- Photo principale 101,5 Ko, vignette 24,1 Ko ; vignettes visibles sans défiler : 4.

## 1,6 Mbit/s et 150 ms

| Images | LCP | min à max | Écart | Quatre premières vignettes reçues | Octets sans défiler (Ko) | Vignettes en retard à l’écran, sur 24 | Retard médian | Pire retard, médiane des visites | Décalage de mise en page, le plus haut |
|---|---|---|---|---|---|---|---|---|---|
| aucune différée | 1380 | 1364 à 1388 | +112 | 2318 | 697 | 24 | 1220 | 2349 | 0,000 |
| aucune différée, photo principale en `fetchpriority="high"` | 1372 | 1348 à 1456 | +104 | 2328 | 697 | 24 | 1034 | 1844 | 0,000 |
| toutes en `loading="lazy"`, photo principale comprise | 1442 | 1432 à 1464 | +174 | 2240 | 455 | 24 | 1189 | 1951 | 0,000 |
| photo principale directe et prioritaire, vignettes en `lazy` | 1268 | 1260 à 1280 | +0 | 2559 | 455 | 24 | 1138 | 1874 | 0,000 |
| la même, quatre premières vignettes directes | 1376 | 1360 à 1404 | +108 | 2324 | 407 | 24 | 1185 | 1807 | 0,000 |
| photo principale directe, vignettes par script | 1298 | 1292 à 1332 | +30 | 1964 | 268 | 23 | 657 | 1030 | 0,000 |
| toutes par script | 1472 | 1456 à 1500 | +204 | 2130 | 268 | 24 | 648 | 929 | 0,000 |

## 9 Mbit/s et 60 ms

| Images | LCP | min à max | Écart | Quatre premières vignettes reçues | Octets sans défiler (Ko) | Vignettes en retard à l’écran, sur 24 | Retard médian | Pire retard, médiane des visites | Décalage de mise en page, le plus haut |
|---|---|---|---|---|---|---|---|---|---|
| aucune différée | 436 | 424 à 456 | +22 | 706 | 697 | 0 | 0 | 0 | 0,000 |
| aucune différée, photo principale en `fetchpriority="high"` | 442 | 420 à 460 | +28 | 644 | 697 | 0 | 0 | 0 | 0,000 |
| toutes en `loading="lazy"`, photo principale comprise | 476 | 464 à 484 | +62 | 685 | 455 | 0 | 0 | 0 | 0,000 |
| photo principale directe et prioritaire, vignettes en `lazy` | 414 | 396 à 460 | +0 | 624 | 455 | 0 | 0 | 0 | 0,000 |
| la même, quatre premières vignettes directes | 442 | 420 à 468 | +28 | 682 | 407 | 0 | 0 | 0 | 0,000 |
| photo principale directe, vignettes par script | 428 | 412 à 452 | +14 | 588 | 268 | 0 | 0 | 0 | 0,000 |
| toutes par script | 482 | 464 à 544 | +68 | 660 | 268 | 0 | 0 | 0 | 0,000 |

Durées en millisecondes, médianes, depuis le début de la navigation. Écart avec la quatrième ligne. Défilement d’un écran toutes les 600 ms, commencé dès la photo principale arrivée ; retard : temps entre l’entrée de la vignette à l’écran et son arrivée.
