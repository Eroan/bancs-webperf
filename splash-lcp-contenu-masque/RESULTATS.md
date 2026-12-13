# Résultats : préchargeur plein écran et LCP

Série `serie-p3.json` du 2026-12-13, 3 passage(s) par moteur, Playwright 1.65.0 ; préchargeur retiré 1500 ms après `load`.

Moteurs lancés : chrome 159.0.8154.58, firefox 159.0, webkit 27.2.

Relevés : 54. Témoins : conformes. Chaque valeur est identique d'un passage à l'autre.

Cas : `recouvert` (voile `position: fixed` par-dessus un contenu rendu) ; `opacity`, `visibility`, `display` (contenu masqué par `opacity: 0`, `visibility: hidden` ou `display: none` jusqu'au retrait du préchargeur).

## Dernière entrée `largest-contentful-paint`, selon la façon dont le préchargeur cache le contenu

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `recouvert` | H1#titre, avant la sortie du splash | H1#titre, avant la sortie du splash | H1#titre, avant la sortie du splash |
| `opacity` | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash |
| `visibility` | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash |
| `display` | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash | H1#titre, après la sortie du splash |

## Script du préchargeur en échec (appel d'une fonction absente avant le retrait)

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `splash encore présent 1,5 s après l'instant prévu de sa sortie` | true (erreur de page : oui) | true (erreur de page : oui) | true (erreur de page : oui) |

## Relevé des indicateurs de chargement et de leur profondeur sous `<body>`

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `indicateurs et profondeur pendant le splash` | div#splash.preloader : 0 ; div.spinner : 1 ; span.spinner-bouton : 8 ; svg.icone-loading : 1 | div#splash.preloader : 0 ; div.spinner : 1 ; span.spinner-bouton : 8 ; svg.icone-loading : 1 | div#splash.preloader : 0 ; div.spinner : 1 ; span.spinner-bouton : 8 ; svg.icone-loading : 1 |
