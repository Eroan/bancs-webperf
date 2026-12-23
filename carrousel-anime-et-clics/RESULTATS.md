# Résultats : un carrousel qui bouge ralentit-il les clics ailleurs ?

Fichier produit par `synthese.py`. chrome 159.0.8154.113.

## Témoins

- 70 pages, 5 par case ; clics relevés : 1400 sur 1400 ; le carrousel bouge là où il doit, et là seulement : oui.

## Processeur ralenti 4 fois

| Carrousel | Fil principal occupé (% du temps) | dont script | dont style | dont mise en page | Clic, médiane (ms) | 98e centile | plus long |
|---|---|---|---|---|---|---|---|
| aucun carrousel | 0,2 | 0,0 | 0,0 | 0,0 | 24 | 24 | 24 |
| carrousel immobile | 0,2 | 0,0 | 0,0 | 0,0 | 24 | 24 | 24 |
| animation CSS de `transform` | 0,2 | 0,0 | 0,0 | 0,0 | 32 | 32 | 32 |
| animation CSS de `left` | 13,7 | 0,0 | 0,3 | 0,2 | 32 | 32 | 32 |
| JavaScript, `transform` à chaque image | 12,3 | 0,2 | 0,3 | 0,0 | 32 | 48 | 48 |
| JavaScript, `left` à chaque image | 14,9 | 0,1 | 0,2 | 0,3 | 32 | 32 | 32 |
| JavaScript, `left`, largeurs relues et écrites à chaque image | 14,7 | 0,3 | 0,2 | 0,3 | 32 | 32 | 32 |

## Processeur ralenti 10 fois

| Carrousel | Fil principal occupé (% du temps) | dont script | dont style | dont mise en page | Clic, médiane (ms) | 98e centile | plus long |
|---|---|---|---|---|---|---|---|
| aucun carrousel | 0,5 | 0,0 | 0,0 | 0,0 | 32 | 32 | 48 |
| carrousel immobile | 0,6 | 0,0 | 0,0 | 0,0 | 32 | 40 | 48 |
| animation CSS de `transform` | 0,5 | 0,0 | 0,0 | 0,0 | 40 | 48 | 48 |
| animation CSS de `left` | 32,0 | 0,0 | 0,3 | 0,3 | 32 | 40 | 40 |
| JavaScript, `transform` à chaque image | 34,9 | 0,3 | 0,5 | 0,0 | 32 | 40 | 40 |
| JavaScript, `left` à chaque image | 36,4 | 0,2 | 0,3 | 0,6 | 32 | 48 | 48 |
| JavaScript, `left`, largeurs relues et écrites à chaque image | 34,2 | 0,3 | 0,2 | 0,5 | 32 | 48 | 56 |

Clic : durée Event Timing (pas de 8 ms) d’un bouton qui travaille 4 ms puis ouvre un menu au-dessus du carrousel. Occupation relevée pendant 1,5 s sans clic.
