# Résultats : plusieurs `@font-face` à source `local()` sous un même nom

Série : `serie-2027-01-02T00-11.json`. chrome 159.0.8154.113, firefox 159.0, webkit 27.2. Protocole et attendus : `PROTOCOLE.md`.

| Cas | chrome | firefox | webkit |
|---|---|---|---|
| android | conforme (1011.8 px pour 1011.8) | conforme (1011.7 px pour 1011.7) | conforme (1011.8 px pour 1011.8) |
| aucune | conforme (1344.2 px pour 1344.2) | conforme (1344.0 px pour 1344.0) | conforme (1344.2 px pour 1344.2) |
| double | conforme (1211.4 px pour 1211.4) | conforme (1211.5 px pour 1211.5) | conforme (1211.4 px pour 1211.4) |
| inverse | conforme (1011.8 px pour 1011.8) | conforme (1011.7 px pour 1011.7) | conforme (1011.8 px pour 1011.8) |
| simple | conforme (1211.4 px pour 1211.4) | conforme (1211.5 px pour 1211.5) | conforme (1211.4 px pour 1211.4) |
| gras | conforme (1291.1 px pour 1291.1) | conforme (1291.1 px pour 1291.2) | conforme (1291.1 px pour 1291.1) |
| graisse600 | conforme (1291.1 px pour 1291.1) | conforme (1291.1 px pour 1291.2) | conforme (1291.1 px pour 1291.1) |
| graisse500 | conforme (1211.4 px pour 1211.4) | conforme (1211.5 px pour 1211.5) | conforme (1211.4 px pour 1211.4) |

Écarts à l'attendu : 0 sur 24.
