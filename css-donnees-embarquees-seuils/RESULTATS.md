# Résultats : icônes et police en base64 dans la feuille de style

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 488 ms ligne libre ; sonde rapide : 211 ms ligne libre.

## Témoins

- 216 premières visites, 9 par case ; icônes demandées par cas : temoin 0, dedans-2 0, fichiers-2 1, dedans-10 0, fichiers-10 5, dedans-50 0, fichiers-50 5, dedans-100 0, fichiers-100 5 ; police chargée : 54 visites sur 54.

## 1,6 Mbit/s et 150 ms

| Livraison | Feuille transférée (Ko) | Feuille reçue | FCP | min à max | Écart avec le témoin | Tout affiché | min à max |
|---|---|---|---|---|---|---|---|
| ni icône ni police | 15,1 | 740 | 764 | 748 à 876 | +0 | 764 | 748 à 876 |
| une icône de 2 Ko, embarquée | 17,8 | 837 | 860 | 780 à 888 | +96 | 860 | 780 à 888 |
| une icône de 2 Ko, en fichier | 15,1 | 833 | 852 | 748 à 876 | +88 | 1007 | 907 à 1017 |
| cinq icônes de 2 Ko, embarquées | 26,2 | 882 | 912 | 892 à 936 | +148 | 912 | 892 à 936 |
| cinq icônes de 2 Ko, en fichiers | 15,1 | 830 | 848 | 756 à 896 | +84 | 1055 | 956 à 1095 |
| cinq icônes de 10 Ko, embarquées | 66,1 | 1086 | 1116 | 1096 à 1148 | +352 | 1116 | 1096 à 1148 |
| cinq icônes de 10 Ko, en fichiers | 15,1 | 831 | 856 | 736 à 868 | +92 | 1282 | 1189 à 1306 |
| cinq icônes de 20 Ko, embarquées | 118,4 | 1405 | 1424 | 1384 à 1448 | +660 | 1424 | 1384 à 1448 |
| cinq icônes de 20 Ko, en fichiers | 15,1 | 827 | 852 | 752 à 888 | +88 | 1566 | 1454 à 1596 |
| police de 24 Ko, embarquée | 40,5 | 969 | 1000 | 960 à 1016 | +236 | 1000 | 960 à 1016 |
| police de 24 Ko, en fichier | 15,2 | 832 | 856 | 752 à 868 | +92 | 1133 | 1035 à 1145 |
| police de 24 Ko, en fichier préchargé | 15,2 | 834 | 952 | 840 à 964 | +188 | 952 | 928 à 966 |

| Contenu | FCP, embarqué moins fichiers | Tout affiché, embarqué moins fichiers |
|---|---|---|
| 2 Ko d’icônes | +8 | -147 |
| 10 Ko d’icônes | +64 | -143 |
| 50 Ko d’icônes | +260 | -166 |
| 100 Ko d’icônes | +572 | -142 |
| police, face au fichier simple | +144 | -133 |
| police, face au fichier préchargé | +48 | +48 |

## 9 Mbit/s et 60 ms

| Livraison | Feuille transférée (Ko) | Feuille reçue | FCP | min à max | Écart avec le témoin | Tout affiché | min à max |
|---|---|---|---|---|---|---|---|
| ni icône ni police | 15,1 | 327 | 344 | 284 à 364 | +0 | 344 | 284 à 364 |
| une icône de 2 Ko, embarquée | 17,8 | 342 | 364 | 292 à 384 | +20 | 364 | 292 à 384 |
| une icône de 2 Ko, en fichier | 15,1 | 348 | 364 | 344 à 380 | +20 | 417 | 389 à 432 |
| cinq icônes de 2 Ko, embarquées | 26,2 | 344 | 368 | 360 à 420 | +24 | 368 | 360 à 420 |
| cinq icônes de 2 Ko, en fichiers | 15,1 | 328 | 344 | 292 à 376 | +0 | 403 | 351 à 435 |
| cinq icônes de 10 Ko, embarquées | 66,1 | 431 | 460 | 420 à 508 | +116 | 460 | 420 à 508 |
| cinq icônes de 10 Ko, en fichiers | 15,1 | 346 | 364 | 304 à 388 | +20 | 497 | 436 à 546 |
| cinq icônes de 20 Ko, embarquées | 118,4 | 478 | 512 | 472 à 528 | +168 | 512 | 472 à 528 |
| cinq icônes de 20 Ko, en fichiers | 15,1 | 343 | 360 | 288 à 388 | +16 | 561 | 486 à 571 |
| police de 24 Ko, embarquée | 40,5 | 355 | 388 | 376 à 428 | +44 | 388 | 376 à 428 |
| police de 24 Ko, en fichier | 15,2 | 340 | 360 | 344 à 380 | +16 | 440 | 421 à 456 |
| police de 24 Ko, en fichier préchargé | 15,2 | 337 | 380 | 368 à 396 | +36 | 380 | 368 à 396 |

| Contenu | FCP, embarqué moins fichiers | Tout affiché, embarqué moins fichiers |
|---|---|---|
| 2 Ko d’icônes | +0 | -53 |
| 10 Ko d’icônes | +24 | -35 |
| 50 Ko d’icônes | +96 | -37 |
| 100 Ko d’icônes | +152 | -49 |
| police, face au fichier simple | +28 | -52 |
| police, face au fichier préchargé | +8 | +8 |

Durées en millisecondes, médianes, depuis le début de la navigation. « Tout affiché » : le plus tardif du premier affichage, de la dernière icône reçue et de la police reçue.
