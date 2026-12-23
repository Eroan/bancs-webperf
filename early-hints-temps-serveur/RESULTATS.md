# Résultats : Early Hints selon le temps de serveur

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 210 premières visites, 7 par case ; HTTP/2 : 210 ; image principale en LCP : 210 ; trois sous-ressources demandées une seule fois : 210 ; décalage maximal 0,001.
- Origine de la demande de la feuille : sans annonce link, en 103 early-hints/link ; de l’image : 103 avec image early-hints/link.

## 1,6 Mbit/s et 150 ms

| Temps de serveur | Annonce | Premier octet | Début de la réponse finale | Feuille reçue | FCP | LCP | LCP, min à max | Police reçue |
|---|---|---|---|---|---|---|---|---|
| 50 | aucune annonce | 533 | 533 | 805 | 824 | 1372 | 1364 à 1380 | 1501 |
| 50 | `Link` sur la réponse finale : feuille, police, image | 536 | 536 | 803 | 924 | 1512 | 1504 à 1520 | 942 |
| 50 | 103 : feuille | 476 | 534 | 741 | 760 | 1308 | 1296 à 1324 | 1436 |
| 50 | 103 : feuille et image | 475 | 530 | 740 | 764 | 1308 | 1300 à 1316 | 1436 |
| 50 | 103 : feuille, police et image | 476 | 533 | 741 | 860 | 1448 | 1436 à 1480 | 877 |
| 300 | aucune annonce | 783 | 783 | 1056 | 1072 | 1624 | 1616 à 1636 | 1749 |
| 300 | `Link` sur la réponse finale : feuille, police, image | 784 | 784 | 1060 | 1192 | 1764 | 1752 à 1772 | 1199 |
| 300 | 103 : feuille | 478 | 783 | 789 | 816 | 1512 | 1504 à 1536 | 1642 |
| 300 | 103 : feuille et image | 481 | 1307 | 1313 | 1340 | 1340 | 1332 à 1356 | 1615 |
| 300 | 103 : feuille, police et image | 478 | 1435 | 1445 | 1472 | 1472 | 1460 à 1624 | 1445 |
| 1000 | aucune annonce | 1485 | 1485 | 1757 | 1784 | 2324 | 2320 à 2344 | 2453 |
| 1000 | `Link` sur la réponse finale : feuille, police, image | 1486 | 1486 | 1757 | 1776 | 2468 | 2448 à 2492 | 1895 |
| 1000 | 103 : feuille | 474 | 1480 | 1490 | 1516 | 2208 | 2204 à 2216 | 2343 |
| 1000 | 103 : feuille et image | 474 | 1480 | 1488 | 1516 | 1516 | 1504 à 1660 | 1793 |
| 1000 | 103 : feuille, police et image | 477 | 1485 | 1493 | 1524 | 1524 | 1504 à 1540 | 1493 |

## 9 Mbit/s et 60 ms

| Temps de serveur | Annonce | Premier octet | Début de la réponse finale | Feuille reçue | FCP | LCP | LCP, min à max | Police reçue |
|---|---|---|---|---|---|---|---|---|
| 50 | aucune annonce | 251 | 251 | 344 | 372 | 460 | 448 à 472 | 472 |
| 50 | `Link` sur la réponse finale : feuille, police, image | 246 | 246 | 341 | 380 | 508 | 492 à 528 | 364 |
| 50 | 103 : feuille | 192 | 247 | 277 | 304 | 424 | 412 à 488 | 441 |
| 50 | 103 : feuille et image | 193 | 251 | 277 | 296 | 396 | 392 à 404 | 415 |
| 50 | 103 : feuille, police et image | 192 | 247 | 276 | 328 | 432 | 424 à 448 | 301 |
| 300 | aucune annonce | 506 | 506 | 594 | 620 | 708 | 696 à 724 | 720 |
| 300 | `Link` sur la réponse finale : feuille, police, image | 504 | 504 | 592 | 644 | 760 | 748 à 776 | 617 |
| 300 | 103 : feuille | 196 | 501 | 504 | 524 | 676 | 672 à 688 | 693 |
| 300 | 103 : feuille et image | 194 | 501 | 506 | 540 | 540 | 524 à 548 | 611 |
| 300 | 103 : feuille, police et image | 195 | 502 | 506 | 528 | 528 | 524 à 544 | 506 |
| 1000 | aucune annonce | 1203 | 1203 | 1296 | 1320 | 1408 | 1396 à 1416 | 1423 |
| 1000 | `Link` sur la réponse finale : feuille, police, image | 1200 | 1200 | 1295 | 1344 | 1468 | 1456 à 1476 | 1322 |
| 1000 | 103 : feuille | 196 | 1204 | 1215 | 1244 | 1388 | 1372 à 1400 | 1403 |
| 1000 | 103 : feuille et image | 195 | 1198 | 1207 | 1244 | 1244 | 1224 à 1276 | 1309 |
| 1000 | 103 : feuille, police et image | 194 | 1204 | 1213 | 1244 | 1244 | 1220 à 1256 | 1213 |

Durées en millisecondes, médianes, depuis le début de la navigation.
