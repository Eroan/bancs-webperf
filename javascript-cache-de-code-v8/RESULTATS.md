# Résultats : cache de code de V8 et indices de compilation

Série du 2026-12-23, Chrome 159.0.8154.113, processeur ralenti 4 fois, 3 passages. Paquet : jQuery, Swiper, Chart.js et GSAP minifiés, 522 930 octets.

Témoins : conformes.

## Quatre visites de suite

| Cas | Visite | Évaluation sur le fil principal (ms) | dont compilation (ms) | Code compilé en cache |
|---|---|---|---|---|
| fichier, adresse stable | 1 | 64,0 (61,2 à 64,4) | 0,1 | aucun |
| fichier, adresse stable | 2 | 61,4 (55,3 à 62,1) | 0,5 | produit (360 Ko, 3 sur 3) |
| fichier, adresse stable | 3 | 14,0 (11,8 à 19,7) | 0,1 | lu (360 Ko, 3 sur 3) |
| fichier, adresse stable | 4 | 16,3 (13,3 à 17,7) | 0,1 | lu (360 Ko, 3 sur 3) |
| fichier, `?v=` changé à chaque visite | 1 | 58,7 (57,1 à 181,6) | 0,1 | aucun |
| fichier, `?v=` changé à chaque visite | 2 | 59,3 (55,4 à 64,0) | 0,0 | aucun |
| fichier, `?v=` changé à chaque visite | 3 | 61,5 (54,2 à 62,0) | 0,7 | aucun |
| fichier, `?v=` changé à chaque visite | 4 | 60,3 (52,9 à 63,6) | 0,0 | aucun |
| même code en ligne dans le HTML | 1 | 86,8 (82,2 à 92,8) | 27,2 | aucun |
| même code en ligne dans le HTML | 2 | 87,0 (79,9 à 97,3) | 27,9 | aucun |
| même code en ligne dans le HTML | 3 | 84,3 (74,5 à 92,3) | 25,5 | aucun |
| même code en ligne dans le HTML | 4 | 83,9 (73,8 à 94,1) | 27,4 | aucun |
| fichier mis en cache par un Service Worker à l'installation | 1 | 55,2 (44,8 à 59,6) | 0,1 | lu (1 163 Ko, complet, 3 sur 3) |
| fichier mis en cache par un Service Worker à l'installation | 2 | 51,4 (47,3 à 55,4) | 0,0 | lu (1 163 Ko, complet, 3 sur 3) |
| fichier mis en cache par un Service Worker à l'installation | 3 | 49,3 (48,6 à 54,9) | 0,0 | lu (1 163 Ko, complet, 3 sur 3) |
| fichier mis en cache par un Service Worker à l'installation | 4 | 48,9 (45,8 à 54,9) | 0,0 | lu (1 163 Ko, complet, 3 sur 3) |
| fichier mis en cache par le Service Worker à la première demande | 1 | 57,5 (57,3 à 64,5) | 0,1 | aucun |
| fichier mis en cache par le Service Worker à la première demande | 2 | 76,4 (61,1 à 77,4) | 0,1 | produit (353 Ko, 3 sur 3) |
| fichier mis en cache par le Service Worker à la première demande | 3 | 15,7 (15,5 à 18,6) | 0,4 | lu (353 Ko, 3 sur 3) |
| fichier mis en cache par le Service Worker à la première demande | 4 | 14,3 (13,9 à 16,3) | 0,0 | lu (353 Ko, 3 sur 3) |
| fichier de 73 octets | 1 | 0,4 (0,1 à 0,8) | 0,0 | aucun |
| fichier de 73 octets | 2 | 0,1 (0,1 à 0,7) | 0,0 | aucun |
| fichier de 73 octets | 3 | 0,3 (0,1 à 0,9) | 0,0 | aucun |
| fichier de 73 octets | 4 | 0,8 (0,1 à 1,9) | 0,0 | aucun |

## Commentaire `//# allFunctionsCalledOnLoad`, première visite, 1 500 fonctions (537 709 octets)

| Fonctions appelées au chargement | Commentaire | Évaluation, fil principal (ms) | Compilation en arrière-plan (ms) |
|---|---|---|---|
| toutes | non | 56,5 (56,4 à 59,2) | 16,3 (15,4 à 46,7) |
| toutes | oui | 6,5 (6,1 à 7,3) | 69,9 (61,0 à 72,3) |
| aucune | non | 1,0 (0,8 à 1,3) | 15,2 (14,7 à 15,5) |
| aucune | oui | 2,8 (2,4 à 2,9) | 83,4 (63,2 à 115,9) |
