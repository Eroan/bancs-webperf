# Protocole : ce que `startTransition` et `useDeferredValue` retirent de l'INP d'une liste React 19

Écrit le 2026-12-14, avant toute série. Méthode : article « Banc comparatif reproductible » du wiki
technique interne de l'agence, et `README.md` de ce dépôt.

## Origine

Rejeu du billet « What startTransition can and can't do for INP » (Tejas Kumar, Web Performance
Calendar, 2026-12-13) et de son dépôt `TejasQ/react-transitions-inp` (licence MIT, commit
`69f736f`). La page (`page/App.jsx`, `page/main.jsx`) reprend la sienne, avec les ajouts signalés en
tête de fichier ; les scripts de mesure sont réécrits.

## Questions

1. Dans une liste dont le rendu coûte du calcul, et dans une liste dont le coût est la taille du DOM,
   que gagne l'INP quand la mise à jour de la liste passe par `startTransition` ou
   `useDeferredValue` ? Où se loge le temps de la pire frappe (attente, traitement, présentation) ?
2. Plafonner le DOM monté (200 lignes) fait-il ce que la transition ne fait pas ?
3. Le travail de rendu jeté (rendus interrompus) est-il visible ? Lignes rendues (appels du
   composant de ligne) contre lignes commitées (effet de mise en page, qui ne court que pour un rendu
   commité) ; total du `<Profiler>` contre temps de script de la page (`ScriptDuration`).
4. Les pistes de React (build de profilage) montrent-elles des rendus interrompus, et un
   « Remaining Effects » logé dans l'événement `input` d'une frappe urgente ?
5. Le build de profilage change-t-il l'INP mesuré ?
6. Chargement du composant React du banc `composant-interactif-frameworks` (1 000 lignes) : d'où
   viennent ses deux tâches longues ? Hypothèse : la première évalue le module, la seconde rend et
   commite, programmée par le planificateur de React (`MessageChannel`) au lieu de s'exécuter dans la
   tâche du module ; témoin contrefactuel : le même composant rendu par `flushSync` dans la tâche du
   module.

## Page et cas

Champ de saisie au-dessus d'une liste filtrée (sous-chaîne), liste dans `memo`. Requête tapée :
`render 1`, une touche toutes les 120 ms (`Input.dispatchKeyEvent`, `keyDown` avec texte puis
`keyUp`), comme le billet.

| Scénario | Lignes | Par ligne |
|---|---:|---|
| `cpu` | 3 000 | attente active de 0,1 ms (horloge murale : non ralentie par le bridage), un `<li>` |
| `dom` | 6 000 | aucun calcul, `<li>` et 8 `<span>` (54 000 éléments) |
| `domcap` | 6 000, 200 montées au plus | comme `dom` |

Modes : `urgent` (liste et champ dans la même mise à jour), `transition` (liste dans
`startTransition`), `deferred` (liste lue par `useDeferredValue`). Témoin : mode `temoin` sur la
page `cpu`, gestionnaire qui occupe 100 ms sans toucher la liste.

## Fixe

- Chrome stable installé, **sans fenêtre** (`--headless=new`), CDP brut sans `Runtime.enable`,
  profil jetable, contexte de navigation neuf à chaque passage, fenêtre 1 280 × 900 (billet).
- Chargement non bridé ; bridage posé juste avant la première frappe, levé après 2,5 s d'attente
  bridée (méthode du billet).
- Processeur bridé par `calibrage.mjs` (indice de Lighthouse ~460 dans la page, sans fenêtre),
  pas par le ×4 du billet. Le temps d'attente active du scénario `cpu` n'est pas ralenti par le
  bridage, le travail de React l'est.
- React 19.3.1, Vite 8.3.8, `@vitejs/plugin-react` 6.3.0 (le billet : Vite 7.3.8, plugin 5.2.0).
  Build de profilage : `react-dom/client` remplacé par `react-dom/profiling`.

## Relevés

- Entrées Event Timing (seuil 16 ms) ; une frappe = les entrées d'un même `interactionId`, durée =
  la plus longue, attente = premier `processingStart` − premier `startTime`, traitement = dernier
  `processingEnd` − premier `processingStart`, présentation = le reste. INP = pire frappe (moins de 50).
- Long Animation Frames : nombre, temps de style et mise en page (`startTime + duration −
  styleAndLayoutStart`).
- `Performance.getMetrics` avant la première frappe et après l'attente : `ScriptDuration`,
  `TaskDuration` (temps mural).
- Compteurs de la page : lignes rendues, lignes commitées ; build de profilage : `actualDuration` des
  commits du `<Profiler>`.
- Traces (build de profilage, 3 passages par cas) : spans `TimeStamp` des pistes de React,
  `EventDispatch` des `keydown`, `keypress` et `input`.
- Chargement : 412 × 823, DPR 1,75, `mobile`, tactile, processeur bridé dès la navigation (comme
  `composant-interactif-frameworks`) ; tâches longues et Long Animation Frames avec l'attribution de
  leurs scripts (`invokerType`, `invoker`, `sourceURL`).

## Passages

Série de production : 20 passages (billet : 20), cas alternés (départ décalé à chaque passage).
Série de profilage : 10 passages. Chargement : 10 passages par variante. Durées en médiane
[p25, p75] et [min, max] ; un écart ne s'écrit que si les plages [min, max] ne se recouvrent pas.

## Contrôles

- **Machine au repos** avant chaque série (médiane de quatre relevés de `top`, premier jeté,
  ≥ 85 % d'inactivité), aucun autre navigateur sans fenêtre en cours.
- **Témoin de durée** : 8 frappes vues, chacune d'un traitement d'au moins 100 ms ; borne haute
  fixée au pilote bridé, avant la série.
- **Complétude** : champ égal à `render 1` et nombre de lignes affichées égal à celui calculé dans
  Node ; un passage incomplet est consigné et fait sortir la synthèse en erreur.
- **Version lancée** lue par le pilote et écrite avec les résultats.
- **Verdicts du chargement** (nombre de tâches longues, attribution) identiques d'un passage à
  l'autre, sinon la synthèse sort en erreur.

## Attendus (écrits avant la série)

| # | Attendu |
|---|---|
| A1 | `cpu` : INP de `transition` et de `deferred` sous le tiers de celui d'`urgent`, plages disjointes ; médiane de 0 Long Animation Frame en `transition` |
| A2 | `dom` : INP de `transition` au moins égal à la moitié de celui d'`urgent` ; attente non nulle (≥ 16 ms) dans la pire frappe en `transition` dans la majorité des passages, nulle en `urgent` |
| A3 | `domcap` : INP d'`urgent` sous 200 ms |
| A4 | `cpu` : lignes rendues > lignes commitées en `transition` et `deferred`, égales en `urgent` |
| A5 | Profilage, `cpu/transition` : total du Profiler / `ScriptDuration` nettement plus bas qu'en `urgent` |
| A6 | Traces : au moins un « Interrupted Render » en `cpu/transition` ; en `dom/transition`, au moins un « Remaining Effects » qui recouvre l'`EventDispatch` `input` d'une frappe |
| A7 | INP du build de profilage différent de celui de production (sens non prédit) |
| A8 | Chargement `react` : deux tâches longues, la première attribuée au module (`module-script`), la seconde à `MessagePort.onmessage` ; `flushsync` : une seule, attribuée au module |
| A9 | `deferred` dans les plages de `transition` pour chaque scénario |

## Constats du pilote (2026-12-14, avant la série)

Calibrage sans fenêtre : ×8 (indice 485 ; ×1 : 4 144). Un passage de chaque phase à ×1 puis à ×8.

- Une frappe : `keydown` et `keypress` portent l'`interactionId`, `beforeinput` et `input` sont à 0 ;
  le `processingEnd` du `keypress` couvre le gestionnaire `onChange` (événement `input` envoyé pendant
  le `keypress`). Le regroupement par `interactionId` capte donc le travail de React.
- Témoin à ×8 : traitement des frappes de 103 à 118 ms. Borne haute fixée à **150 ms** avant la série.
- Traces : en mode `urgent`, React vide les effets passifs dans l'événement même (« Remaining
  Effects » de la piste Blocking dans chaque `input`) ; le recouvrement se ventile donc par piste, le
  constat du billet portant sur la piste Transition.
- Chargement (A8) : trois tâches au lieu de deux pour `react` : module (longue ou non selon que la
  première mise en page de la page vide y tombe), planificateur (`MessagePort.onmessage`, 64 à
  66 ms), puis une **tâche sans script** de mise en page des 1 000 lignes (151 à 154 ms ; trace :
  `Layout` de 7 016 objets) ; `flushsync` : une tâche (221 à 225 ms) qui porte l'évaluation, le rendu,
  `DOMContentLoaded`, `load` et cette mise en page. Le nombre de tâches longues est donc déclaré
  variable ; deux verdicts stables le remplacent pour le contrôle de variabilité : rendu hors de la
  tâche du module (script `MessagePort.onmessage` d'au moins 30 ms) et présence d'une tâche longue
  sans script. L'attendu A8 reste jugé tel qu'écrit. Chargements tracés à part (3 par variante),
  hors de la série chronométrée.

## Série (2026-12-14, `brut/serie-2026-12-14T09-39/`)

- Calibrage ×8 (indice 482). Séries de profilage, traces et chargement : une passe. Série de
  production : première passe gardée sous `prod-remplace-2026-12-14T10-16.json` (témoin du passage 1
  hors bornes, sa première frappe à 160 ms, les sept suivantes de 104 à 108 ms : mise en route du
  premier cas de la série) ; instrument corrigé (passage d'échauffement non enregistré en tête de
  chaque série, `banc.mjs`) et série relancée seule par `relancer-serie.sh`, garde de repos passée.
- Chargements tracés : refusés par la garde à 10 h 09 (activité de l'utilisateur sur le poste),
  relancés à 10 h 15 ; ils ne servent qu'à la composition des tâches, aucune de leurs durées n'est
  citée.

## Lecture des écarts

Nombres recopiés de `RESULTATS.md`.

- **Liste coûteuse en calcul (`cpu`)** : INP 1452 ms en `urgent`, 40 ms en `transition` et en
  `deferred`, plages disjointes ; aucune Long Animation Frame en transition ; la pire frappe est la
  première dans les 20 passages. Le billet donnait 784 puis 24 ms (×4, M1 Pro).
- **Liste coûteuse en DOM (`dom`)** : 660 ms en `urgent`, 256 ms en `transition`, 248 ms en
  `deferred`. A2 non conforme : le gain est plus grand que dans le billet (520 puis 408 ms), cause
  non isolée (bridage, poste). Ce qui reste conforme au billet : la transition laisse l'INP au-dessus
  de 200 ms dans tous les passages (minimum 224 ms) ; la pire frappe passe de la première à la
  troisième (18 passages sur 20) ; elle porte une attente de 88 ms et un traitement de 160 ms
  (médianes), attente d'au moins 16 ms dans 20 passages sur 20, contre 0 sur 20 en `urgent`.
- **DOM plafonné (`domcap`)** : 104 ms en `urgent`, 40 ms en `transition`.
- **Travail jeté** : en `cpu/transition`, 1278 lignes rendues pour 139 commitées ; en `urgent`,
  4264 et 4264. Build de profilage : total du Profiler 104 ms pour 999 ms de script (rapport 0.10)
  en transition, rapport 0.93 en `urgent`.
- **Pistes de React** : 7 « Interrupted Render » dans chaque trace `cpu/transition` ; dans chaque
  trace `dom/transition`, un `input` recouvert par « Remaining Effects » de la piste Transition sur
  109, 108 et 116 ms, et 8 `input` recouverts par « Update Blocked ».
- **Build de profilage** : INP plus haut qu'en production, plages disjointes en `urgent` (`dom` :
  1152 contre 660 ms ; `cpu` : 1612 contre 1452 ms) ; en transition, plages qui se recouvrent
  (`dom` : 408 contre 256 ms). Le billet trouvait l'inverse en `dom/transition` (232 ms en profilage
  contre 408 ms) : le build de profilage ne sert pas à chiffrer.
- **Chargement (A8 non conforme tel qu'écrit)** : `react` rend dans une tâche du planificateur
  (60 ms en médiane), puis met en page les 1 000 lignes dans une tâche sans script (148 ms) ; la
  tâche du module n'est longue que dans 7 passages sur 10. `flushsync` fait tout dans la tâche du
  module (236 ms). Le découpage observé dans `composant-interactif-frameworks` vient donc de ce que
  `createRoot().render()` programme le rendu dans une tâche à part ; ce qui place la mise en page
  dans une tâche distincte, sans script ni peinture, n'est pas identifié.

## Limites connues

- Page synthétique, frappes synthétiques par CDP, un moteur (Chrome) sur un poste.
- Bridage uniforme du fil principal, sans l'irrégularité d'un téléphone.
- Requête unique, intervalle unique de 120 ms : un intervalle plus long laisse à la transition le
  temps de commiter entre deux frappes (billet).
