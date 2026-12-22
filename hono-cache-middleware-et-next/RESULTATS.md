# Résultats : middleware de cache Hono et appel à `next()`

Hono 5.0.5, Node 26.13.0, origine simulée à 300 ms, 2026-12-22.

| Middleware | Copie en cache | Appels à l'origine | Réponse retenue par l'origine | Corps rendu | `x-cache` | Statut |
|---|---|---|---|---|---|---|
| pose `c.res`, puis `await next()` | absent (témoin) | 1 | oui | origine 1 | absent | 200 |
| pose `c.res`, puis `await next()` | succès | 1 | oui | copie en cache | HIT | 200 |
| pose `c.res`, puis `return` sans `next()` | absent (témoin) | 1 | oui | origine 1 | absent | 200 |
| pose `c.res`, puis `return` sans `next()` | succès | 0 | non | copie en cache | HIT | 200 |
| rend la `Response` | absent (témoin) | 1 | oui | origine 1 | absent | 200 |
| rend la `Response` | succès | 0 | non | copie en cache | HIT | 200 |
