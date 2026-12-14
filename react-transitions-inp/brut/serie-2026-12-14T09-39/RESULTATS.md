# Résultats : transitions React et INP

Imprimé par `synthese.py` à partir des données brutes du dossier ; aucun chiffre calculé à part.

## Poste et versions

```
ProductName:		macOS
ProductVersion:		27.2.1
BuildVersion:		26B131
Apple M4 Max
14
38654705664
Google Chrome 159.0.8154.58 
v26.13.0
react 19.3.1, react-dom 19.3.1, scheduler 0.28.0, vite 8.3.8
```

Calibrage (sans fenêtre) :

```
x1  BI 4049.5
x4  BI 987.5
x6  BI 644
x7  BI 559
x8  BI 482
x9  BI 426
x10  BI 398.5
x12  BI 317
x1  BI 4097
x4  BI 945
x6  BI 620.5
x7  BI 540
x8  BI 473.5
x9  BI 431
x10  BI 382.5
x12  BI 318.5
x1  BI 4081.5
x4  BI 983
x6  BI 658.5
x7  BI 569
x8  BI 488
x9  BI 416.5
x10  BI 365.5
x12  BI 299
x1   médiane 4081.5 [4049.5, 4097]
x4   médiane 983 [945, 987.5]
x6   médiane 644 [620.5, 658.5]
x7   médiane 559 [540, 569]
x8   médiane 482 [473.5, 488]
x9   médiane 426 [416.5, 431]
x10  médiane 382.5 [365.5, 398.5]
x12  médiane 317 [299, 318.5]
CHROME Chrome/159.0.8154.58
BI_X1 4081.5
TAUX 460 8 (indice 482)
taux retenu : ×8
```

Machine au repos (relevés avant chaque étape) :

```
# calibrage : 2026-12-14 09:39:25
inactivité médiane 82.2 %
inactivité médiane 90.0 %
# série production ×8 : 2026-12-14 09:40:32
inactivité médiane 79.5 %
inactivité médiane 84.6 %
inactivité médiane 86.7 %
# série profilage ×8 : 2026-12-14 09:58:46
inactivité médiane 85.2 %
# traces ×8 : 2026-12-14 10:05:25
inactivité médiane 84.4 %
inactivité médiane 86.4 %
# chargement ×8 : 2026-12-14 10:07:51
inactivité médiane 82.8 %
inactivité médiane 84.5 %
inactivité médiane 89.2 %
# chargement tracé ×8 : 2026-12-14 10:09:36
inactivité médiane 82.7 %
inactivité médiane 78.9 %
inactivité médiane 73.4 %
inactivité médiane 82.3 %
inactivité médiane 73.1 %
inactivité médiane 76.4 %
inactivité médiane 76.7 %
inactivité médiane 75.8 %
inactivité médiane 73.1 %
inactivité médiane 74.2 %
# chargement tracé ×8, relancé sous charge (composition des tâches seulement, aucune durée citée) : 2026-12-14 10:15:18
inactivité médiane 85.8 %
# fin : 2026-12-14 10:15:33
# relance série prod ×8 : 2026-12-14 10:16:30
inactivité médiane 87.7 %
# fin de la relance : 2026-12-14 10:33:38
```

## Série `prod` : Chrome 159.0.8154.58, ×8, 120 ms entre frappes, requête « render 1 »

Passages : 200 ; incomplets : 0

Témoin (gestionnaire de 100 ms) : 20/20 passages conformes (8 frappes, traitement de chacune entre 100 et 150 ms) ; traitement des frappes 104 [103, 104] (102 à 124) ms

INP en médiane [p25, p75] (min à max), en ms ; phases de la pire frappe et autres colonnes en médiane.

| Scénario | Mode | INP | Attente | Traitement | Présentation | Frappe médiane | Pire frappe (rang : passages) | Attente ≥ 16 ms | LoAF | Style et mise en page des LoAF | Lignes rendues | Lignes commitées | Script (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | urgent | 1452 [1432, 1456] (1416 à 1472) | 8 | 1429 | 8 | 276 | 1 : 20 | 0/20 | 8 | 27 | 4264 | 4264 | 3104 |
| cpu | transition | 40 [32, 40] (24 à 48) | 8 | 20 | 9 | 16 | 1 : 20 | 0/20 | 0 | 0 | 1278 | 139 | 993 |
| cpu | deferred | 40 [40, 40] (24 à 48) | 8 | 21 | 11 | 16 | 1 : 20 | 0/20 | 0 | 0 | 1296 | 139 | 1000 |
| dom | urgent | 660 [640, 680] (600 à 1000) | 8 | 636 | 6 | 44 | 1 : 20 | 0/20 | 3 | 180 | 8389 | 8389 | 573 |
| dom | transition | 256 [240, 272] (224 à 504) | 88 | 160 | 4 | 16 | 2 : 2, 3 : 18 | 20/20 | 2 | 37 | 7589 | 4639 | 562 |
| dom | deferred | 248 [232, 264] (224 à 496) | 89 | 154 | 2 | 16 | 2 : 1, 3 : 19 | 20/20 | 1 | 24 | 7782 | 4639 | 566 |
| domcap | urgent | 104 [104, 112] (96 à 112) | 8 | 94 | 4 | 16 | 1 : 20 | 0/20 | 2 | 12 | 1539 | 1539 | 135 |
| domcap | transition | 40 [32, 40] (32 à 40) | 8 | 21 | 10 | 28 | 1 : 20 | 0/20 | 0 | 0 | 1539 | 1539 | 156 |
| domcap | deferred | 40 [32, 40] (32 à 40) | 7 | 22 | 10 | 32 | 1 : 20 | 0/20 | 0 | 0 | 1539 | 1539 | 188 |

## Série `profiling` : Chrome 159.0.8154.58, ×8, 120 ms entre frappes, requête « render 1 »

Passages : 70 ; incomplets : 0

Témoin (gestionnaire de 100 ms) : 10/10 passages conformes (8 frappes, traitement de chacune entre 100 et 150 ms) ; traitement des frappes 105 [104, 106] (103 à 124) ms

INP en médiane [p25, p75] (min à max), en ms ; phases de la pire frappe et autres colonnes en médiane.

| Scénario | Mode | INP | Attente | Traitement | Présentation | Frappe médiane | Pire frappe (rang : passages) | Attente ≥ 16 ms | LoAF | Style et mise en page des LoAF | Lignes rendues | Lignes commitées | Script (ms) | Profiler (ms) | Profiler / script |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | urgent | 1612 [1592, 1624] (1576 à 1640) | 7 | 1567 | 36 | 312 | 1 : 10 | 0/10 | 8 | 30 | 4264 | 4264 | 3302 | 3062 | 0.93 |
| cpu | transition | 40 [40, 40] (32 à 48) | 7 | 22 | 11 | 16 | 1 : 10 | 0/10 | 0 | 0 | 1232 | 139 | 999 | 104 | 0.10 |
| cpu | deferred | 40 [40, 40] (32 à 48) | 7 | 22 | 13 | 16 | 1 : 10 | 0/10 | 0 | 0 | 1230 | 139 | 999 | 101 | 0.10 |
| dom | urgent | 1152 [1088, 1168] (1064 à 1264) | 7 | 910 | 233 | 128 | 1 : 10 | 0/10 | 8 | 206 | 8389 | 8389 | 1253 | 325 | 0.26 |
| dom | transition | 408 [352, 432] (328 à 504) | 169 | 150 | 90 | 38 | 3 : 10 | 10/10 | 2 | 50 | 5183 | 3889 | 912 | 159 | 0.17 |
| dom | deferred | 380 [360, 432] (320 à 464) | 164 | 224 | -26 | 38 | 3 : 10 | 10/10 | 2 | 50 | 5323 | 4639 | 937 | 163 | 0.18 |

## Production contre profilage (même scénario, même mode)

| Scénario | Mode | INP production | INP profilage | Plages disjointes |
|---|---|---|---|---|
| cpu | urgent | 1452 [1432, 1456] (1416 à 1472) | 1612 [1592, 1624] (1576 à 1640) | oui |
| cpu | transition | 40 [32, 40] (24 à 48) | 40 [40, 40] (32 à 48) | non |
| cpu | deferred | 40 [40, 40] (24 à 48) | 40 [40, 40] (32 à 48) | non |
| dom | urgent | 660 [640, 680] (600 à 1000) | 1152 [1088, 1168] (1064 à 1264) | oui |
| dom | transition | 256 [240, 272] (224 à 504) | 408 [352, 432] (328 à 504) | non |
| dom | deferred | 248 [232, 264] (224 à 496) | 380 [360, 432] (320 à 464) | non |

## Traces du build de profilage (×8, Chrome 159.0.8154.58)

Recouvrement : événements `input` dont l'`EventDispatch` recouvre un span de la piste nommée (entre parenthèses, recouvrement en ms).

| Trace | Complète | Spans « Interrupted Render » | `input` ∩ « Remaining Effects » de la piste Blocking | `input` ∩ « Remaining Effects » de la piste Transition | `input` ∩ « Update Blocked » | Plus long `input` (ms) |
|---|---|---:|---|---|---:|---:|
| cpu/urgent p1 | True | 0 | 8 (88, 20, 16, 17, 16, 16, 15, 6) | 0 | 0 | 1478 |
| cpu/transition p1 | True | 7 | 1 (2) | 0 | 8 | 12 |
| cpu/deferred p1 | True | 7 | 3 (1, 0, 0) | 0 | 0 | 12 |
| dom/urgent p1 | True | 0 | 8 (198, 87, 34, 30, 33, 34, 31, 17) | 0 | 0 | 574 |
| dom/transition p1 | True | 2 | 0 | 1 (109) | 8 | 112 |
| dom/deferred p1 | True | 2 | 0 | 1 (117) | 1 | 118 |
| cpu/transition p2 | True | 7 | 2 (0, 0) | 0 | 8 | 11 |
| cpu/deferred p2 | True | 7 | 0 | 0 | 0 | 10 |
| dom/urgent p2 | True | 0 | 8 (211, 92, 33, 31, 35, 32, 32, 20) | 0 | 0 | 575 |
| dom/transition p2 | True | 2 | 1 (1) | 1 (108) | 8 | 111 |
| dom/deferred p2 | True | 1 | 1 (1) | 1 (110) | 1 | 112 |
| cpu/urgent p2 | True | 0 | 8 (92, 20, 16, 16, 17, 17, 17, 8) | 0 | 0 | 1466 |
| cpu/deferred p3 | True | 7 | 0 | 0 | 0 | 11 |
| dom/urgent p3 | True | 0 | 8 (205, 93, 33, 33, 34, 33, 33, 20) | 0 | 0 | 556 |
| dom/transition p3 | True | 2 | 1 (1) | 1 (116) | 8 | 121 |
| dom/deferred p3 | True | 2 | 1 (1) | 1 (115) | 1 | 118 |
| cpu/urgent p3 | True | 0 | 8 (84, 18, 19, 19, 16, 19, 16, 7) | 0 | 0 | 1440 |
| cpu/transition p3 | True | 7 | 1 (1) | 0 | 8 | 13 |

Spans des pistes de React, toutes traces confondues (piste, nom : nombre) :

- Blocking, Commit : 120
- Blocking, Event: input : 137
- Blocking, Remaining Effects : 59
- Blocking, Render : 123
- Blocking, Update : 111
- Blocking, Update Blocked : 6
- Blocking, Waiting : 30
- Components ⚛, Blocked : 50
- Components ⚛, re : 19850
- Transition, Commit : 43
- Transition, Event: input : 18
- Transition, Interrupted Render : 53
- Transition, Remaining Effects : 43
- Transition, Render : 43
- Transition, Update Blocked : 48
- Transition, Waiting : 6
- Transition, Waiting for Paint : 36

## Chargement du composant React à 1 000 lignes (×8, Chrome 159.0.8154.58, 412 × 823 mobile)

Chaque tâche longue est classée par les scripts des Long Animation Frames qui y commencent : « module » (`module-script`), « planificateur » (`MessagePort.onmessage`), « sans script ». Verdicts contrôlés d'un passage à l'autre : rendu hors de la tâche du module (script `MessagePort.onmessage` d'au moins 30 ms) et tâche longue sans script ; le nombre de tâches longues est déclaré variable (première mise en page de la page vide dans la tâche du module ou avant).

| Variante | Passages complets | Tâches longues (nombre : passages) | Suite des tâches longues (passages) | Durée par classe (médiane, ms) | Rendu hors de la tâche du module | Tâche longue sans script | Prêt (ms) |
|---|---|---|---|---|---|---|---|
| react | 10/10 | 2 : 3, 3 : 7 | module → planificateur → sans script (7) ; planificateur → sans script (3) | module 60 (52 à 80) ; planificateur 60 (56 à 65) ; sans script 148 (136 à 190) | oui : 10 | oui : 10 | 178 [170, 181] (156 à 208) |
| flushsync | 10/10 | 1 : 10 | module (10) | module 236 (212 à 326) | non : 10 | non : 10 | 171 [133, 175] (117 à 184) |

Composition des tâches d'au moins 30 ms du fil principal (traces, 6 chargements tracés, à part de la série) :

| Chargement tracé | Tâche (début ms depuis la navigation, durée ms) : contenu le plus long |
|---|---|
| react p1 | 11, 41 : DocumentLoader::CommitNavigation 30, DocumentLoader::StartLoadingResponse 24, DocumentLoader::CreateParserPostCommit 24, NavigationBodyLoader::StartLoadingBody 9 |
| react p1 | 73, 73 : Layout 47, v8.evaluateModule 16, RunMicrotasks 5, UpdateLayoutTree 3 ; scripts v8.evaluateModule chargement-react/app.js, FunctionCall chargement-react/app.js |
| react p1 | 165, 72 : FunctionCall 72, MinorGC 6, V8.GC_SCAVENGER 4, V8.GC_SCAVENGER_SCAVENGE 4 ; scripts FunctionCall chargement-react/app.js S, FunctionCall chargement-react/app.js |
| react p1 | 239, 172 : Layout 154, UpdateLayoutTree 18 |
| react p1 | 413, 35 : Paint 18, PrePaint 14, Commit 2, HitTest 2 |
| flushsync p1 | 40, 49 : Layout 47, Paint 2, UpdateLayoutTree 0, PrePaint 0 |
| flushsync p1 | 90, 227 : Layout 127, v8.evaluateModule 71, UpdateLayoutTree 14, MinorGC 5 ; scripts v8.evaluateModule chargement-flushsync/app.js, FunctionCall chargement-flushsync/app.js |
| flushsync p1 | 317, 36 : Paint 14, PrePaint 13, Layerize 0, Commit 0 |
| flushsync p2 | 37, 281 : Layout 131, v8.evaluateModule 83, UpdateLayoutTree 52, MinorGC 4 ; scripts v8.evaluateModule chargement-flushsync/app.js, FunctionCall chargement-flushsync/app.js |
| flushsync p2 | 320, 38 : PrePaint 15, Paint 13, Commit 1, Layerize 0 |
| react p2 | 36, 62 : Layout 43, v8.evaluateModule 13, RunMicrotasks 2, FunctionCall 2 ; scripts v8.evaluateModule chargement-react/app.js, FunctionCall chargement-react/app.js |
| react p2 | 104, 62 : FunctionCall 62, MinorGC 5, V8.GC_SCAVENGER 5, V8.GC_SCAVENGER_SCAVENGE 5 ; scripts FunctionCall chargement-react/app.js S, FunctionCall chargement-react/app.js |
| react p2 | 167, 148 : Layout 132, UpdateLayoutTree 16 |
| react p3 | 42, 57 : Layout 39, v8.evaluateModule 11, RunMicrotasks 3, FunctionCall 3 ; scripts v8.evaluateModule chargement-react/app.js, FunctionCall chargement-react/app.js |
| react p3 | 107, 60 : FunctionCall 60, MinorGC 4, V8.GC_SCAVENGER 4, V8.GC_SCAVENGER_SCAVENGE 3 ; scripts FunctionCall chargement-react/app.js S, FunctionCall chargement-react/app.js |
| react p3 | 167, 151 : Layout 136, UpdateLayoutTree 16 |
| flushsync p3 | 41, 49 : Layout 46, UpdateLayoutTree 2, Layerize 1, PrePaint 0 |
| flushsync p3 | 90, 229 : Layout 128, v8.evaluateModule 72, UpdateLayoutTree 15, MinorGC 3 ; scripts v8.evaluateModule chargement-flushsync/app.js, FunctionCall chargement-flushsync/app.js |
| flushsync p3 | 319, 36 : PrePaint 14, Paint 12, Commit 1, UpdateLayer 1 |

## Attendus contre obtenus

- A1 conforme : cpu : transition et deferred sous le tiers d'urgent, plages disjointes, 0 LoAF en transition
- A2 NON conforme : dom : transition ≥ moitié d'urgent ; attente ≥ 16 ms dans la majorité des passages en transition, aucun en urgent
- A3 conforme : domcap : urgent sous 200 ms
- A4 conforme : cpu : lignes rendues > commitées en transition et deferred, égales en urgent
- A5 conforme : profilage cpu : Profiler / script en transition sous la moitié de celui d'urgent
- A6 conforme : traces : Interrupted Render en cpu/transition ; Remaining Effects dans un input en dom/transition
- A7 conforme : INP du profilage hors des plages de la production pour au moins un cas
- A8 NON conforme : chargement : 2 tâches longues pour react, 1 pour flushsync (attribution dans le tableau)
- A9 conforme : deferred dans les plages de transition, trois scénarios

Code de sortie de la synthèse : 0
