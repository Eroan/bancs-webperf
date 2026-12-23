# Résultats : fabriquer les tailles d'une photo dans WordPress, avec GD ou Imagick

Série du 2026-12-23, WordPress 7.2, PHP 8.4.29, GD bundled (2.1.0 compatible), ImageMagick 7.1.1-43 Q16 aarch64 22550, deux cœurs, 3 passages par cas, un processus PHP neuf à chaque fois. Sept images produites (six tailles et l'original réduit à 2 560 px), réglages d'usine de WordPress, `memory_limit` porté à 256 Mo par WordPress.

Témoins : conformes (sept images, format demandé).

## Photo de 24 mégapixels (6 000 × 4 000)

Fichier d'origine : 8 558 593 octets.

| Sortie | Bibliothèque | Durée (s) | Mémoire comptée par PHP (Mo) | Mémoire réelle ajoutée au processus (Mo) | Poids des sept images (Ko) |
|---|---|---|---|---|---|
| JPEG | GD | 1,2 | 162 | 126 | 2 462 |
| JPEG | Imagick | 2,4 | 44 | 466 | 2 730 |
| WebP | GD | 1,9 | 173 | 154 | 2 492 |
| WebP | Imagick | 3,0 | 44 | 481 | 2 192 |
| AVIF | GD | 3,1 | 162 | 210 | 2 931 |
| AVIF | Imagick | 4,1 | 44 | 490 | 2 574 |
| JPEG | Imagick, borné à 128 Mo | 27,7 | 44 | 183 | 2 730 |

## Photo de 48 mégapixels (8 000 × 6 000)

Fichier d'origine : 17 171 851 octets.

| Sortie | Bibliothèque | Durée (s) | Mémoire comptée par PHP (Mo) | Mémoire réelle ajoutée au processus (Mo) | Poids des sept images (Ko) |
|---|---|---|---|---|---|
| JPEG | GD | échec : Allowed memory size of 268435456 bytes exhausted | | | |
| JPEG | Imagick | 5,7 | 52 | 987 | 3 244 |
| JPEG | Imagick, borné à 128 Mo | 97,2 | 52 | 178 | 3 244 |
