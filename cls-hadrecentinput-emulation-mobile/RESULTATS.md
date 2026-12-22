# Résultats : `hadRecentInput` sans aucun geste sous émulation mobile

Série du 2026-12-22, Chrome 159.0.8154.113 sans affichage, 120 chargements, un décalage provoqué par script dans chacun, aucune interaction.

| Contexte | Page | Délai visé (ms) | Écart réel au FCP (ms) | Décalages marqués `hadRecentInput` | Somme brute (médiane) | Somme filtrée (médiane) |
|---|---|---|---|---|---|---|
| isMobile + hasTouch | page ordinaire | 100 | 101 à 101 | 5 sur 5 | 0.31 | 0 |
| isMobile + hasTouch | page ordinaire | 300 | 301 à 302 | 5 sur 5 | 0.31 | 0 |
| isMobile + hasTouch | page ordinaire | 450 | 451 à 452 | 5 sur 5 | 0.31 | 0 |
| isMobile + hasTouch | page ordinaire | 700 | 700 à 702 | 0 sur 5 | 0.31 | 0.31 |
| isMobile + hasTouch | page ordinaire | 1300 | 1301 à 1302 | 0 sur 5 | 0.31 | 0.31 |
| isMobile + hasTouch | débordement à FCP + 2 000 ms | 200 | 2201 à 2203 | 5 sur 5 | 0.31 | 0 |
| isMobile + hasTouch | débordement à FCP + 2 000 ms | 900 | 2900 à 2902 | 0 sur 5 | 0.31 | 0.31 |
| isMobile + hasTouch | débordement, minimum-scale=1 | 200 | 2200 à 2202 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | page ordinaire | 100 | 100 à 101 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | page ordinaire | 300 | 301 à 302 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | page ordinaire | 450 | 451 à 452 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | page ordinaire | 700 | 701 à 702 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | page ordinaire | 1300 | 1301 à 1302 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | débordement à FCP + 2 000 ms | 200 | 2201 à 2202 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | débordement à FCP + 2 000 ms | 900 | 2901 à 2904 | 0 sur 5 | 0.31 | 0.31 |
| sans isMobile | débordement, minimum-scale=1 | 200 | 2201 à 2202 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | page ordinaire | 100 | 100 à 101 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | page ordinaire | 300 | 301 à 301 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | page ordinaire | 450 | 451 à 452 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | page ordinaire | 700 | 701 à 702 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | page ordinaire | 1300 | 1301 à 1302 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | débordement à FCP + 2 000 ms | 200 | 2202 à 2203 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | débordement à FCP + 2 000 ms | 900 | 2901 à 2902 | 0 sur 5 | 0.31 | 0.31 |
| hasTouch seul | débordement, minimum-scale=1 | 200 | 2201 à 2203 | 0 sur 5 | 0.31 | 0.31 |

## Ce que rend la sonde du wiki (`summary()`)

| Contexte | Délai (ms) | `cls` | `clsTotal` | `clsBrut` | `ecartes` | `fcp` |
|---|---|---|---|---|---|---|
| isMobile + hasTouch | 300 | 0 | 0 | 0.31 | [{"value": 0.31, "t": 364, "apresFcp": 300}] | relevé |
| isMobile + hasTouch | 1300 | 0.31 | 0.31 | 0.31 | [] | relevé |
| sans isMobile | 300 | 0.31 | 0.31 | 0.31 | [] | relevé |
| sans isMobile | 1300 | 0.31 | 0.31 | 0.31 | [] | relevé |
| hasTouch seul | 300 | 0.31 | 0.31 | 0.31 | [] | relevé |
| hasTouch seul | 1300 | 0.31 | 0.31 | 0.31 | [] | relevé |
