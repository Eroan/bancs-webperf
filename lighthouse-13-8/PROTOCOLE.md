# Protocole : Lighthouse 13.6.0, 13.7.0 et 13.8.0

Écrit le 2026-12-10, avant toute série, d'après le code des trois versions installées par `package.json`
(`node_modules/lh136`, `lh137`, `lh138`). Les attendus ci-dessous sont dérivés de ce code, pas des notes de version.
Méthode reprise du banc `lighthouse-13-6` (même relevé audité par plusieurs versions).

## Ce que le code dit

- **13.7.0, Lantern** (`@paulirish/trace_engine` 0.0.67 → 0.0.70) : `LargestContentfulPaint.getOptimisticGraph`
  ne garde plus, pour un LCP image, que le graphe optimiste du FCP plus la requête de l'image LCP (et l'évaluation
  des scripts qui l'ont lancée) ; en 0.0.67, toute requête terminée avant le LCP observé y entrait, sauf les images
  en priorité basse (PR 17489). Pour une image peinte dans la même image que le FCP, l'estimation pessimiste lit la
  fin de la requête de l'image LCP (bornée par le FCP pessimiste) au lieu du maximum de tous les nœuds.
  `FirstContentfulPaint` n'accepte plus de requête d'un sous-cadre comme bloquante pour le FCP du cadre principal.
- **13.8.0, Lantern** : fichiers de Lantern identiques entre 0.0.70 et 0.0.71 (comparés fichier par fichier).
- **13.8.0, attente de fin de chargement** (`core/gather/driver/wait-for-condition.js`) : en 13.6.0 et 13.7.0,
  `waitForCPUIdle` part d'une date de dernière tâche longue égale à l'instant où l'observateur est posé, après le
  calme réseau : la trace dure toujours au moins `cpuQuietThresholdMs` de plus (1 000 ms en simulé, 5 250 ms en
  bridage réel). En 13.8.0, la date de départ est `responseStart` et les tâches longues mises en tampon comptent :
  sans tâche longue récente, l'attente du processeur se termine aussitôt (PR 17600). En bridage réel, le calme du
  réseau critique passe de 5 250 à 1 000 ms et se suit en continu (PR 17623).
- **Conséquence attendue** : la trace s'arrête plus tôt après `load`. Simulé : fin vers `load` + 2 000 ms en 13.6.0
  et 13.7.0, vers `load` + 1 000 ms en 13.8.0 (attente de 1 000 ms après `load`, `pauseAfterLoadMs`, et calme
  réseau de 1 000 ms). Bridage réel : vers `load` + 10 500 ms contre `load` + 5 250 ms. Un décalage ou un candidat
  LCP qui arrive entre ces deux bornes sort du relevé de la 13.8.0.

## Questions

1. Sur un même relevé, combien FCP, LCP, Speed Index, TBT et le score changent-ils de la 13.6.0 à la 13.7.0, puis de
   la 13.7.0 à la 13.8.0 ?
2. De combien la collecte d'une page raccourcit-elle en 13.8.0, en simulé (catégorie performance seule et
   configuration par défaut) et en bridage réel ?
3. Un décalage ou un candidat LCP tardif après `load` sort-il du relevé de la 13.8.0, et à partir de quel délai ?
4. Audits : page HTML servie pour `/llms.txt`, directives `Agentmap` et `Schemamap` de `robots.txt`, valeurs de
   `--extra-headers` écrites dans le rapport, audit `frame-title-unique`.

## Série A : même relevé (`banc.mjs`, `SERIE=lantern`)

Collecte (`-G`) par la 13.8.0, mobile simulé par défaut, `--only-categories=performance`, Chrome stable imposé par
`CHROME_PATH`, version lue dans chaque rapport. Chaque relevé est audité (`-A`) par `136`, `137` et `138`, et une
seconde fois par `138` sur le premier relevé (déterminisme). 6 relevés par page, ordre des pages tourné à chaque
passage.

Pages locales (`serveur.mjs`, HTTP/1.1, sans compression, port libre) : les cinq du banc `lighthouse-13-6`
(`texte-preload`, `module-tete`, `module-flux`, `css-bloquante`, `image-locale`) et :

- `image-concurrence` : image LCP en tête, six images de 800 × 500 sous la ligne de flottaison sans chargement
  différé, deux scripts `defer` de 300 Ko ;
- `iframe-css` : titre en texte, iframe du même serveur dont le document charge une feuille bloquante de 300 Ko.

Pages réelles, en HTTP/3 ou HTTP/2 : accueil et article de agencewebperformance.fr, démo publique du thème Shopify
Horizon (exception assumée à « rien ne sort de la machine », comme dans `lighthouse-13-6`).

Attendus, écrits avant la série :

- texte peint avec le FCP (`texte-preload`, `module-tete`, `module-flux`, `css-bloquante`) : 13.6.0 = 13.7.0
  = 13.8.0 à 1 ms près (chemin du texte inchangé) ;
- `image-locale` : une seule ressource après le document, graphe optimiste inchangé : écart de LCP nul ou presque ;
- `image-concurrence` : LCP 13.7.0 inférieur au LCP 13.6.0 sur chaque relevé (images hors écran et scripts sortis du
  graphe optimiste), FCP inchangé ;
- `iframe-css` : FCP 13.7.0 inférieur ou égal au FCP 13.6.0 ; strictement inférieur si la feuille de l'iframe se
  termine avant le FCP observé ;
- pages réelles à LCP image : LCP 13.7.0 inférieur ou égal au LCP 13.6.0 ;
- 13.7.0 = 13.8.0 sur chaque relevé et chaque métrique (Lantern identique).

## Série B : durée de collecte (`banc.mjs`, `SERIE=duree`)

Une collecte complète par version (`136`, `137`, `138`), ordre des versions tourné à chaque passage, 4 passages,
trois modes : `perf` (`--only-categories=performance`, simulé), `defaut` (toutes les catégories de la configuration
par défaut, simulé), `devtools` (`--only-categories=performance --throttling-method=devtools`). Pages :
`texte-preload`, `image-concurrence`, article de l'agence, démo Horizon. Mesures : durée du processus (horloge du
lanceur), `timing.total` du rapport, entrées `timing.entries` de la collecte.

Attendus : 13.6.0 et 13.7.0 à durée égale ; 13.8.0 plus courte d'environ 1 s par page en simulé et d'environ 5 s en
bridage réel sur les pages locales (PR 17600) ; en `defaut`, gain supplémentaire possible par la capture pleine page
d'une page qui tient dans l'écran (PR 17602), non chiffré d'avance.

Ajout du 2026-12-10, pendant la série C et avant le lancement de la série B : mode `inventaire`
(`--only-categories=performance,accessibility,best-practices,seo`, simulé), forme du lot sur toutes les URL d'un site.
Sans la catégorie agentique, tous les audits qui demandent l'artefact `Accessibility` portent un identifiant de
règle axe : la 13.8.0 lance alors axe sur cette seule liste (PR 17610, `core/gather/gatherers/accessibility.js`) ;
en `defaut`, `agent-accessibility-tree` impose le jeu complet. Attendu : gain de `inventaire` supérieur ou égal au
gain de `perf`, non chiffré d'avance.

## Série C : fin de trace (`banc.mjs`, `SERIE=fin`)

Pages `cls-tardif` (bloc de 300 px inséré au-dessus du titre `d` ms après `load`, sans requête) et `lcp-tardif`
(image de 800 × 500 ajoutée `d` ms après `load`, plus grande que le titre). Collecte par `136` et `138` (la 13.7.0 a
la même attente que la 13.6.0, code comparé), 3 passages. Simulé : `d` = 500, 1 500, 2 500 ms. Bridage réel :
`d` = 3 000, 7 000, 12 000 ms. Mesures : CLS du rapport, LCP observé, `observedLoad`, `observedTraceEnd`.

Attendus (« vu » = CLS > 0 ou LCP observé postérieur à `load`) :

| Mode | `d` | 13.6.0 | 13.8.0 |
|---|---|---|---|
| simulé | 500 | vu | vu |
| simulé | 1 500 | vu | absent |
| simulé | 2 500 | absent | absent |
| bridage réel | 3 000 | vu | vu |
| bridage réel | 7 000 | vu | absent |
| bridage réel | 12 000 | absent | absent |

Critère corrigé après la série C du 2026-12-10 : pour `lcp-tardif`, « vu » = LCP observé au moins `d` ms après
`load` ; le critère d'origine (LCP observé postérieur à `load`) est rempli par le petit texte peint juste après `load`.
La synthèse imprime les deux verdicts. Les attendus en bridage réel valent pour un événement instantané (décalage) ; une
image de 1,2 Mo met plusieurs secondes à arriver sous le bridage Slow 4G, ce que l'attendu n'avait pas compté.

Fin de trace moins `load` (tolérance large, choisie avant la série) : simulé 1 900 à 2 700 ms en 13.6.0, 900 à
1 600 ms en 13.8.0 ; bridage réel 10 000 à 11 500 ms contre 5 000 à 6 300 ms.

## Série D : audits (`audits.mjs`)

Un serveur local par cas, trois versions, catégories `agentic-browsing`, `seo` ou `accessibility` seules.

| Cas | 13.6.0 | 13.7.0 | 13.8.0 |
|---|---|---|---|
| `/llms.txt` Markdown conforme, `text/markdown` | réussi | réussi | réussi |
| page HTML de défi (`<!doctype html>`) en 200 | échec, messages H1 et liens | idem | échec, message « HTML page » |
| Markdown conforme servi en `text/html` | réussi | réussi | réussi |
| Markdown conforme en `text/html`, commentaire HTML en tête | réussi | réussi | réussi |
| `robots.txt` avec `Agentmap:` | échec | réussi | réussi |
| `robots.txt` avec `Schemamap:` | échec | échec | réussi |
| `--extra-headers` `Cookie` et `Authorization` | valeurs en clair dans `configSettings` | idem | `[REDACTED]`, en-têtes reçus par le serveur |
| deux iframes au même titre | audit absent | audit absent | audit présent, échec |

## Témoins

- Instrument : FCP et LCP observés identiques entre versions sur un même relevé.
- Déterminisme : deux audits `138` du même relevé identiques.
- Version : `lighthouseVersion` et `environment.hostUserAgent` lus dans chaque rapport ; `CHROME_PATH` imposé
  (chrome-launcher préfère Canary sous macOS).
- Serveur : marqueur `/__banc` relu avant toute mesure ; en-têtes reçus journalisés pour le cas `--extra-headers`.
- Machine : lanceur refusé sous 85 % d'inactivité du processeur, mesurée au départ et à la fin.
- Les données brutes s'écrivent après chaque relevé ; les verdicts sont imprimés par `synthese.py`, attendus compris.

## Lecture des écarts aux attendus (écrite le 2026-12-10, après les séries)

Chiffres : `RESULTATS.md`. Chaque écart est rapporté à une ligne de code lue, ou dit non expliqué.

- **Série A, texte (`texte-preload`, `module-tete`)** : un relevé sur six de chacune sort en 13.6.0 avec un LCP simulé
  de 3 151 et 2 250 ms au lieu de 601 et 600 ms, FCP et LCP observés égaux à la milliseconde. Cohérent avec
  `SAME_FRAME_TIMESTAMP_TOLERANCE_US = 10` ajouté à `LargestContentfulPaint.js` en 0.0.70 (Blink pouvait écrire le FCP
  à 1 µs du LCP pour la même image, crbug 583885865) : en 0.0.67, l'égalité stricte faisait rater le cas du texte. Les
  horodatages en microsecondes n'ont pas été conservés : cause probable, non prouvée relevé par relevé. L'attendu
  « identique » était faux pour ces deux relevés.
- **Série A, `image-locale`** : −75 ms sur chaque relevé (attendu : 50 ms au plus). Image peinte avec le FCP : la
  lecture pessimiste de 0.0.70 prend la fin de la requête de l'image, bornée par le FCP pessimiste, au lieu du maximum
  des nœuds ; écart non décomposé davantage.
- **Série A, `image-concurrence`** : LCP de 39 526 à 24 301 ms, score inchangé (75) : le LCP vaut zéro point dans les
  deux cas sur cette page surchargée exprès.
- **Série B, gain supérieur à l'attendu** (3,9 à 5,8 s par page en simulé, attendu environ 1 s) : il se compose de la
  navigation raccourcie (environ 1,15 s, PR 17600), de la capture pleine page qui ne patiente plus quand la page tient
  dans l'écran (environ 1 s sur `texte-preload`, PR 17602), et d'environ 3,3 s hors de `timing.total` : en 13.6.0 et
  13.7.0, `full-page-screenshot.js` lance dans un `Promise.race` un `setTimeout` de 5 s jamais annulé, qui retient le
  processus Node après le rapport ; la 13.8.0 l'annule (`raceNetworkIdleTimeout`, même PR). Durée du processus moins
  `timing.total` : 4,4 s en 13.6.0 et 13.7.0, 1,0 s en 13.8.0.
- **Série B, `image-concurrence` en bridage réel** : navigation arrêtée à 45 s (`maxWaitForLoad`) dans les trois
  versions, la page dépassant ce plafond sous le bridage Slow 4G ; gain réduit à 3,3 s.
- **Série B, mode `inventaire`** : gain du même ordre que `perf` ; la part de l'exécution partielle d'axe (PR 17610) n'est
  pas isolée par ce banc.
- **Série C, `lcp-tardif` en bridage réel** : à `d` = 3 000 ms, l'image arrive vers `load` + 9,9 s et la 13.8.0 prolonge
  la trace jusqu'à elle (requête critique suivie en continu) ; à `d` = 7 000 ms, aucune version ne la voit, la 13.6.0
  s'arrêtant avant la fin de son téléchargement.
- **Série D, `frame-title-unique`** : attendu « audit présent, échec » faux. L'audit est déclaré informatif
  (`scoreDisplayMode` `informative`, `core/audits/accessibility/frame-title-unique.js` de la 13.8.0) : score 1 et un
  élément listé pour les deux iframes au même titre ; il ne fait jamais échouer la catégorie. Aucun témoin négatif (page
  sans titre en double) n'a été passé : le nombre d'éléments listés n'est pas validé comme indicateur.
