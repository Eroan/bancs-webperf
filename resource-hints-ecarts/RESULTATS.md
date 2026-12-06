# Résultats : écarts de resource hints, requêtes, avertissements et extrait de contrôle

Série `serie-2026-12-06T15-56.json`, 2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 5 passages, navigateur et profil neufs à chaque passage, réponses en `no-store` (charge au départ : inactivité médiane 73.9 %). Origine A `http://127.0.0.1:<port A>` (page), origine B `http://localhost:<port B>` (polices, CORS `*`). Protocole : `PROTOCOLE.md`.

## Témoins

- OK : page servie une fois par passage
- OK : témoins demandés une seule fois (feuille de style, police avec crossorigin)
- OK : extrait exécuté sans exception

## Requêtes reçues par le serveur

| Ressource | Montage | Attendu | Observé (valeurs distinctes) | Conforme |
|---|---|---|---|---|
| `A/r/sans-as.js` | `preload` sans `as` (ressource non utilisée par la page) | 0 | 0 | 5/5 |
| `B/r/police.woff2` | police : `preload as=font` sans `crossorigin` + `@font-face` | 2 | 2 | 5/5 |
| `B/r/police-ok.woff2` | police : `preload as=font crossorigin` + `@font-face` (témoin) | 1 | 1 | 5/5 |
| `A/r/module.js` | module : `preload as=script` + `<script type=module>` | 2 | 2 | 5/5 |
| `A/r/async.js` | `preload as=script` + `<script async>` | 1 | 1 | 5/5 |
| `A/r/inutile.png` | `preload as=image` jamais utilisé | 1 | 1 | 5/5 |
| `A/r/ok.css` | `preload as=style` + feuille de style (témoin) | 1 | 1 | 5/5 |

## Avertissements de la console

| Avertissement | Passages où il paraît |
|---|---|
| « <link rel=preload> must have a valid `as` value » | 5/5 |
| police sans `crossorigin` : « credentials mode does not match » | 5/5 |
| module préchargé par `preload` : « credentials mode does not match » | 5/5 |
| image inutile : « preloaded using link preload but not used within a few seconds » | 5/5 |
| police sans `crossorigin` : même avertissement « not used » | 5/5 |
| module préchargé par `preload` : même avertissement « not used » | 5/5 |
| police avec `crossorigin` (témoin) : avertissement « not used » | 0/5 |
| feuille de style (témoin) : avertissement « not used » | 0/5 |

## Extrait de contrôle de la fiche (`extrait.js`), 6 s après `load`

| Clé | Attendu | Conforme |
|---|---|---|
| `preloadSansAs` | `["http://127.0.0.1:<port A>/r/sans-as.js"]` | 5/5 |
| `sansCrossorigin` | `["http://localhost:<port B>/", "http://localhost:<port B>/r/police.woff2"]` | 5/5 |
| `nbPreconnect` | `1` | 5/5 |
| `scriptsPrecharges` | `["module, modulepreload attendu : http://127.0.0.1:<port A>/r/module.js", "async ou defer : http://127.0.0.1:<port A>/r/async.js"]` | 5/5 |
| `indicesInutiles` | `["http://inutile.test/"]` | 5/5 |

Sortie de l'extrait au premier passage :

```json
{
 "preloadSansAs": [
  "http://127.0.0.1:<port A>/r/sans-as.js"
 ],
 "sansCrossorigin": [
  "http://localhost:<port B>/",
  "http://localhost:<port B>/r/police.woff2"
 ],
 "nbPreconnect": 1,
 "scriptsPrecharges": [
  "module, modulepreload attendu : http://127.0.0.1:<port A>/r/module.js",
  "async ou defer : http://127.0.0.1:<port A>/r/async.js"
 ],
 "indicesInutiles": [
  "http://inutile.test/"
 ]
}
```
