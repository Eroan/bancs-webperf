# Résultats : ce que coûte une redirection

Médianes de 9 visites par cas et par réseau. chrome 159.0.8154.113 nginx version: nginx/1.30.9

## Réseau lent (1,6 Mbit/s, 150 ms)

| Cas | TTFB (ms) | Premier affichage (ms) | LCP (ms) | LCP ajouté (ms) | Redirections vues par `redirectCount` |
|---|---|---|---|---|---|
| page directe | 477 | 836 | 1 380 |  | 0 |
| une redirection, même origine | 641 | 1 000 | 1 544 | +164 | 1 |
| deux redirections, même origine | 806 | 1 172 | 1 708 | +328 | 2 |
| trois redirections, même origine | 952 | 1 320 | 1 856 | +476 | 3 |
| redirection par JavaScript | 655 | 1 023 | 1 576 | +196 | 0 |
| redirection par `meta refresh` | 657 | 1 017 | 1 559 | +179 | 0 |
| domaine nu vers `www`, certificat commun | 645 | 1 000 | 1 552 | +172 | 0 |
| domaine nu vers `www`, certificats distincts | 963 | 1 336 | 1 872 | +492 | 0 |
| HTTP vers HTTPS, même nom | 786 | 1 148 | 1 692 | +312 | 0 |
| HTTP domaine nu vers HTTPS `www`, en une fois | 787 | 1 164 | 1 696 | +316 | 0 |
| HTTP domaine nu, HTTP `www`, HTTPS `www` | 1 103 | 1 464 | 2 008 | +628 | 0 |
| HTTP domaine nu, HTTPS domaine nu, HTTPS `www` | 1 284 | 1 648 | 2 192 | +812 | 0 |
| feuille redirigée, même origine | 475 | 1 392 | 1 392 | +12 | 0 |
| feuille redirigée depuis une autre origine | 476 | 1 536 | 1 536 | +156 | 0 |
| photo redirigée, même origine | 474 | 756 | 1 460 | +80 | 0 |
| photo redirigée depuis une autre origine | 475 | 760 | 1 760 | +380 | 0 |

## Réseau rapide (9 Mbit/s, 60 ms)

| Cas | TTFB (ms) | Premier affichage (ms) | LCP (ms) | LCP ajouté (ms) | Redirections vues par `redirectCount` |
|---|---|---|---|---|---|
| page directe | 193 | 336 | 472 |  | 0 |
| une redirection, même origine | 258 | 408 | 544 | +72 | 1 |
| deux redirections, même origine | 330 | 476 | 624 | +152 | 2 |
| trois redirections, même origine | 387 | 548 | 684 | +212 | 3 |
| redirection par JavaScript | 268 | 420 | 559 | +87 | 0 |
| redirection par `meta refresh` | 272 | 431 | 556 | +84 | 0 |
| domaine nu vers `www`, certificat commun | 261 | 408 | 548 | +76 | 0 |
| domaine nu vers `www`, certificats distincts | 389 | 540 | 676 | +204 | 0 |
| HTTP vers HTTPS, même nom | 322 | 468 | 604 | +132 | 0 |
| HTTP domaine nu vers HTTPS `www`, en une fois | 327 | 468 | 608 | +136 | 0 |
| HTTP domaine nu, HTTP `www`, HTTPS `www` | 461 | 604 | 752 | +280 | 0 |
| HTTP domaine nu, HTTPS domaine nu, HTTPS `www` | 517 | 664 | 800 | +328 | 0 |
| feuille redirigée, même origine | 194 | 484 | 484 | +12 | 0 |
| feuille redirigée depuis une autre origine | 193 | 516 | 516 | +44 | 0 |
| photo redirigée, même origine | 197 | 344 | 548 | +76 | 0 |
| photo redirigée depuis une autre origine | 194 | 340 | 616 | +144 | 0 |
