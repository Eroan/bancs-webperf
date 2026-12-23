# Résultats : HTTP/2 et HTTP/3 selon la perte de paquets

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx version: nginx/1.30.9.

## Témoins

- 480 premières visites, 20 par case ; protocole de toutes les requêtes conforme : oui ; image principale en LCP : 480 ; 656 Ko par page.
- Paquets perdus relevés sur le routeur (`-c` : Caddy) : lent-0 0,0 %, lent-0-c 0,0 %, lent-1 1,0 %, lent-1-c 1,1 %, lent-3 3,1 %, lent-3-c 2,9 %, rapide-0 0,0 %, rapide-0-c 0,0 %, rapide-1 1,1 %, rapide-1-c 1,0 %, rapide-3 2,9 %, rapide-3-c 3,0 %. Taux hors de quatre écarts types du taux demandé : aucun.

## nginx 1.30.9, 1,6 Mbit/s et 150 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 316 | 166 | −47 % | 323 | 186 | −42 % |
| Ouverture de la connexion | 1 % | 315 | 166 | −47 % | 321 | 174 | −46 % |
| Ouverture de la connexion | 3 % | 318 | 166 | −48 % | 1484 | 179 | −88 % |
| Premier affichage | 0 % | 838 | 648 | −23 % | 880 | 712 | −19 % |
| Premier affichage | 1 % | 844 | 650 | −23 % | 872 | 3756 | +331 % |
| Premier affichage | 3 % | 1000 | 692 | −31 % | 2232 | 6388 | +186 % |
| Image principale (LCP) | 0 % | 1956 | 3156 | +61 % | 2020 | 3232 | +60 % |
| Image principale (LCP) | 1 % | 2040 | 3444 | +69 % | 2556 | 5284 | +107 % |
| Image principale (LCP) | 3 % | 2884 | 6534 | +127 % | 6300 | 10596 | +68 % |
| Page complète (`load`) | 0 % | 4258 | 4084 | −4 % | 4300 | 4157 | −3 % |
| Page complète (`load`) | 1 % | 4318 | 4126 | −4 % | 6512 | 8298 | +27 % |
| Page complète (`load`) | 3 % | 10286 | 9242 | −10 % | 17135 | 13243 | −23 % |

## Caddy 2.11.7, 1,6 Mbit/s et 150 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 318 | 166 | −48 % | 330 | 171 | −48 % |
| Ouverture de la connexion | 1 % | 316 | 166 | −47 % | 333 | 171 | −49 % |
| Ouverture de la connexion | 3 % | 317 | 166 | −48 % | 1536 | 198 | −87 % |
| Premier affichage | 0 % | 1592 | 632 | −60 % | 2544 | 660 | −74 % |
| Premier affichage | 1 % | 1550 | 652 | −58 % | 2584 | 1016 | −61 % |
| Premier affichage | 3 % | 1792 | 732 | −59 % | 7532 | 964 | −87 % |
| Image principale (LCP) | 0 % | 4188 | 1196 | −71 % | 4272 | 1268 | −70 % |
| Image principale (LCP) | 1 % | 4280 | 1248 | −71 % | 8952 | 1616 | −82 % |
| Image principale (LCP) | 3 % | 8692 | 1374 | −84 % | 15512 | 1788 | −88 % |
| Page complète (`load`) | 0 % | 4258 | 4030 | −5 % | 4276 | 4045 | −5 % |
| Page complète (`load`) | 1 % | 4391 | 4590 | +5 % | 9253 | 7290 | −21 % |
| Page complète (`load`) | 3 % | 9160 | 7368 | −20 % | 15502 | 9753 | −37 % |

## nginx 1.30.9, 9 Mbit/s et 60 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 125 | 64 | −49 % | 135 | 71 | −47 % |
| Ouverture de la connexion | 1 % | 126 | 66 | −48 % | 133 | 75 | −44 % |
| Ouverture de la connexion | 3 % | 126 | 65 | −49 % | 133 | 129 | −3 % |
| Premier affichage | 0 % | 336 | 286 | −15 % | 352 | 320 | −9 % |
| Premier affichage | 1 % | 340 | 284 | −16 % | 396 | 360 | −9 % |
| Premier affichage | 3 % | 352 | 296 | −16 % | 472 | 3096 | +556 % |
| Image principale (LCP) | 0 % | 576 | 776 | +35 % | 604 | 824 | +36 % |
| Image principale (LCP) | 1 % | 634 | 828 | +31 % | 1204 | 2456 | +104 % |
| Image principale (LCP) | 3 % | 1026 | 3674 | +258 % | 1824 | 5656 | +210 % |
| Page complète (`load`) | 0 % | 978 | 930 | −5 % | 1003 | 975 | −3 % |
| Page complète (`load`) | 1 % | 1083 | 1030 | −5 % | 3384 | 2599 | −23 % |
| Page complète (`load`) | 3 % | 4412 | 4362 | −1 % | 5629 | 6329 | +12 % |

## Caddy 2.11.7, 9 Mbit/s et 60 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 126 | 65 | −48 % | 133 | 72 | −46 % |
| Ouverture de la connexion | 1 % | 124 | 64 | −49 % | 137 | 135 | −1 % |
| Ouverture de la connexion | 3 % | 126 | 66 | −48 % | 448 | 71 | −84 % |
| Premier affichage | 0 % | 428 | 240 | −44 % | 592 | 264 | −55 % |
| Premier affichage | 1 % | 602 | 232 | −61 % | 1092 | 292 | −73 % |
| Premier affichage | 3 % | 604 | 238 | −61 % | 2536 | 360 | −86 % |
| Image principale (LCP) | 0 % | 964 | 362 | −62 % | 1000 | 376 | −62 % |
| Image principale (LCP) | 1 % | 1220 | 390 | −68 % | 3360 | 620 | −82 % |
| Image principale (LCP) | 3 % | 4072 | 466 | −89 % | 6324 | 896 | −86 % |
| Page complète (`load`) | 0 % | 972 | 851 | −12 % | 989 | 865 | −13 % |
| Page complète (`load`) | 1 % | 1239 | 956 | −23 % | 3522 | 2420 | −31 % |
| Page complète (`load`) | 3 % | 4345 | 2758 | −37 % | 6316 | 3951 | −37 % |

Durées en millisecondes depuis le début de la navigation. Écart : HTTP/3 par rapport à HTTP/2, négatif quand HTTP/3 est plus rapide.
