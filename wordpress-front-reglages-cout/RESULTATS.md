# Résultats : le coût des ajouts par défaut de WordPress sur le front

Médianes de 9 visites par cas et par réseau. WordPress 7.2, twentytwentyone 2.9, twentytwentyfive 1.6, PHP 8.4.29, chrome 159.0.8154.113, nginx version: nginx/1.30.9

## Thème classique (Twenty Twenty-One)

| Variante | HTML (Ko) | Feuilles et scripts (requêtes) | HTML, CSS et JS (Ko) | Écart (Ko) | Premier affichage, lent (ms) | Premier affichage, rapide (ms) | LCP, lent (ms) | JavaScript, processeur ÷ 4 (ms) |
|---|---|---|---|---|---|---|---|---|
| WordPress par défaut | 13,2 | 6 | 75,8 |  | 1 192 | 520 | 1 860 | 31 |
| sans emojis | 11,7 | 6 | 74,4 | -1,5 | 1 204 (+1 %) | 504 (-3 %) | 1 868 | 26 |
| sans styles globaux | 11,1 | 6 | 73,8 | -2,1 | 1 200 (+1 %) | 512 (-2 %) | 1 868 | 28 |
| sans `classic-theme-styles` | 13,1 | 6 | 75,8 | -0,0 | 1 192 (+0 %) | 496 (-5 %) | 1 864 | 29 |
| sans jQuery Migrate | 13,2 | 5 | 69,3 | -6,5 | 1 188 (-0 %) | 504 (-3 %) | 1 832 | 25 |
| sans `comment-reply` | 13,2 | 5 | 74,5 | -1,4 | 1 192 (+0 %) | 500 (-4 %) | 1 860 | 30 |
| sans flux secondaires, shortlink, RSD, generator | 13,1 | 6 | 75,7 | -0,1 | 1 196 (+0 %) | 508 (-2 %) | 1 864 | 29 |
| les six retraits ensemble | 9,4 | 4 | 64,2 | -11,6 | 1 096 (-8 %) | 460 (-12 %) | 1 736 | 20 |
| `styles_inline_size_limit` à 0 | 7,8 | 20 | 78,3 | +2,4 | 1 260 (+6 %) | 492 (-5 %) | 1 868 | 29 |
| feuille de blocs entière | 8,5 | 7 | 90,7 | +14,8 | 1 272 (+7 %) | 484 (-7 %) | 1 872 | 32 |

## Thème de blocs (Twenty Twenty-Five)

| Variante | HTML (Ko) | Feuilles et scripts (requêtes) | HTML, CSS et JS (Ko) | Écart (Ko) | Premier affichage, lent (ms) | Premier affichage, rapide (ms) | LCP, lent (ms) | JavaScript, processeur ÷ 4 (ms) |
|---|---|---|---|---|---|---|---|---|
| WordPress par défaut | 16,4 | 6 | 75,8 |  | 1 088 | 452 | 1 172 | 31 |
| sans emojis | 14,9 | 6 | 74,3 | -1,5 | 1 080 (-1 %) | 444 (-2 %) | 1 172 | 29 |
| sans jQuery Migrate | 16,4 | 5 | 69,3 | -6,5 | 1 056 (-3 %) | 440 (-3 %) | 1 148 | 28 |
| sans `comment-reply` | 16,3 | 5 | 74,4 | -1,4 | 1 076 (-1 %) | 452 (+0 %) | 1 176 | 32 |
| sans flux secondaires, shortlink, RSD, generator | 16,3 | 6 | 75,7 | -0,1 | 1 080 (-1 %) | 452 (+0 %) | 1 168 | 31 |
| `styles_inline_size_limit` à 0 | 10,7 | 37 | 80,2 | +4,4 | 1 240 (+14 %) | 508 (+12 %) | 1 324 | 33 |
| feuille de blocs entière | 11,0 | 6 | 87,3 | +11,5 | 1 164 (+7 %) | 492 (+9 %) | 1 252 | 32 |

HTML, feuilles, scripts et photo servis par le cache de nginx dans les 306 visites. Une seule réponse par visite n’en vient pas : l’avatar Gravatar du commentaire d’exemple.
