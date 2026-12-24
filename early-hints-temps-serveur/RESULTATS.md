# Résultats : Early Hints selon le temps de serveur

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 210 premières visites, 7 par case ; HTTP/2 : 210 ; image principale en LCP : 210 ; trois sous-ressources demandées une seule fois : 210 ; décalage maximal 0,001.
- Origine de la demande de la feuille : sans annonce link, en 103 early-hints/link ; de l’image : 103 avec image early-hints/link.

## 1,6 Mbit/s et 150 ms

| Temps de serveur | Annonce | Premier octet | Début de la réponse finale | Feuille reçue | FCP | LCP | LCP, min à max | Police reçue |
|---|---|---|---|---|---|---|---|---|
| 50 | aucune annonce | 533 | 533 | 906 | 920 | 1508 | 1504 à 1524 | 1635 |
| 50 | `Link` sur la réponse finale : feuille, police, image | 534 | 534 | 906 | 1032 | 1644 | 1640 à 1656 | 1060 |
| 50 | 103 : feuille | 478 | 534 | 825 | 844 | 1412 | 1400 à 1436 | 1545 |
| 50 | 103 : feuille et image | 477 | 538 | 833 | 856 | 1424 | 1416 à 1560 | 1558 |
| 50 | 103 : feuille, police et image | 479 | 533 | 837 | 948 | 1564 | 1532 à 1580 | 989 |
| 300 | aucune annonce | 785 | 785 | 1163 | 1192 | 1760 | 1756 à 1780 | 1889 |
| 300 | `Link` sur la réponse finale : feuille, police, image | 783 | 783 | 1160 | 1280 | 1900 | 1892 à 1928 | 1310 |
| 300 | 103 : feuille | 476 | 836 | 846 | 876 | 1592 | 1584 à 1600 | 1723 |
| 300 | 103 : feuille et image | 477 | 1435 | 1438 | 1460 | 1460 | 1456 à 1500 | 1745 |
| 300 | 103 : feuille, police et image | 476 | 1575 | 1580 | 1608 | 1608 | 1592 à 1632 | 1581 |
| 1000 | aucune annonce | 1483 | 1483 | 1858 | 1892 | 2464 | 2452 à 2496 | 2589 |
| 1000 | `Link` sur la réponse finale : feuille, police, image | 1483 | 1483 | 1855 | 1872 | 2596 | 2588 à 2616 | 2010 |
| 1000 | 103 : feuille | 476 | 1485 | 1496 | 1524 | 2332 | 2312 à 2348 | 2457 |
| 1000 | 103 : feuille et image | 477 | 1484 | 1488 | 1512 | 1512 | 1504 à 1524 | 1795 |
| 1000 | 103 : feuille, police et image | 474 | 1575 | 1581 | 1608 | 1608 | 1592 à 1628 | 1581 |

## 9 Mbit/s et 60 ms

| Temps de serveur | Annonce | Premier octet | Début de la réponse finale | Feuille reçue | FCP | LCP | LCP, min à max | Police reçue |
|---|---|---|---|---|---|---|---|---|
| 50 | aucune annonce | 251 | 251 | 392 | 412 | 560 | 536 à 588 | 566 |
| 50 | `Link` sur la réponse finale : feuille, police, image | 247 | 247 | 388 | 464 | 572 | 568 à 580 | 453 |
| 50 | 103 : feuille | 195 | 254 | 329 | 348 | 492 | 468 à 500 | 507 |
| 50 | 103 : feuille et image | 194 | 252 | 330 | 348 | 492 | 464 à 536 | 505 |
| 50 | 103 : feuille, police et image | 196 | 248 | 330 | 404 | 508 | 500 à 536 | 389 |
| 300 | aucune annonce | 499 | 499 | 645 | 664 | 808 | 792 à 824 | 821 |
| 300 | `Link` sur la réponse finale : feuille, police, image | 505 | 505 | 648 | 736 | 840 | 840 à 912 | 715 |
| 300 | 103 : feuille | 195 | 498 | 504 | 524 | 720 | 704 à 728 | 732 |
| 300 | 103 : feuille et image | 208 | 513 | 517 | 544 | 544 | 528 à 592 | 620 |
| 300 | 103 : feuille, police et image | 203 | 522 | 531 | 556 | 556 | 524 à 572 | 531 |
| 1000 | aucune annonce | 1197 | 1197 | 1343 | 1364 | 1504 | 1496 à 1528 | 1519 |
| 1000 | `Link` sur la réponse finale : feuille, police, image | 1201 | 1201 | 1348 | 1440 | 1540 | 1520 à 1560 | 1411 |
| 1000 | 103 : feuille | 197 | 1202 | 1208 | 1228 | 1492 | 1464 à 1516 | 1499 |
| 1000 | 103 : feuille et image | 196 | 1205 | 1228 | 1252 | 1252 | 1224 à 1296 | 1325 |
| 1000 | 103 : feuille, police et image | 196 | 1201 | 1210 | 1240 | 1240 | 1228 à 1304 | 1210 |

Durées en millisecondes, médianes, depuis le début de la navigation.
