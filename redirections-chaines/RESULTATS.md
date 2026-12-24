# Résultats : ce que coûte une redirection

Médianes de 9 visites par cas et par réseau. chrome 159.0.8154.113 nginx version: nginx/1.30.9

## Réseau lent (1,6 Mbit/s, 150 ms)

| Cas | TTFB (ms) | Premier affichage (ms) | LCP (ms) | LCP ajouté (ms) | Redirections vues par `redirectCount` |
|---|---|---|---|---|---|
| page directe | 486 | 752 | 1 268 |  | 0 |
| une redirection, même origine | 651 | 920 | 1 436 | +168 | 1 |
| deux redirections, même origine | 816 | 1 088 | 1 604 | +336 | 2 |
| trois redirections, même origine | 979 | 1 244 | 1 756 | +488 | 3 |
| redirection par JavaScript | 652 | 921 | 1 429 | +161 | 0 |
| redirection par `meta refresh` | 663 | 919 | 1 438 | +170 | 0 |
| domaine nu vers `www`, certificat commun | 648 | 916 | 1 428 | +160 | 0 |
| domaine nu vers `www`, certificats distincts | 960 | 1 228 | 1 744 | +476 | 0 |
| HTTP vers HTTPS, même nom | 805 | 1 068 | 1 588 | +320 | 0 |
| HTTP domaine nu vers HTTPS `www`, en une fois | 787 | 1 068 | 1 576 | +308 | 0 |
| HTTP domaine nu, HTTP `www`, HTTPS `www` | 1 118 | 1 392 | 1 900 | +632 | 0 |
| HTTP domaine nu, HTTPS domaine nu, HTTPS `www` | 1 272 | 1 548 | 2 056 | +788 | 0 |
| feuille redirigée, même origine | 481 | 1 288 | 1 288 | +20 | 0 |
| feuille redirigée depuis une autre origine | 481 | 1 528 | 1 528 | +260 | 0 |
| photo redirigée, même origine | 476 | 752 | 1 436 | +168 | 0 |
| photo redirigée depuis une autre origine | 479 | 752 | 1 736 | +468 | 0 |

## Réseau rapide (9 Mbit/s, 60 ms)

| Cas | TTFB (ms) | Premier affichage (ms) | LCP (ms) | LCP ajouté (ms) | Redirections vues par `redirectCount` |
|---|---|---|---|---|---|
| page directe | 196 | 292 | 412 |  | 0 |
| une redirection, même origine | 264 | 368 | 476 | +64 | 1 |
| deux redirections, même origine | 333 | 440 | 548 | +136 | 2 |
| trois redirections, même origine | 399 | 508 | 600 | +188 | 3 |
| redirection par JavaScript | 277 | 380 | 483 | +71 | 0 |
| redirection par `meta refresh` | 277 | 379 | 494 | +82 | 0 |
| domaine nu vers `www`, certificat commun | 267 | 368 | 480 | +68 | 0 |
| domaine nu vers `www`, certificats distincts | 404 | 512 | 612 | +200 | 0 |
| HTTP vers HTTPS, même nom | 336 | 444 | 540 | +128 | 0 |
| HTTP domaine nu vers HTTPS `www`, en une fois | 338 | 440 | 544 | +132 | 0 |
| HTTP domaine nu, HTTP `www`, HTTPS `www` | 471 | 576 | 680 | +268 | 0 |
| HTTP domaine nu, HTTPS domaine nu, HTTPS `www` | 541 | 648 | 748 | +336 | 0 |
| feuille redirigée, même origine | 197 | 416 | 416 | +4 | 0 |
| feuille redirigée depuis une autre origine | 197 | 540 | 540 | +128 | 0 |
| photo redirigée, même origine | 203 | 304 | 468 | +56 | 0 |
| photo redirigée depuis une autre origine | 205 | 312 | 588 | +176 | 0 |
