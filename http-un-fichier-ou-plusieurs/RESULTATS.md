# Résultats : le même code en 1, 6, 25, 100 ou 300 fichiers

Série du 2026-12-23, Chrome 159.0.8154.113, nginx 1.30.9, liaison à 10 Mbit/s et 50 ms d'aller-retour, 9 passages à cache vide. 402 632 octets de JavaScript, 1 800 modules ; temps du début de la navigation à l'exécution du dernier script (`defer`).

Témoins : conformes (protocole de chaque réponse, 1 800 modules exécutés, nombre de fichiers).

## Temps médian (ms), minimum et maximum entre parenthèses

| Liaison | 1 fichier | 6 fichiers | 25 fichiers | 100 fichiers | 300 fichiers |
|---|---|---|---|---|---|
| HTTP/1.1 | 368 (299 à 386) | 457 (429 à 491) | 594 (519 à 710) | 1 304 (1 267 à 1 462) | 3 261 (2 958 à 3 613) |
| HTTP/2 | 305 (303 à 327) | 305 (303 à 335) | 323 (321 à 333) | 424 (417 à 440) | 510 (458 à 608) |
| HTTP/3 | 341 (330 à 366) | 345 (337 à 356) | 361 (341 à 373) | 387 (375 à 399) | 571 (558 à 597) |
| HTTP/2, 1 % de pertes | 325 (301 à 381) | 311 (302 à 359) | 334 (323 à 635) | 422 (373 à 435) | 571 (456 à 668) |
| HTTP/3, 1 % de pertes | 362 (335 à 456) | 385 (339 à 1 210) | 405 (349 à 1 053) | 404 (378 à 643) | 710 (568 à 1 258) |

## Poids (octets)

| | 1 fichier | 6 fichiers | 25 fichiers | 100 fichiers | 300 fichiers |
|---|---|---|---|---|---|
| Total compressé (`gzip -6`) | 93 164 | 94 813 | 98 838 | 110 183 | 136 983 |
| Retéléchargé si un module change | 93 164 | 15 802 | 3 954 | 1 102 | 457 |
