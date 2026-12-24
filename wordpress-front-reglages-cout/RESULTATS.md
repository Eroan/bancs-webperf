# Résultats : le coût des ajouts par défaut de WordPress sur le front

Médianes de 9 visites par cas et par réseau. WordPress 7.2, twentytwentyone 2.9, twentytwentyfive 1.6, PHP 8.4.29, chrome 159.0.8154.113, nginx version: nginx/1.30.9

## Thème classique (Twenty Twenty-One)

| Variante | HTML (Ko) | Feuilles et scripts (requêtes) | HTML, CSS et JS (Ko) | Écart (Ko) | Premier affichage, lent (ms) | Premier affichage, rapide (ms) | LCP, lent (ms) | JavaScript, processeur ÷ 4 (ms) |
|---|---|---|---|---|---|---|---|---|
| WordPress par défaut | 13,2 | 6 | 75,8 |  | 1 192 | 500 | 1 860 | 27 |
| sans emojis | 11,7 | 6 | 74,4 | -1,5 | 1 200 (+1 %) | 508 (+2 %) | 1 868 | 25 |
| sans styles globaux | 11,1 | 6 | 73,8 | -2,1 | 1 188 (-0 %) | 512 (+2 %) | 1 860 | 27 |
| sans `classic-theme-styles` | 13,1 | 6 | 75,8 | -0,0 | 1 184 (-1 %) | 500 (+0 %) | 1 856 | 27 |
| sans jQuery Migrate | 13,2 | 5 | 69,3 | -6,5 | 1 168 (-2 %) | 504 (+1 %) | 1 824 | 22 |
| sans `comment-reply` | 13,2 | 5 | 74,5 | -1,4 | 1 184 (-1 %) | 504 (+1 %) | 1 860 | 27 |
| sans flux secondaires, shortlink, RSD, generator | 13,1 | 6 | 75,7 | -0,1 | 1 196 (+0 %) | 508 (+2 %) | 1 860 | 27 |
| les six retraits ensemble | 9,4 | 4 | 64,2 | -11,7 | 1 084 (-9 %) | 444 (-11 %) | 1 728 | 20 |
| `styles_inline_size_limit` à 0 | 7,8 | 20 | 78,3 | +2,4 | 1 268 (+6 %) | 476 (-5 %) | 1 876 | 27 |
| feuille de blocs entière | 8,5 | 7 | 90,7 | +14,8 | 1 260 (+6 %) | 480 (-4 %) | 1 876 | 28 |

## Thème de blocs (Twenty Twenty-Five)

| Variante | HTML (Ko) | Feuilles et scripts (requêtes) | HTML, CSS et JS (Ko) | Écart (Ko) | Premier affichage, lent (ms) | Premier affichage, rapide (ms) | LCP, lent (ms) | JavaScript, processeur ÷ 4 (ms) |
|---|---|---|---|---|---|---|---|---|
| WordPress par défaut | 16,4 | 6 | 75,8 |  | 1 080 | 452 | 1 172 | 30 |
| sans emojis | 14,9 | 6 | 74,3 | -1,5 | 1 076 (-0 %) | 452 (+0 %) | 1 172 | 27 |
| sans jQuery Migrate | 16,4 | 5 | 69,3 | -6,5 | 1 056 (-2 %) | 428 (-5 %) | 1 156 | 26 |
| sans `comment-reply` | 16,3 | 5 | 74,4 | -1,4 | 1 084 (+0 %) | 448 (-1 %) | 1 176 | 30 |
| sans flux secondaires, shortlink, RSD, generator | 16,3 | 6 | 75,7 | -0,1 | 1 080 (+0 %) | 452 (+0 %) | 1 172 | 29 |
| `styles_inline_size_limit` à 0 | 10,7 | 37 | 80,2 | +4,4 | 1 236 (+14 %) | 500 (+11 %) | 1 324 | 30 |
| feuille de blocs entière | 11,0 | 6 | 87,3 | +11,5 | 1 160 (+7 %) | 484 (+7 %) | 1 252 | 31 |

HTML, feuilles, scripts et photo servis par le cache de nginx dans les 306 visites. Une seule réponse par visite n’en vient pas : l’avatar Gravatar du commentaire d’exemple.
