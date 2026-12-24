# Résultats : le même code en 1, 6, 25, 100 ou 300 fichiers

Série du 2026-12-24, Chrome 159.0.8154.113, nginx 1.30.9, liaison à 10 Mbit/s et 50 ms d'aller-retour, 9 passages à cache vide. 402 632 octets de JavaScript, 1 800 modules ; temps du début de la navigation à l'exécution du dernier script (`defer`).

Témoins : conformes (protocole de chaque réponse, 1 800 modules exécutés, nombre de fichiers).

## Temps médian (ms), minimum et maximum entre parenthèses

| Liaison | 1 fichier | 6 fichiers | 25 fichiers | 100 fichiers | 300 fichiers |
|---|---|---|---|---|---|
| HTTP/1.1 | 453 (374 à 505) | 498 (456 à 537) | 606 (562 à 673) | 1 365 (1 188 à 1 535) | 3 623 (2 941 à 3 909) |
| HTTP/2 | 367 (363 à 375) | 364 (362 à 368) | 379 (374 à 392) | 404 (400 à 431) | 475 (470 à 486) |
| HTTP/3 | 336 (331 à 346) | 337 (330 à 371) | 345 (338 à 358) | 382 (375 à 394) | 561 (554 à 570) |
| HTTP/2, 1 % de pertes | 369 (363 à 492) | 368 (366 à 1 072) | 393 (378 à 731) | 438 (402 à 1 689) | 504 (473 à 681) |
| HTTP/3, 1 % de pertes | 351 (340 à 462) | 343 (325 à 485) | 361 (339 à 417) | 460 (402 à 900) | 565 (554 à 917) |

## Poids (octets)

| | 1 fichier | 6 fichiers | 25 fichiers | 100 fichiers | 300 fichiers |
|---|---|---|---|---|---|
| Total compressé (`gzip -6`) | 93 164 | 94 813 | 98 838 | 110 183 | 136 983 |
| Retéléchargé si un module change | 93 164 | 15 802 | 3 954 | 1 102 | 457 |
