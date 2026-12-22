# Résultats : découper un traitement de 600 ms (300 éléments de 2 ms)

Série du 2026-12-22, 6 passages par cas ; chrome 159.0.8154.113, firefox 159.0, webkit 27.2. `scheduler.yield` natif : chrome oui, firefox oui, webkit non (repli setTimeout). Médiane [min, max] en ms.

| Moteur | Découpage | Attente du clic | Durée totale | Tâches de plus de 50 ms |
|---|---|---|---|---|
| chrome | bloquant | 449 [448, 453] | 600 [600, 600] | 1 [1, 1] |
| chrome | chaque-yield | 2 [2, 2] | 601 [601, 601] | 0 [0, 0] |
| chrome | chaque-minuteur | 1 [0, 3] | 2014 [2010, 2023] | 0 [0, 0] |
| chrome | budget-50 | 48 [48, 48] | 601 [601, 601] | 8 [7, 10] |
| chrome | budget-16 | 8 [8, 10] | 601 [601, 601] | 0 [0, 0] |
| firefox | bloquant | 0 [0, 1] | 600 [600, 600] | non exposé |
| firefox | chaque-yield | 8 [8, 10] | 602 [602, 605] | non exposé |
| firefox | chaque-minuteur | 2 [2, 3] | 1674 [1646, 1742] | non exposé |
| firefox | budget-50 | 50 [49, 50] | 603 [602, 604] | non exposé |
| firefox | budget-16 | 16 [16, 16] | 603 [602, 605] | non exposé |
| webkit | bloquant | 448 [447, 451] | 600 [600, 600] | non exposé |
| webkit | chaque-yield | 1 [1, 3] | 2348 [2347, 2351] | non exposé |
| webkit | chaque-minuteur | 1 [1, 2] | 2348 [2348, 2352] | non exposé |
| webkit | budget-50 | 148 [147, 150] | 624 [621, 625] | non exposé |
| webkit | budget-16 | 9 [7, 10] | 785 [776, 798] | non exposé |

OK : un clic et un seul reçu dans chaque passage ; OK : 90 mesures sur 90.
