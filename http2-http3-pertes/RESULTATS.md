# Résultats : HTTP/2 et HTTP/3 selon la perte de paquets

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx version: nginx/1.30.9.

## Témoins

- 480 premières visites, 20 par case ; protocole de toutes les requêtes conforme : oui ; image principale en LCP : 480 ; 656 Ko par page.
- Paquets perdus relevés sur le routeur (`-c` : Caddy) : lent-0 0,0 %, lent-0-c 0,0 %, lent-1 1,1 %, lent-1-c 1,0 %, lent-3 3,0 %, lent-3-c 3,0 %, rapide-0 0,0 %, rapide-0-c 0,0 %, rapide-1 1,0 %, rapide-1-c 1,0 %, rapide-3 3,1 %, rapide-3-c 2,8 %. Taux hors de quatre écarts types du taux demandé : aucun.

## nginx 1.30.9, 1,6 Mbit/s et 150 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 314 | 165 | −48 % | 325 | 172 | −47 % |
| Ouverture de la connexion | 1 % | 316 | 165 | −48 % | 327 | 178 | −46 % |
| Ouverture de la connexion | 3 % | 317 | 167 | −47 % | 366 | 325 | −11 % |
| Premier affichage | 0 % | 836 | 652 | −22 % | 864 | 696 | −19 % |
| Premier affichage | 1 % | 844 | 656 | −22 % | 928 | 716 | −23 % |
| Premier affichage | 3 % | 896 | 1080 | +21 % | 1660 | 6692 | +303 % |
| Image principale (LCP) | 0 % | 1952 | 3172 | +62 % | 2000 | 3200 | +60 % |
| Image principale (LCP) | 1 % | 2130 | 3166 | +49 % | 2504 | 5912 | +136 % |
| Image principale (LCP) | 3 % | 2888 | 7994 | +177 % | 5956 | 14372 | +141 % |
| Page complète (`load`) | 0 % | 4258 | 4104 | −4 % | 4284 | 4137 | −3 % |
| Page complète (`load`) | 1 % | 4442 | 4200 | −5 % | 8189 | 6709 | −18 % |
| Page complète (`load`) | 3 % | 11378 | 10374 | −9 % | 15060 | 16144 | +7 % |

## Caddy 2.11.7, 1,6 Mbit/s et 150 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 317 | 165 | −48 % | 325 | 178 | −45 % |
| Ouverture de la connexion | 1 % | 315 | 166 | −47 % | 327 | 180 | −45 % |
| Ouverture de la connexion | 3 % | 323 | 166 | −49 % | 1525 | 200 | −87 % |
| Premier affichage | 0 % | 1508 | 652 | −57 % | 2360 | 680 | −71 % |
| Premier affichage | 1 % | 1836 | 642 | −65 % | 2316 | 744 | −68 % |
| Premier affichage | 3 % | 1960 | 690 | −65 % | 4824 | 1032 | −79 % |
| Image principale (LCP) | 0 % | 4214 | 1234 | −71 % | 4292 | 1264 | −71 % |
| Image principale (LCP) | 1 % | 4308 | 1246 | −71 % | 7152 | 1552 | −78 % |
| Image principale (LCP) | 3 % | 7590 | 1362 | −82 % | 16520 | 2220 | −87 % |
| Page complète (`load`) | 0 % | 4241 | 4029 | −5 % | 4280 | 4053 | −5 % |
| Page complète (`load`) | 1 % | 4314 | 4294 | −0 % | 9178 | 6958 | −24 % |
| Page complète (`load`) | 3 % | 9830 | 8236 | −16 % | 16510 | 9163 | −45 % |

## nginx 1.30.9, 9 Mbit/s et 60 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 125 | 64 | −49 % | 136 | 68 | −50 % |
| Ouverture de la connexion | 1 % | 125 | 64 | −49 % | 144 | 137 | −5 % |
| Ouverture de la connexion | 3 % | 126 | 64 | −49 % | 143 | 76 | −47 % |
| Premier affichage | 0 % | 338 | 282 | −17 % | 352 | 288 | −18 % |
| Premier affichage | 1 % | 332 | 284 | −14 % | 404 | 1172 | +190 % |
| Premier affichage | 3 % | 350 | 294 | −16 % | 412 | 2836 | +588 % |
| Image principale (LCP) | 0 % | 576 | 768 | +33 % | 592 | 780 | +32 % |
| Image principale (LCP) | 1 % | 626 | 944 | +51 % | 1296 | 3660 | +182 % |
| Image principale (LCP) | 3 % | 848 | 2548 | +200 % | 2160 | 5184 | +140 % |
| Page complète (`load`) | 0 % | 978 | 924 | −5 % | 993 | 932 | −6 % |
| Page complète (`load`) | 1 % | 1388 | 988 | −29 % | 3613 | 4357 | +21 % |
| Page complète (`load`) | 3 % | 3404 | 4028 | +18 % | 6601 | 5516 | −16 % |

## Caddy 2.11.7, 9 Mbit/s et 60 ms

| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |
|---|---|---|---|---|---|---|---|
| Ouverture de la connexion | 0 % | 125 | 64 | −49 % | 129 | 70 | −46 % |
| Ouverture de la connexion | 1 % | 126 | 65 | −48 % | 140 | 73 | −48 % |
| Ouverture de la connexion | 3 % | 127 | 66 | −48 % | 448 | 334 | −25 % |
| Premier affichage | 0 % | 528 | 238 | −55 % | 624 | 256 | −59 % |
| Premier affichage | 1 % | 560 | 242 | −57 % | 1316 | 312 | −76 % |
| Premier affichage | 3 % | 694 | 252 | −64 % | 2320 | 500 | −78 % |
| Image principale (LCP) | 0 % | 962 | 360 | −63 % | 1000 | 376 | −62 % |
| Image principale (LCP) | 1 % | 1044 | 406 | −61 % | 3012 | 512 | −83 % |
| Image principale (LCP) | 3 % | 3472 | 498 | −86 % | 6660 | 896 | −87 % |
| Page complète (`load`) | 0 % | 974 | 848 | −13 % | 986 | 863 | −12 % |
| Page complète (`load`) | 1 % | 1188 | 1426 | +20 % | 3388 | 2168 | −36 % |
| Page complète (`load`) | 3 % | 4060 | 2981 | −27 % | 6718 | 4177 | −38 % |

Durées en millisecondes depuis le début de la navigation. Écart : HTTP/3 par rapport à HTTP/2, négatif quand HTTP/3 est plus rapide.
