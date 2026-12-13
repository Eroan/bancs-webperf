# Résultats : signalement d'un XHR synchrone et lecture de Resource Timing

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Chrome 159.0.8154.58 par Playwright 1.65.0.

Témoins : conformes. Chaque relevé est identique d'un passage à l'autre.

## Problèmes rapportés par le navigateur (`Audits.issueAdded`, panneau Problèmes de DevTools)

- `DeprecationIssue` : `XMLHttpRequestSynchronousInNonWorkerOutsideBeforeUnload`

## Messages de console

- Failed to load resource: net::ERR_UNSAFE_PORT
- Failed to load resource: the server responded with a status of 404 (Not Found)

Aucun message de console ne mentionne le XHR synchrone.

## Resource Timing (entrées `fetch` et `xmlhttprequest`)

| URL | Type | `responseStatus` | Plus d'une seconde |
|---|---|---|---|
| `/api/absente` | fetch | 404 | non |
| `/api/lente?ms=1200` | fetch | 200 | oui |
| `/api/lente?ms=2000` | fetch | 0 | non |
| `/api/lente?ms=300` | xmlhttprequest | 200 | non |
| `/api/repetee` | fetch | 200 | non |
| `/api/repetee` | fetch | 200 | non |
| `/api/repetee` | fetch | 200 | non |
| `http://127.0.0.1:9/ferme` | fetch | 0 | non |

- GET répétés trois fois ou plus (extrait de console de la fiche) : /api/repetee × 3.
- Fetch d'une réponse `no-store` dont le corps n'est jamais lu (`/api/non-lue`) : absent de Resource Timing.
- Long Animation Frames, `pauseDuration` : non nul dans un script de la trame.
