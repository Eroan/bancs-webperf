# Résultats : repérage des scripts anciens

Série : `serie-2026-12-22T17-51.json`.

| Moteur | Adresses à trouver | Manquées | Adresses voisines | Prises à tort | Variables globales trouvées | `ga` déclarée sans le script |
|---|---|---|---|---|---|---|
| chrome 159.0.8154.113 | 27 | aucun | 11 | aucun | `window.ga`, `window.html5`, `window.FastClick`, `window.Modernizr` | aucun |
| firefox 159.0 | 27 | aucun | 11 | aucun | `window.ga`, `window.html5`, `window.FastClick`, `window.Modernizr` | aucun |
| webkit 27.2 | 27 | aucun | 11 | aucun | `window.ga`, `window.html5`, `window.FastClick`, `window.Modernizr` | aucun |

## Ce que fait encore `analytics.js` (Universal Analytics)

Fichier réel de Google, identifiant fictif, Chrome ; les requêtes de mesure sont relevées puis coupées.

- Requêtes : `GET https://www.google-analytics.com/analytics.js`, `POST https://www.google-analytics.com/j/collect`
- Cookies déposés : `_ga`, `_gat`, `_gid`
