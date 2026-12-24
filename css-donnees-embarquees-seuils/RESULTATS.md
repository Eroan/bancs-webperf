# Résultats : icônes et police en base64 dans la feuille de style

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 479 ms ligne libre ; sonde rapide : 198 ms ligne libre.

## Témoins

- 216 premières visites, 9 par case ; icônes demandées par cas : temoin 0, dedans-2 0, fichiers-2 1, dedans-10 0, fichiers-10 5, dedans-50 0, fichiers-50 5, dedans-100 0, fichiers-100 5 ; police chargée : 54 visites sur 54.

## 1,6 Mbit/s et 150 ms

| Livraison | Feuille transférée (Ko) | Feuille reçue | FCP | min à max | Écart avec le témoin | Tout affiché | min à max |
|---|---|---|---|---|---|---|---|
| ni icône ni police | 15,1 | 733 | 752 | 740 à 784 | +0 | 752 | 740 à 784 |
| une icône de 2 Ko, embarquée | 17,8 | 742 | 768 | 756 à 788 | +16 | 768 | 756 à 788 |
| une icône de 2 Ko, en fichier | 15,1 | 733 | 752 | 732 à 780 | +0 | 911 | 894 à 930 |
| cinq icônes de 2 Ko, embarquées | 26,2 | 789 | 816 | 804 à 832 | +64 | 816 | 804 à 832 |
| cinq icônes de 2 Ko, en fichiers | 15,1 | 734 | 752 | 736 à 804 | +0 | 961 | 953 à 975 |
| cinq icônes de 10 Ko, embarquées | 66,1 | 992 | 1028 | 1000 à 1056 | +276 | 1028 | 1000 à 1056 |
| cinq icônes de 10 Ko, en fichiers | 15,1 | 734 | 756 | 736 à 764 | +4 | 1168 | 1153 à 1179 |
| cinq icônes de 20 Ko, embarquées | 118,4 | 1272 | 1300 | 1284 à 1328 | +548 | 1300 | 1284 à 1328 |
| cinq icônes de 20 Ko, en fichiers | 15,1 | 736 | 756 | 740 à 780 | +4 | 1436 | 1421 à 1443 |
| police de 24 Ko, embarquée | 40,5 | 873 | 900 | 884 à 912 | +148 | 900 | 884 à 912 |
| police de 24 Ko, en fichier | 15,2 | 736 | 764 | 744 à 856 | +12 | 1035 | 1020 à 1132 |
| police de 24 Ko, en fichier préchargé | 15,2 | 731 | 852 | 832 à 860 | +100 | 859 | 845 à 871 |

| Contenu | FCP, embarqué moins fichiers | Tout affiché, embarqué moins fichiers |
|---|---|---|
| 2 Ko d’icônes | +16 | -143 |
| 10 Ko d’icônes | +64 | -145 |
| 50 Ko d’icônes | +272 | -140 |
| 100 Ko d’icônes | +544 | -136 |
| police, face au fichier simple | +136 | -135 |
| police, face au fichier préchargé | +48 | +41 |

## 9 Mbit/s et 60 ms

| Livraison | Feuille transférée (Ko) | Feuille reçue | FCP | min à max | Écart avec le témoin | Tout affiché | min à max |
|---|---|---|---|---|---|---|---|
| ni icône ni police | 15,1 | 284 | 312 | 296 à 344 | +0 | 312 | 296 à 344 |
| une icône de 2 Ko, embarquée | 17,8 | 292 | 308 | 292 à 332 | -4 | 308 | 292 à 332 |
| une icône de 2 Ko, en fichier | 15,1 | 292 | 312 | 288 à 332 | +0 | 370 | 358 à 398 |
| cinq icônes de 2 Ko, embarquées | 26,2 | 291 | 312 | 300 à 332 | +0 | 312 | 300 à 332 |
| cinq icônes de 2 Ko, en fichiers | 15,1 | 287 | 312 | 292 à 356 | +0 | 373 | 364 à 401 |
| cinq icônes de 10 Ko, embarquées | 66,1 | 329 | 352 | 332 à 416 | +40 | 352 | 332 à 416 |
| cinq icônes de 10 Ko, en fichiers | 15,1 | 286 | 304 | 288 à 312 | -8 | 411 | 392 à 423 |
| cinq icônes de 20 Ko, embarquées | 118,4 | 401 | 424 | 404 à 460 | +112 | 424 | 404 à 460 |
| cinq icônes de 20 Ko, en fichiers | 15,1 | 286 | 312 | 292 à 328 | +0 | 460 | 450 à 481 |
| police de 24 Ko, embarquée | 40,5 | 310 | 340 | 316 à 360 | +28 | 340 | 316 à 360 |
| police de 24 Ko, en fichier | 15,2 | 287 | 312 | 296 à 328 | +0 | 389 | 380 à 395 |
| police de 24 Ko, en fichier préchargé | 15,2 | 283 | 328 | 304 à 328 | +16 | 328 | 304 à 328 |

| Contenu | FCP, embarqué moins fichiers | Tout affiché, embarqué moins fichiers |
|---|---|---|
| 2 Ko d’icônes | -4 | -62 |
| 10 Ko d’icônes | +0 | -61 |
| 50 Ko d’icônes | +48 | -59 |
| 100 Ko d’icônes | +112 | -36 |
| police, face au fichier simple | +28 | -49 |
| police, face au fichier préchargé | +12 | +12 |

Durées en millisecondes, médianes, depuis le début de la navigation. « Tout affiché » : le plus tardif du premier affichage, de la dernière icône reçue et de la police reçue.
