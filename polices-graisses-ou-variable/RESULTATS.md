# Résultats : fichiers par graisse ou police variable

Médianes de 9 visites par cas et par réseau. chrome 159.0.8154.113 nginx version: nginx/1.30.9

Poids : une graisse 13,7 à 14,3 Ko, variable 200-800 24,8 Ko (soit 1,76 graisses), variable réduit à 400-700 23,3 Ko. 218 caractères.

## Réseau lent (1,6 Mbit/s, 150 ms)

| Graisses employées | Forme | Polices (Ko) | Premier affichage (ms) | Dernier fichier de police reçu (ms) | LCP (ms) |
|---|---|---|---|---|---|
| 1 | fichiers par graisse | 14,2 | 920 | 904 | 1 468 |
| 1 | variable | 24,8 | 956 | 969 | 1 524 |
| 2 | fichiers par graisse | 28,4 | 916 | 1 527 | 1 468 |
| 2 | fichiers par graisse, tous préchargés | 28,4 | 936 | 994 | 1 536 |
| 2 | variable | 24,8 | 944 | 962 | 1 524 |
| 2 | variable réduit 400-700 | 23,3 | 956 | 953 | 1 520 |
| 3 | fichiers par graisse | 42,5 | 860 | 1 583 | 1 452 |
| 3 | fichiers par graisse, tous préchargés | 42,5 | 956 | 1 073 | 1 620 |
| 3 | variable | 24,8 | 876 | 966 | 1 516 |
| 4 | fichiers par graisse | 56,7 | 920 | 1 683 | 1 484 |
| 4 | fichiers par graisse, tous préchargés | 56,7 | 948 | 1 144 | 1 684 |
| 4 | variable | 24,8 | 964 | 972 | 1 532 |
| 4 | variable réduit 400-700 | 23,3 | 960 | 952 | 1 520 |
| 6 | fichiers par graisse | 84,5 | 936 | 1 838 | 1 480 |
| 6 | variable | 24,8 | 952 | 970 | 1 524 |

## Réseau rapide (9 Mbit/s, 60 ms)

| Graisses employées | Forme | Polices (Ko) | Premier affichage (ms) | Dernier fichier de police reçu (ms) | LCP (ms) |
|---|---|---|---|---|---|
| 1 | fichiers par graisse | 14,2 | 380 | 353 | 516 |
| 1 | variable | 24,8 | 380 | 362 | 512 |
| 2 | fichiers par graisse | 28,4 | 372 | 503 | 508 |
| 2 | fichiers par graisse, tous préchargés | 28,4 | 380 | 358 | 492 |
| 2 | variable | 24,8 | 388 | 365 | 516 |
| 2 | variable réduit 400-700 | 23,3 | 376 | 354 | 492 |
| 3 | fichiers par graisse | 42,5 | 376 | 529 | 508 |
| 3 | fichiers par graisse, tous préchargés | 42,5 | 448 | 418 | 544 |
| 3 | variable | 24,8 | 384 | 359 | 516 |
| 4 | fichiers par graisse | 56,7 | 376 | 538 | 512 |
| 4 | fichiers par graisse, tous préchargés | 56,7 | 448 | 435 | 556 |
| 4 | variable | 24,8 | 388 | 366 | 520 |
| 4 | variable réduit 400-700 | 23,3 | 376 | 352 | 504 |
| 6 | fichiers par graisse | 84,5 | 376 | 566 | 508 |
| 6 | variable | 24,8 | 380 | 353 | 508 |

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
