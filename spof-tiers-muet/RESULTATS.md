# Résultats : ressource tierce dont le serveur ne répond jamais (point de défaillance unique côté front)

Série `serie-p3.json` du 2026-12-13, 3 passage(s), fenêtre d'observation de 100 s (170 s pour le cas de l'adresse non routable), Playwright 1.65.0 : chrome 159.0.8154.58, firefox 159.0, webkit 27.2 (Chrome stable installé, Firefox et WebKit de Playwright). Le serveur du tiers accepte la connexion et ne répond jamais. Durées : médianes, tous les cas d'un moteur tournant en parallèle.

Témoins : conformes. Chaque verdict (survenu ou non dans la fenêtre) est identique d'un passage à l'autre.

## chrome 159.0.8154.58

| Cas | Premier rendu (FCP) | `DOMContentLoaded` | `load` | Document analysé jusqu'au bout |
|---|---|---|---|---|
| temoin sans tiers | 132 ms | 40 ms | 40 ms | oui |
| script synchrone muet dans head | aucun en 100 s | aucun en 100 s | aucun en 100 s | non |
| script async blocking=render muet | aucun en 100 s | 42 ms | aucun en 100 s | oui |
| feuille de style muette | aucun en 100 s | 43 ms | aucun en 100 s | oui |
| script async muet | 124 ms | 52 ms | aucun en 100 s | oui |
| script async fetchpriority=high muet | 120 ms | 52 ms | aucun en 100 s | oui |
| script defer muet | 116 ms | aucun en 100 s | aucun en 100 s | oui |
| script module muet | 112 ms | aucun en 100 s | aucun en 100 s | oui |
| script synchrone muet en milieu de body | 108 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en fin de body | 104 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en milieu de body, quarante paragraphes avant | 104 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone dans head, requête mise en échec par le pilote | 48 ms | 44 ms | 44 ms | oui |
| script synchrone dans head, domaine résolu vers une adresse non routable (--host-resolver-rules) | 75048 ms | 75014 ms | 75014 ms | oui |

## firefox 159.0

| Cas | Premier rendu (FCP) | `DOMContentLoaded` | `load` | Document analysé jusqu'au bout |
|---|---|---|---|---|
| temoin sans tiers | 135 ms | 125 ms | 127 ms | oui |
| script synchrone muet dans head | aucun en 100 s | aucun en 100 s | aucun en 100 s | non |
| script async blocking=render muet | 21 ms | 8 ms | aucun en 100 s | oui |
| feuille de style muette | aucun en 100 s | 75 ms | aucun en 100 s | oui |
| script async muet | 29 ms | 10 ms | aucun en 100 s | oui |
| script async fetchpriority=high muet | 20 ms | 11 ms | aucun en 100 s | oui |
| script defer muet | 90 ms | aucun en 100 s | aucun en 100 s | oui |
| script module muet | 26 ms | aucun en 100 s | aucun en 100 s | oui |
| script synchrone muet en milieu de body | 27 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en fin de body | 21 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en milieu de body, quarante paragraphes avant | 30 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone dans head, requête mise en échec par le pilote | 19 ms | 13 ms | 14 ms | oui |

## webkit 27.2

| Cas | Premier rendu (FCP) | `DOMContentLoaded` | `load` | Document analysé jusqu'au bout |
|---|---|---|---|---|
| temoin sans tiers | 200 ms | 34 ms | 34 ms | oui |
| script synchrone muet dans head | aucun en 100 s | aucun en 100 s | aucun en 100 s | non |
| script async blocking=render muet | 5035 ms | 32 ms | aucun en 100 s | oui |
| feuille de style muette | aucun en 100 s | 32 ms | aucun en 100 s | oui |
| script async muet | 196 ms | 34 ms | aucun en 100 s | oui |
| script async fetchpriority=high muet | 196 ms | 31 ms | aucun en 100 s | oui |
| script defer muet | 197 ms | aucun en 100 s | aucun en 100 s | oui |
| script module muet | 192 ms | aucun en 100 s | aucun en 100 s | oui |
| script synchrone muet en milieu de body | aucun en 100 s | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en fin de body | aucun en 100 s | aucun en 100 s | aucun en 100 s | non |
| script synchrone muet en milieu de body, quarante paragraphes avant | 183 ms | aucun en 100 s | aucun en 100 s | non |
| script synchrone dans head, requête mise en échec par le pilote | 175 ms | 31 ms | 31 ms | oui |
