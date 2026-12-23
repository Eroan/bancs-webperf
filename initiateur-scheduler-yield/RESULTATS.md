# Résultats : initiateur d'une requête lancée après `scheduler.yield()`

Chrome 159.0.8154.113, 5 passages, série du 2026-12-23.

Témoins : conformes, relevés identiques d'un passage à l'autre.

## Avec `Debugger.enable`

| Chargement | Réponses venues de | appel direct | après une promesse `setTimeout` | écouteur `load` | après `yield`, premier niveau | après `yield`, `DOMContentLoaded` | après `yield`, `load` |
|---|---|---|---|---|---|---|---|
| premier chargement | réseau | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |
| rechargement du même onglet | cache mémoire | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) |
| retour par navigation, même onglet | cache mémoire | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) |
| nouvel onglet | cache disque | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |
| rechargement, cache désactivé | réseau | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |

## Sans `Debugger.enable`

| Chargement | Réponses venues de | appel direct | après une promesse `setTimeout` | écouteur `load` | après `yield`, premier niveau | après `yield`, `DOMContentLoaded` | après `yield`, `load` |
|---|---|---|---|---|---|---|---|
| premier chargement | réseau | perdue (parser, document:5) | perdue (parser, document:5) | perdue (other) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |
| rechargement du même onglet | cache mémoire | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) |
| retour par navigation, même onglet | cache mémoire | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) | attribuée (`app.js:2`) |
| nouvel onglet | cache disque | perdue (parser, document:5) | perdue (parser, document:5) | perdue (other) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |
| rechargement, cache désactivé | réseau | perdue (parser, document:5) | perdue (parser, document:5) | perdue (other) | perdue (parser, document:5) | perdue (parser, document:6) | perdue (other) |
