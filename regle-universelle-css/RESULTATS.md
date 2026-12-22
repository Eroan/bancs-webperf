# Résultats : coût des règles posées sur `*`

Série du 2026-12-22, Playwright 1.65.0 : chrome 159.0.8154.113, firefox 159.0, webkit 27.2. Page de 20000 éléments, 7 passes de 20 recalculs complets.

Témoin positif : conforme (au moins 1,5 fois la page sans règle dans chaque moteur).

Repos de la machine : chrome : ABANDON : machine jamais au repos en 60 s ; firefox : ABANDON : machine jamais au repos en 60 s ; webkit : ABANDON : machine jamais au repos en 60 s.

Médiane des passes en millisecondes, étendue entre parenthèses.

| Règles | chrome | firefox | webkit |
|---|---|---|---|
| aucune règle sur \* | 20,1 (19,5 à 20,6) | 22,0 (21,0 à 22,0) | 37,0 (37,0 à 38,0) |
| \* : margin et padding à 0 | 20,4 (19,8 à 21,3) | 22,0 (21,0 à 22,0) | 39,0 (38,0 à 39,0) |
| \*, \*::before, \*::after : box-sizing | 20,5 (20,2 à 20,7) | 22,0 (21,0 à 23,0) | 38,0 (37,0 à 39,0) |
| les deux | 21,0 (20,3 à 21,2) | 22,0 (21,0 à 22,0) | 39,0 (38,0 à 40,0) |
| témoin positif : 200 règles à combinateur ~ et sujet \* | 3859,2 (3834,7 à 3867,6) | 7217,0 (7090,0 à 7232,0) | 4671,0 (4664,0 à 5041,0) |
