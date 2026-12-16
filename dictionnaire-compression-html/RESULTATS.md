# Résultats : dictionnaire de compression pour le HTML d'un site WordPress

Produit par `synthese.py` ; protocole et attendus dans `PROTOCOLE.md`.

Compression : zlib de Node 26.13.0 (Brotli 1.2.1, Zstandard 1.5.7).

## Corpus

| Site | Pages de test | Taille médiane brute | Captures de l'accueil (date réelle) |
|---|---|---|---|
| wpmarmite | 25 | 245 044 octets | accueil-1m : 20261201, accueil-6m : 20260620 |
| wporg | 25 | 175 977 octets | accueil-1m : 20261116, accueil-6m : 20260616 |

Complétude : 1200 mesures sur 1200 attendues ; aller-retour contrôlé par compresser.mjs.

## Questions 1 à 3 : octets transférés, rapportés à Brotli 5 sans dictionnaire

Médiane, sur les pages de test, du rapport (taille compressée) / (Brotli 5 sans dictionnaire) ; `dcb` et `dcz` comptent leur en-tête de 36 et 40 octets.

### wpmarmite

Brotli 5 sans dictionnaire : médiane 48 544 octets par page ; Brotli 11 sans : 88,8 % ; Zstandard 3 sans : 112,2 %.

| Dictionnaire | Taille | dcb Brotli 5 | dcb Brotli 3 | dcz Zstandard 3 | Octets gagnés par page (dcb 5, médiane) |
|---|---|---|---|---|---|
| `article` | 195 412 octets | 43,2 % | 113,4 % | 51,9 % | 28 331 |
| `commun` | 69 175 octets | 65,1 % | 113,4 % | 75,2 % | 16 977 |
| `accueil` | 222 454 octets | 56,0 % | 113,4 % | 65,7 % | 24 743 |
| `accueil-1m` | 231 593 octets | 56,7 % | 113,4 % | 66,0 % | 24 534 |
| `accueil-6m` | 226 356 octets | 59,3 % | 113,4 % | 69,8 % | 22 725 |
| `aleatoire` | 195 412 octets | 100,4 % | 113,4 % | 112,8 % | -246 |
| `soi-meme` | la page | 0,1 % | 113,4 % | 0,2 % | 48 493 |

`commun`, dcb Brotli 5 : de 58,0 % à 86,2 % selon la page.

### wporg

Brotli 5 sans dictionnaire : médiane 36 053 octets par page ; Brotli 11 sans : 87,0 % ; Zstandard 3 sans : 112,5 %.

| Dictionnaire | Taille | dcb Brotli 5 | dcb Brotli 3 | dcz Zstandard 3 | Octets gagnés par page (dcb 5, médiane) |
|---|---|---|---|---|---|
| `article` | 169 251 octets | 10,3 % | 110,0 % | 12,3 % | 32 434 |
| `commun` | 145 891 octets | 22,3 % | 110,0 % | 27,5 % | 27 999 |
| `accueil` | 166 425 octets | 22,6 % | 110,0 % | 26,7 % | 27 898 |
| `accueil-1m` | 166 504 octets | 23,0 % | 110,0 % | 27,0 % | 27 648 |
| `accueil-6m` | 147 501 octets | 49,1 % | 110,0 % | 57,9 % | 19 251 |
| `aleatoire` | 169 251 octets | 100,6 % | 110,0 % | 113,1 % | -230 |
| `soi-meme` | la page | 0,1 % | 110,0 % | 0,2 % | 36 002 |

`commun`, dcb Brotli 5 : de 17,2 % à 46,8 % selon la page.

### Effet du dictionnaire `commun` selon la qualité Brotli et le niveau Zstandard

Médiane, sur les pages de test, du rapport (avec dictionnaire, en-tête compris) / (sans dictionnaire, même niveau).

| Site | B0 | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | B11 | Z1 | Z3 | Z6 | Z9 | Z19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| wpmarmite | 100,1 % | 100,1 % | 100,1 % | 100,1 % | 100,3 % | 65,1 % | 64,8 % | 64,6 % | 64,5 % | 64,5 % | 64,6 % | 64,9 % | 78,2 % | 67,0 % | 65,4 % | 65,0 % | 64,4 % |
| wporg | 100,1 % | 100,1 % | 100,1 % | 100,1 % | 100,4 % | 22,3 % | 22,4 % | 22,4 % | 22,4 % | 22,4 % | 22,6 % | 22,4 % | 30,9 % | 24,4 % | 22,9 % | 22,5 % | 22,3 % |

Qualités Brotli sans gain du dictionnaire (rapport médian ≥ 99 % sur les deux sites) : 0, 1, 2, 3, 4.

## Question 4 : temps de compression, rapport avec / sans dictionnaire au même niveau

Fichier : `brut/durees-rep15-2026-12-16T08-53-36-398Z.tsv` ; médiane de 15 compressions par page, puis médiane des rapports par page.

| Site | Témoin br5 / br5 | dcb 5 / br 5 (`article`) | dcb 5 / br 5 (`commun`) | dcb 3 (`commun`) / br 5 | dcz 3 / zstd 3 (`commun`) |
|---|---|---|---|---|---|
| wpmarmite | 0,98 | 1,20 | 1,17 | 0,65 | 1,34 |
| wporg | 0,99 | 0,75 | 0,86 | 0,85 | 0,94 |

## Question 5 : chaîne complète dans Chrome

Fichier : `brut/navigateur-2026-12-16T08-49-06-295Z.json` ; dictionnaire `commun` de wporg, 145 891 octets (1 100 000 pour `grand-dict`).

| Cas | Version | Dictionnaire demandé | Requête du dictionnaire / fin de `load` de A (ms) | B : `Available-Dictionary` | B envoyée | `contentEncoding` | `encodedBodySize` | `decodedBodySize` | Titre de B | Échec du document |
|---|---|---|---|---|---|---|---|---|---|---|
| `temoin-br` | 159.0.8154.60 | oui | 513 / 679 | oui | br, 52503 o | br | 52503 | 257431 | B | - |
| `dcb` | 159.0.8154.60 | oui | 504 / 702 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `dcz` | 159.0.8154.60 | oui | 511 / 714 | oui | dcz, 28176 o | dcz | 28176 | 257431 | B | - |
| `en-tete-link` | 159.0.8154.60 | oui | 703 / 701 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `grand-dict` | 159.0.8154.60 | oui | 562 / 764 | oui | dcb, 24665 o | dcb | 24665 | 257431 | B | - |
| `sans-trame` | 159.0.8154.60 | oui | 509 / 737 | oui | dcb, 24522 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |
| `corps-vide` | 159.0.8154.60 | oui | 499 / 664 | oui | dcb, 0 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |
| `temoin-br` | 159.0.8154.60 | oui | 513 / 695 | oui | br, 52503 o | br | 52503 | 257431 | B | - |
| `dcb` | 159.0.8154.60 | oui | 579 / 759 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `dcz` | 159.0.8154.60 | oui | 500 / 716 | oui | dcz, 28176 o | dcz | 28176 | 257431 | B | - |
| `en-tete-link` | 159.0.8154.60 | oui | 704 / 703 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `grand-dict` | 159.0.8154.60 | oui | 596 / 769 | oui | dcb, 24665 o | dcb | 24665 | 257431 | B | - |
| `sans-trame` | 159.0.8154.60 | oui | 519 / 733 | oui | dcb, 24522 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |
| `corps-vide` | 159.0.8154.60 | oui | 529 / 731 | oui | dcb, 0 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |
| `temoin-br` | 159.0.8154.60 | oui | 502 / 695 | oui | br, 52503 o | br | 52503 | 257431 | B | - |
| `dcb` | 159.0.8154.60 | oui | 515 / 733 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `dcz` | 159.0.8154.60 | oui | 541 / 719 | oui | dcz, 28176 o | dcz | 28176 | 257431 | B | - |
| `en-tete-link` | 159.0.8154.60 | oui | 730 / 729 | oui | dcb, 24558 o | dcb | 24558 | 257431 | B | - |
| `grand-dict` | 159.0.8154.60 | oui | 571 / 754 | oui | dcb, 24665 o | dcb | 24665 | 257431 | B | - |
| `sans-trame` | 159.0.8154.60 | oui | 509 / 724 | oui | dcb, 24522 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |
| `corps-vide` | 159.0.8154.60 | oui | 512 / 708 | oui | dcb, 0 o | dcb | 0 | 0 | autre | net::ERR_UNEXPECTED_CONTENT_DICTIONARY_HEADER |

Passages : 3 ; cas au verdict identique d'un passage à l'autre (encodage, requête du dictionnaire avant ou après `load`, échec, titre) : 7 sur 7.

## Contrôles

Tous les contrôles du protocole passent.
