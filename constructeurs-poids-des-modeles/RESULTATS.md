# Résultats : poids de modèles publics de constructeurs de sites

## Sans navigateur (curl), 2026-12-22

Cinq modèles par constructeur, page d'accueil : médiane (minimum à maximum). Ko = 1 000 octets.

| Constructeur | HTML transféré, Ko | HTML décompressé, Ko | Part du HTML en CSS, % | Fichiers JavaScript référencés | JavaScript référencé, transféré, Ko | Images en `lazy` |
|---|---|---|---|---|---|---|
| wix | 196 (146 à 238) | 1 673 (991 à 1 700) | 54 (42 à 66) | 12 (11 à 16) | 337 (206 à 436) | 6 sur 58 |
| squarespace | 41 (36 à 67) | 902 (240 à 1 116) | 7 (5 à 18) | 30 (20 à 31) | 984 (806 à 1 060) | 28 sur 45 |
| webflow | 13 (7 à 40) | 60 (35 à 186) | 4 (0 à 6) | 8 (5 à 10) | 178 (136 à 194) | 115 sur 118 |
| framer | 44 (29 à 74) | 748 (332 à 3 698) | 59 (47 à 67) | 17 (13 à 21) | 376 (305 à 587) | 227 sur 995 |

Modèles dont toutes les images sont en `lazy`, celle du haut comprise : wix 0 sur 5, squarespace 0 sur 5, webflow 2 sur 5, framer 0 sur 5.

## Dans Chromium 156.0.8078.4, premier affichage à froid, sans défilement (jusqu'à 5 s après `load`), 2026-12-22

Témoins exigés, sans quoi la série est refusée : page locale aux octets connus dans chaque vue, puis, pour chaque modèle, code 200 et fichiers servis par le constructeur.

| Constructeur | Vue | Modèles lus | JavaScript transféré, Ko | JavaScript exécuté, % | Images, Ko | Polices, Ko | Total, Ko | Nœuds DOM | Images du premier écran en `lazy` |
|---|---|---|---|---|---|---|---|---|---|
| framer | mobile | 5 | 412 (320 à 635) | 62 (52 à 68) | 471 (253 à 2 424) | 182 (144 à 291) | 996 (894 à 3 098) | 2 097 (409 à 3 124) | 0 sur 7 |
| framer | bureau | 5 | 417 (320 à 635) | 66 (52 à 68) | 1 006 (252 à 2 993) | 182 (143 à 290) | 1 502 (904 à 3 666) | 2 168 (415 à 4 045) | 0 sur 7 |
| squarespace | mobile | 5 | 1 219 (1 010 à 1 497) | 31 (30 à 34) | 240 (90 à 562) | 126 (23 à 269) | 1 951 (1 551 à 2 244) | 657 (581 à 849) | 0 sur 4 |
| squarespace | bureau | 5 | 1 213 (1 012 à 1 501) | 31 (30 à 34) | 673 (336 à 814) | 126 (15 à 269) | 2 179 (1 799 à 2 889) | 657 (581 à 876) | 0 sur 6 |
| webflow | mobile | 5 | 198 (167 à 219) | 37 (31 à 44) | 297 (171 à 330) | 79 (32 à 196) | 790 (497 à 2 924) | 697 (523 à 2 162) | 4 sur 6 |
| webflow | bureau | 5 | 197 (167 à 219) | 37 (31 à 46) | 459 (271 à 860) | 79 (32 à 195) | 917 (602 à 3 013) | 697 (523 à 2 162) | 4 sur 6 |
| wix | mobile | 5 | 1 142 (988 à 1 309) | 39 (37 à 46) | 256 (132 à 599) | 53 (46 à 78) | 2 053 (1 810 à 3 862) | 602 (303 à 868) | 0 sur 7 |
| wix | bureau | 5 | 1 144 (994 à 1 308) | 39 (37 à 46) | 206 (126 à 423) | 70 (46 à 86) | 2 067 (1 736 à 12 871) | 598 (302 à 868) | 0 sur 11 |

Modèles ayant au moins une image du premier écran en `lazy` (mobile) : framer 0 sur 5, squarespace 0 sur 5, webflow 3 sur 5, wix 0 sur 5.
