# Résultats : fichiers par graisse ou police variable

Médianes de 9 visites par cas et par réseau. chrome 159.0.8154.113 nginx version: nginx/1.30.9

Poids : une graisse 13,7 à 14,3 Ko, variable 200-800 24,8 Ko (soit 1,76 graisses), variable réduit à 400-700 23,3 Ko. 218 caractères.

## Réseau lent (1,6 Mbit/s, 150 ms)

| Graisses employées | Forme | Polices (Ko) | Premier affichage (ms) | Dernier fichier de police reçu (ms) | LCP (ms) |
|---|---|---|---|---|---|
| 1 | fichiers par graisse | 14,2 | 820 | 799 | 1 332 |
| 1 | variable | 24,8 | 848 | 849 | 1 384 |
| 2 | fichiers par graisse | 28,4 | 824 | 1 404 | 1 328 |
| 2 | fichiers par graisse, tous préchargés | 28,4 | 856 | 874 | 1 408 |
| 2 | variable | 24,8 | 852 | 854 | 1 384 |
| 2 | variable réduit 400-700 | 23,3 | 852 | 850 | 1 384 |
| 3 | fichiers par graisse | 42,6 | 820 | 1 471 | 1 336 |
| 3 | fichiers par graisse, tous préchargés | 42,6 | 852 | 945 | 1 484 |
| 3 | variable | 24,8 | 852 | 853 | 1 384 |
| 4 | fichiers par graisse | 56,7 | 824 | 1 541 | 1 340 |
| 4 | fichiers par graisse, tous préchargés | 56,7 | 848 | 1 017 | 1 552 |
| 4 | variable | 24,8 | 856 | 856 | 1 388 |
| 4 | variable réduit 400-700 | 23,3 | 852 | 842 | 1 380 |
| 6 | fichiers par graisse | 84,5 | 832 | 1 688 | 1 332 |
| 6 | variable | 24,8 | 856 | 858 | 1 392 |

## Réseau rapide (9 Mbit/s, 60 ms)

| Graisses employées | Forme | Polices (Ko) | Premier affichage (ms) | Dernier fichier de police reçu (ms) | LCP (ms) |
|---|---|---|---|---|---|
| 1 | fichiers par graisse | 14,2 | 316 | 297 | 420 |
| 1 | variable | 24,8 | 316 | 304 | 432 |
| 2 | fichiers par graisse | 28,4 | 312 | 422 | 420 |
| 2 | fichiers par graisse, tous préchargés | 28,4 | 324 | 311 | 432 |
| 2 | variable | 24,8 | 328 | 307 | 436 |
| 2 | variable réduit 400-700 | 23,3 | 324 | 309 | 448 |
| 3 | fichiers par graisse | 42,6 | 316 | 441 | 428 |
| 3 | fichiers par graisse, tous préchargés | 42,6 | 340 | 326 | 452 |
| 3 | variable | 24,8 | 328 | 309 | 448 |
| 4 | fichiers par graisse | 56,7 | 312 | 476 | 424 |
| 4 | fichiers par graisse, tous préchargés | 56,7 | 348 | 335 | 480 |
| 4 | variable | 24,8 | 312 | 302 | 440 |
| 4 | variable réduit 400-700 | 23,3 | 324 | 307 | 444 |
| 6 | fichiers par graisse | 84,5 | 312 | 509 | 420 |
| 6 | variable | 24,8 | 328 | 311 | 444 |

## Douze familles de Fontsource, jeu latin (relevé du 2026-12-24)

| Famille | Une graisse (Ko, moyenne de 400 et 700) | Variable, axe entier (Ko) | Rapport | Variable plus léger à partir de |
|---|---|---|---|---|
| manrope | 14,4 | 24,5 | 1,70 | 2 graisses |
| playfair-display | 22,5 | 38,4 | 1,70 | 2 graisses |
| source-sans-3 | 15,6 | 28,9 | 1,85 | 2 graisses |
| jetbrains-mono | 21,5 | 40,4 | 1,88 | 2 graisses |
| roboto | 22,1 | 43,1 | 1,96 | 2 graisses |
| inter | 24,0 | 48,4 | 2,01 | 3 graisses |
| montserrat | 18,8 | 38,0 | 2,02 | 3 graisses |
| raleway | 22,6 | 48,3 | 2,14 | 3 graisses |
| nunito | 16,3 | 39,1 | 2,40 | 3 graisses |
| work-sans | 20,4 | 50,3 | 2,47 | 3 graisses |
| dm-sans | 14,3 | 36,9 | 2,59 | 3 graisses |
| open-sans | 18,4 | 48,3 | 2,62 | 3 graisses |

Variable plus léger que deux graisses : 5 familles sur 12 ; que trois graisses : 12 sur 12. Rapport médian : 2,02.
