# Protocole : variables JavaScript de GTM, déclencheurs de clic et coût de démarrage

Écrit le 2026-12-11, avant toute série. Méthode : article « Banc comparatif reproductible »
du wiki technique interne de l'agence (`banc-comparatif-reproductible-mesurer-des-variantes`).

## Questions

Billet de départ : « Is Google Tag Manager slowing down your website? » (Michal Matuška,
PageSpeed.ONE, Web Performance Calendar, 2026-12-10). Note d'aide Google contraire :
« New Custom HTML and Custom JavaScript Macro Behavior » (support.google.com/tagmanager/answer/6089629).

1. **Comptes (partie A)** : une variable « JavaScript personnalisée » s'exécute-t-elle une fois
   par événement (note Google : « même valeur pendant la durée d'un événement ») ou à chaque
   citation (billet : chaque `{{variable}}` est une lecture ; une variable rattachée à 10
   déclencheurs s'évalue 10 fois) ? Une variable citée nulle part s'exécute-t-elle à chaque
   événement (phrase de web.dev reprise par le wiki : un `dataLayer.push()` « réévalue toutes
   les variables ») ?
2. **Clic (partie B)** : un écouteur de clic de GTM et dix déclencheurs de clic dont la condition
   lit une variable ajoutent-ils du temps au traitement du clic (durée Event Timing, ce que
   verrait l'INP) ? Ce coût dépend-il de la variable (fonction triviale du billet, variable qui
   lit la page, variable de couche de données) ?
3. **Démarrage (partie B)** : que coûte en exécution de script le moteur gtm.js seul (conteneur
   vide), et un conteneur réel publié, sur un processeur de mobile milieu de gamme ? Le billet
   donne 150 ms comme seuil d'un conteneur rapide au démarrage et 40 ms comme seuil par clic.

## Montage commun

- gtm.js réel du conteneur public GTM-PZ7GMV9 (simoahava.com), récupéré par
  `vendor/recuperer.sh` (jamais commité, empreinte dans `vendor/SHA256SUMS`). Sa configuration
  (`data.resource`) est remplacée par un conteneur minimal écrit dans `conteneurs.mjs`, au
  format compilé relevé dans ce même fichier ; seule la variante `gtm-reel` garde la sienne.
- Page servie par interception Playwright sous `http://banc.test/`, snippet officiel de GTM en
  tête (`async`), `dataLayer.push({isWebView:false})` avant lui. Toute requête vers un autre hôte
  est coupée (`abort`) et consignée : aucun appel de mesure ne sort de la machine.
- Chrome stable (`channel: 'chrome'`), Playwright 1.65.0, contexte neuf à chaque passage.
  Playwright active `Runtime.enable` d'office : surcoût identique pour toutes les variantes.

## Partie A : comptes (`comptes.mjs`, sans bridage, sans fenêtre)

Chaque variable compte ses exécutions dans `window.__n`. Après `gtm.load` + 1 s, puis après
`dataLayer.push({event:'e1'})`, puis `{event:'e2'}`. Trois passages (résultat binaire attendu
identique aux trois).

| Cas | Montage | Attendu « cache par événement » (Google) | Attendu « à chaque citation » (billet) |
|---|---|---|---|
| A1 | balise HTML sur gtm.js, variable citée 3 fois | 1 | 3 |
| A2 | même balise, variable lue une fois dans une variable locale | 1 | 1 |
| A3 | variable dans la condition de 10 déclencheurs sur gtm.js | 1 | 10 |
| A4 | variable citée nulle part | 0 partout (si « toutes les variables » est faux), ≥ 1 par événement sinon | idem |
| A5 | variable dans la condition d'un déclencheur sur `e1` | 0 au chargement, 1 après `e1`, inchangé après `e2` | idem |
| A6 | variable dans la condition d'un déclencheur « tous les événements » (regex `.*`) | 1 par événement : autant que d'événements de la couche de données | idem |

Témoin positif du montage : `window.__lu` vaut `['ok','ok','ok']` en A1 et A2 ; `window.__t`
vaut 10 en A3, 1 en A4 et A5 (après `e1`). Attendu d'après l'essai de tri du 2026-12-11 (Chrome
159, archive de veille) et la lecture du code de gtm.js (`PA.prototype.evaluate` : aucun cache,
le tableau passé ne sert qu'à détecter une référence circulaire) : colonne du billet.

## Partie B : démarrage et clic (`serie.mjs`, bridé, en fenêtre)

Processeur bridé par CDP au taux qui amène l'indice de Lighthouse calculé dans la page à ~460
(`calibrage.mjs`, repris des autres bancs). Chrome en fenêtre (clôture des entrées Event Timing),
viewport 1 280 × 800, souris (pas de geste tactile). Page de 1 000 liens.

| Variante | Conteneur |
|---|---|
| `sans-gtm` | témoin : page sans gtm.js |
| `gtm-vide` | moteur seul, aucune balise |
| `gtm-ecouteur` | balise d'écoute des clics (`__cl`, posée par GTM dès qu'un déclencheur de clic existe) |
| `gtm-10-webview` | écouteur + 10 déclencheurs de clic dont la condition lit la variable `isWebView` du billet (fonction triviale), condition fausse : aucune balise ne part |
| `gtm-10-lit-page` | idem, variable qui parcourt les 1 000 liens et lit leur texte |
| `gtm-10-datalayer` | idem, variable de couche de données (`isWebView` poussée par la page), la parade du billet |
| `gtm-reel` | configuration publiée du conteneur (42 balises, dont GA4 et un serveur de balisage, coupés par le réseau) ; ses déclencheurs de clic visent des sélecteurs absents de la page |

Relevés par passage :
- **démarrage** : à `load` + 3 s, `Performance.getMetrics` (`ScriptDuration`, `TaskDuration`) ;
  somme des durées des scripts de Long Animation Frames dont la source est gtm.js ; plus longue
  tâche (LoAF `blockingDuration`) ;
- **clic** : trois clics sur `#action`, 700 ms d'écart ; pour chacun, entrée Event Timing `click`
  de son `interactionId` (observateur posé en tête, seuil 16 ms) : durée, délai d'entrée
  (`processingStart - startTime`), traitement (`processingEnd - processingStart`), présentation.
  Après les clics, compteur de la variable lu (complétude) ;
- **témoin de durée** : un clic sur `#temoin`, dont le gestionnaire occupe 50 ms (horloge
  murale) : traitement attendu entre 50 et 60 ms, sinon passage rejeté.

10 passages par variante, variantes alternées (départ décalé à chaque passage). Durées en médiane
[min, max] ; un écart ne s'écrit que si les plages ne se recouvrent pas.

Attendus écrits avant la série :
- démarrage : `gtm-vide` > `sans-gtm` (le moteur s'exécute même sans balise) ; `gtm-reel` >
  `gtm-vide` ;
- clic : `gtm-ecouteur` ≈ `gtm-vide` (écouteur seul, rien à évaluer) ; si GTM traite `gtm.click`
  de façon synchrone dans son écouteur (capture sur `document`, lu dans le code :
  `hd(C,"click",…,!0)`), le coût des déclencheurs tombe dans le traitement du clic ; sinon dans la
  présentation ; `gtm-10-lit-page` > `gtm-10-webview` ≈ `gtm-10-datalayer` ;
- complétude : 10 exécutions de la variable par clic pour `gtm-10-webview` et `gtm-10-lit-page`,
  sinon passage rejeté.

## Contrôles

- **Machine au repos** : médiane de quatre relevés de `top` (premier jeté) ≥ 85 % d'inactivité
  avant le calibrage et avant la série, sinon refus (`run.sh`) ; indice à ×1 ≥ 3 500.
- **Témoin de durée** et **complétude** ci-dessus ; un passage refusé est consigné, pas remplacé.
- **Version lancée** lue par le pilote et écrite avec les résultats ; empreinte de gtm.js recopiée.
- **Réseau** : liste des hôtes coupés consignée par passage.

## Limites connues

- Un seul moteur gtm.js, celui du 2026-12-11 ; Google le change sans version publique.
- Conteneurs minimaux écrits à la main au format compilé ; le conteneur réel tourne sur une page
  qui n'est pas la sienne, réseau coupé (ses balises qui chargent un script échouent tôt).
- Chrome seul ; souris, pas de tactile.

## Révisions après l'essai et le pilote (2026-12-11, avant la série)

- **Partie A, essai d'un passage** : résultats conformes à la colonne du billet. Le cas A6 compte 5
  exécutions au chargement pour 3 événements visibles dans `dataLayer` : GTM traite aussi deux
  événements internes, `gtm.init_consent` et `gtm.init`, qui n'y sont pas inscrits (noms relevés
  par la balise du cas, qui journalise `{{Event}}`). L'attendu de A6 devient : une exécution par
  événement traité, internes compris.
- **Partie B, pilote d'un passage à ×9** :
  - complétude : le clic témoin passe aussi par l'écouteur de GTM et ses déclencheurs ; 40
    exécutions attendues pour 4 clics, et non 30 pour 3 ;
  - témoin de durée : l'écouteur de clic de GTM (capture sur `document`) s'exécute dans le même
    envoi du clic que le gestionnaire du témoin ; son traitement vaut donc 50 ms plus celui des
    clics `#action`. Critère révisé : traitement du témoin moins la médiane du traitement des trois
    clics `#action`, entre 48 et 56 ms ;
  - le premier clic de chaque passage a une durée plus longue dans toutes les variantes, témoin
    `sans-gtm` compris (176 ms au pilote) : la synthèse compare le traitement des trois clics et la
    durée des clics 2 et 3 seulement.
- **Série interrompue** (`brut/serie-2026-12-11T09-02-interrompue`, journal seul) : arrêt au
  passage 3 sur une exception (`window.dataLayer` indéfini dans la page). Le lanceur consigne
  désormais un passage en exception comme rejeté, avec l'URL de la page, et poursuit la série.
- **Sans fenêtre** : les deux séries en fenêtre ont été interrompues par des interactions
  involontaires de l'utilisateur du poste, la fenêtre du banc prenant le premier plan à chaque
  passage. Le calibrage et la série tournent désormais sans fenêtre (`headless`, Chrome stable
  complet ; `FENETRE=1` rétablit la fenêtre). Pilote sans fenêtre de 2 passages à ×9
  (`brut/pilote-sans-fenetre`) : chaque clic a son entrée Event Timing `click`, le témoin sort à
  51 à 59 ms ; durées des clics 2 et 3 plus courtes qu'en fenêtre (16 à 24 ms contre 40 à 56 ms),
  la présentation n'étant pas la même : seules les séries sans fenêtre se comparent entre elles.
  Calibrage sans fenêtre : ×9 donne un indice de 439,5 (×8 : 516).
- **Critère du témoin, révisé au pilote sans fenêtre** : l'écart « témoin moins médiane des clics
  action » sortait à 47,3 ms quand le coût de GTM d'un clic variait de 7 à 14 ms. Critère retenu,
  tiré de la construction du témoin : traitement du témoin au moins égal à 50 ms (la boucle ne
  sort pas avant) et au plus 50 ms + le plus long traitement des clics `#action` + 6 ms.
- **Série refusée** (`brut/serie-2026-12-11T09-13-refusee-charge`) : la garde a refusé la série
  après le calibrage (76,5 à 79,2 % d'inactivité, un Chrome du poste à 73 % d'un cœur).

## Constats de la série (2026-12-11)

Série `brut/serie-2026-12-11T09-21`, sans fenêtre, taux ×9 (indice 434 au calibrage du même
lancement ; ×1 : 4 134,5). Gardes passées à 86,3 % avant le calibrage et 87,6 % avant la série,
après attente (relevés informatifs de `machine.txt` : 74,3 % au départ, Docker d'une autre session
à 150 %, et 82,6 % en fin de série). 70 passages sur 70 retenus ; partie A identique sur les trois
passages, colonne du billet partout. Chiffres : `RESULTATS.md` de la série, imprimé par
`synthese.py`.
