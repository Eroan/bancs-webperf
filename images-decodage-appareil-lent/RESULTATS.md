# Résultats : décoder une photo sur un appareil lent, JPEG, WebP, AVIF et JPEG XL

Chrome 159.0.8154.113 ; Chrome, cœurs économes 159.0.8154.113 ; Firefox 159.0 ; avifenc 1.4.2 (dav1d [dec]:1.5.5, aom [enc/dec]:3.15.3) ; WebKit 27.2 ; chrome 159.0.8154.113 ; cjxl v0.12.0 0.12.0 [_NEON_BF16_,NEON] {AppleClang 21.0.0.21000334} ; cwebp 1.6.0 ; libjpeg-turbo version 3.2.1 (build 20261026)

## Décodage seul, image de 1 536 × 1 024

Médianes de 40 passages, fichier déjà en mémoire, note SSIMULACRA2 visée : 70.

| Format | Poids (Ko) | Note | Chrome (ms) | Chrome, cœurs économes (ms) | Firefox (ms) | WebKit (ms) |
|---|---|---|---|---|---|---|
| JPEG | 214 | 69,7 | 4,5 | 14,9 | 3,0 | 5,0 |
| JPEG progressif | 210 | 69,7 | 8,7 | 23,7 | 7,0 | 10,0 |
| WebP | 189 | 69,6 | 11,6 | 27,4 | 10,0 | 12,0 |
| AVIF, 8 bits | 138 | 69,6 | 8,7 | 23,8 | 6,0 | 9,0 |
| AVIF, 10 bits | 138 | 70,2 | 9,2 | 25,8 | 6,0 | 9,0 |
| JPEG XL | 168 | 70,3 | 10,8 | 39,2 | 9,0 | 13,0 |

## Ce que le décodage reprend sur le téléchargement, cœurs économes

| Format | Octets épargnés face au JPEG (Ko) | Décodage en plus (ms) | Débit au-delà duquel le JPEG arrive avant (Mbit/s) |
|---|---|---|---|
| WebP | 24 | 12,5 | 16 |
| AVIF, 8 bits | 76 | 8,8 | 69 |
| JPEG XL | 46 | 24,3 | 15 |

## Pages, Chrome sur les cœurs rapides

Médianes de 9 visites.

| Page | Format | Images (Ko) | LCP, 9 Mbit/s (ms) | reçue à | LCP, 50 Mbit/s (ms) | reçue à | `load`, 9 Mbit/s (ms) | `load`, 50 Mbit/s (ms) |
|---|---|---|---|---|---|---|---|---|
| une photo | JPEG | 214 | 588 | 576 | 228 | 213 | 576 | 213 |
| une photo | WebP | 189 | 584 | 559 | 236 | 217 | 559 | 217 |
| une photo | AVIF | 138 | 532 | 508 | 212 | 185 | 508 | 185 |
| une photo | JPEG XL | 168 | 564 | 533 | 216 | 197 | 533 | 197 |
| 24 photos | JPEG | 1 365 | 448 | 443 | 176 | 167 | 1 660 | 433 |
| 24 photos | WebP | 1 144 | 436 | 423 | 176 | 162 | 1 439 | 404 |
| 24 photos | AVIF | 924 | 432 | 419 | 172 | 156 | 1 242 | 337 |
| 24 photos | JPEG XL | 1 042 | 428 | 416 | 172 | 159 | 1 341 | 354 |
