# Résultats : INP d'un tap pendant le chargement, protip

Série `serie-2026-12-22-20-20.json` du 2026-12-22, 3 passages par cas (5 pour l'instrument), Chrome/159.0.8154.113, processeur ralenti ×8. Charge du poste : 4.2 au départ, 4.4 à la fin.

Témoins : conformes.

## Instrument, sur une tâche connue de 400 ms lancée à 1 000 ms

| Tap | Retard d'horodatage (ms) | Attente (ms) | INP du tap (ms) |
|---|---|---|---|
| `Input.dispatchTouchEvent` à 1 100 ms | 0 à 1 | 307 à 315 | 312 à 320 |
| `Input.synthesizeTapGesture` à 1 100 ms | 398 à 410 | 14 à 16 | 32 |
| `Input.dispatchTouchEvent` à 3 000 ms | 2 à 3 | 12 à 27 | 32 à 48 |

Attente moins reste de la tâche, à 1 100 ms : 3 à 7 ms sur 5 passages.

## protip 1.4.21, 30 infobulles, page de 1 000 cartes

| Démarrage | Infobulles créées au démarrage | Durée de la tâche (ms) |
|---|---|---|
| `$.protip()` | 30 | 54 à 56 |
| `$.protip({ observer: false })` | 30 | 51 à 55 |
| `differe.js` (observateur coupé, création à la demande) | 0 | 6 à 7 |

Survol d'une infobulle : visible par défaut comme avec `differe.js` (0 créée avant le survol, 1 après).
