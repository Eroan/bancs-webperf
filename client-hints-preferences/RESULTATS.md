# Résultats : client hints de préférence utilisateur envoyés par Chrome

Série `serie-2026-12-06T15-23.jsonl`, 2026-12-06, Google Chrome for Testing 159.0.8154.59, 5 passages (profil neuf à chaque passage). Protocole : `PROTOCOLE.md`.

## Témoins

- OK : journal non vide, User-Agent présent sur chaque requête
- OK : première requête de chaque passage sans aucun hint (profil neuf)

## Requêtes du document par passage

| Passage | Requêtes | Hints à la 1re | Hints à la 2e |
|---|---|---|---|
| 1 | 2 | 0 | 3 |
| 2 | 2 | 0 | 3 |
| 3 | 2 | 0 | 3 |
| 4 | 2 | 0 | 3 |
| 5 | 2 | 0 | 3 |

Requête relancée par `Critical-CH` (2 requêtes, la première sans hint, la seconde avec) : 5/5 passages.

## Hints reçus (dernière requête de chaque passage)

| En-tête demandé | Reçu | Valeurs brutes observées | Entre guillemets |
|---|---|---|---|
| `sec-ch-prefers-color-scheme` | 5/5 | `light` | non |
| `sec-ch-prefers-reduced-motion` | 5/5 | `no-preference` | non |
| `sec-ch-prefers-reduced-transparency` | 5/5 | `no-preference` | non |
| `sec-ch-prefers-contrast` | 0/5 | - | - |
| `sec-ch-forced-colors` | 0/5 | - | - |
| `sec-ch-prefers-reduced-data` | 0/5 | - | - |

Hints reçus : 3 sur 6 demandés.

