# Protocole : que dit Long Animation Frames d'un script tiers sans `crossorigin`, et d'un composant en iframe ?

Écrit le 2026-12-06, avant la série, puis complété le même jour après trois passages d'essai (non publiés, voir
« Essais ») qui ont changé la question 2. Essai précédent non publié : 2026-10-23, Chrome 152, page d'essai (fonction vide
et position -1 sans `crossorigin`, nom de fonction avec ; frame de 158 ms sans script côté parent pour un clic de
150 ms dans l'iframe), repris dans la fiche du wiki `script-tiers-dossier-de-preuve-pour-l-editeur`.

## Question

Un dossier de preuve adressé à l'éditeur d'un script tiers attribue chaque frame longue à un fichier et une fonction
par l'API Long Animation Frames (LoAF). Sous Chrome 159 :

1. un script d'une autre origine chargé **sans** `crossorigin` n'expose-t-il que son URL (fonction vide, position
   -1), et le même script chargé avec `crossorigin="anonymous"` et servi avec `Access-Control-Allow-Origin`
   expose-t-il le nom de sa fonction et sa position ?
2. un composant servi dans un iframe d'une autre origine apparaît-il dans la page parente, et où lire sa frame longue
   et son script : selon que l'iframe est d'un autre site (processus séparé quand les sites sont isolés) ou du même
   site (même processus que la page) ?

## Montage

- `banc.mjs` : trois serveurs locaux (ports choisis par le système, marqueur `/__banc`), réponses en
  `Cache-Control: no-store`. Origine A `http://127.0.0.1:<port>` sert les pages ; origine B
  `http://localhost:<port>` (autre site) sert le script « tiers » `tiers.js` et une page d'iframe ; origine C
  `http://127.0.0.1:<autre port>` (même site que A, autre origine) sert la même page d'iframe. B et C répondent avec
  `Access-Control-Allow-Origin: *`.
- `tiers.js` pose sur un bouton un écouteur `click` nommé `traiterClic` qui occupe le thread principal 150 ms.
- Cinq pages : `/sans` (`<script src=B/tiers.js>`), `/avec` (même balise avec `crossorigin="anonymous"`),
  `/meme-origine` (témoin : le même code servi par A), `/parent` (iframe de B, 300 × 200 px en haut à gauche, dont
  le bouton plein cadre lance la même tâche de 150 ms, script externe `iframe.js`), `/parent-meme-site` (même iframe
  servie par C).
- `cdp.mjs` : client CDP sans dépendance ; `chrome-headless-shell` 159.0.8154.59 (Chrome for Testing,
  `vendor/recuperer-chrome.sh`, empreinte contrôlée), navigateur et profil neufs à chaque passage, fenêtre de
  1 280 × 800. Clic réel par `Input.dispatchMouseEvent` au centre du bouton (pour l'iframe, au centre du cadre),
  puis lecture des entrées `long-animation-frame` de 100 ms ou plus (`PerformanceObserver`, `buffered: true`) dans la
  page, et dans l'iframe : par la session CDP de sa cible quand elle a son processus (`Target.setAutoAttach`), sinon
  par son contexte d'exécution dans la page (`Runtime.executionContextCreated`) ; le brut note le chemin suivi.
- Série principale avec `--site-per-process` (`ISOLATION=1`, défaut du lanceur) : chaque site dans son processus,
  comme Chrome de bureau. Série complémentaire `ISOLATION=0` : réglage par défaut de `chrome-headless-shell`, où
  l'iframe d'un autre site partage le processus de la page.
- 5 passages de chaque page. Banc de verdicts, sans durée publiée hors du seuil de 50 ms de LoAF : la charge du
  poste est relevée au départ et imprimée, pas gardée. Ports remplacés par `<port A>`, `<port B>` et `<port C>` dans le brut.
  `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Page | Frame de 150 ms ou plus | Script attribué | `sourceFunctionName` | `sourceCharPosition` |
|---|---|---|---|---|
| `/sans` | oui | `tiers.js` de B | vide | -1 |
| `/avec` | oui | `tiers.js` de B | `traiterClic` | 0 ou plus |
| `/meme-origine` (témoin) | oui | `tiers.js` de A | `traiterClic` | 0 ou plus |
| `/parent` (autre site), page parente, sites isolés | **non** (aucune frame) | sans objet | sans objet | sans objet |
| `/parent` (autre site), contexte de l'iframe, sites isolés | oui | `iframe.js` de B | `traiterClic` | 0 ou plus |
| `/parent-meme-site`, page parente | oui | aucun (`scripts` vide) | sans objet | sans objet |
| `/parent-meme-site`, contexte de l'iframe | **non** (aucune frame) | sans objet | sans objet | sans objet |
| `/parent`, sites non isolés (`ISOLATION=0`) | comme `/parent-meme-site` | | | |

## Témoins

- Le clic a bien eu lieu : compteur de clics à 1 dans la page (ou dans l'iframe).
- Page témoin `/meme-origine` : nom de fonction lisible (sans quoi l'instrument, pas l'origine, masquerait le nom).

## Essais (2026-12-06, non publiés)

Premier essai, réglage par défaut de `chrome-headless-shell` : `/sans`, `/avec`, `/meme-origine` conformes aux
attendus ; `/parent` : frame de 151 ms sans script dans la page parente, comme attendu, mais **aucune** frame dans
l'iframe (lue par son contexte : elle partageait le processus de la page). Deuxième essai avec `--site-per-process` :
l'inverse, aucune frame côté parent, frame de 151 ms attribuée à `traiterClic` de `iframe.js` dans l'iframe. Troisième
essai avec l'iframe de même site ajoutée : même résultat que sans isolation. D'où la question 2 réécrite, la page
`/parent-meme-site`, les deux séries et les attendus ci-dessus, qui reprennent ces essais.

## Limites

- Chrome seul : LoAF n'existe que dans Chromium. `chrome-headless-shell`, pas Chrome de bureau : l'isolation de
  Chrome de bureau est reproduite par `--site-per-process`, pas observée.
- « Même site » ici = même hôte, ports différents ; un sous-domaine du site (même domaine enregistrable) est aussi du
  même site, non testé.
- Un seul type de déclencheur (écouteur d'événement) ; minuteurs et promesses ne sont pas testés.
