# Protocole : le chargeur AwpIntersectionLoader charge-t-il le script d'un composant à l'approche, et seulement alors ?

Écrit le 2026-12-06, avant la série ; un passage d'essai du même jour (non publié) a validé le montage, sans changer
les attendus. Contrôles précédents non publiés : 2026-09-23 (Chrome, DevTools) et 2026-10-23
(Chrome 155), repris dans la fiche du wiki `scripts-charger-a-l-approche-du-composant`.

## Question

Le chargeur de l'agence (`awp-intersection-loader.js`, MIT, copie exacte du snippet du wiki au commit `bd9f77d`,
empreinte SHA-256 `a4ce952a97f8c9eb2314cfe81f6d97e5d4be2435a571027e6068c63c94c2a67f`) remplace chaque
`<script type="delay/intersectionload" data-target="…">` par un vrai script quand sa cible approche du viewport
(`rootMargin: '200px 0px'`, seuil 0). Sous Chrome 159, la fiche dit-elle vrai sur :

1. la marge : cible à 190 px sous le bas de la fenêtre chargée, à 210 px non, page immobile ;
2. le seuil 0 : une cible de 20 000 px de haut chargée quand elle entre dans la marge ;
3. l'ordre : deux scripts externes exécutés dans l'ordre du document (le lent, 500 ms, avant le rapide qui en dépend),
   le script en ligne exécuté dès son insertion, l'événement `<sélecteur>-loaded` émis par script externe avec
   `detail.src` ;
4. le nonce : sous une CSP `script-src 'nonce-…'` servie en en-tête, les scripts différés qui portent le nonce
   s'exécutent ; l'attribut `nonce` lu sur l'élément est vide une fois connecté ;
5. la cible absente : aucun téléchargement ?

## Montage

- `banc.mjs` : un serveur local (port choisi par le système, marqueur `/__banc`), réponses en
  `Cache-Control: no-store`, requêtes comptées par chemin ; `lent.js` répond après 500 ms. Chaque page charge le
  chargeur en `defer` et journalise dans `window.journal`.
- Pages (`body` sans marge, fenêtre de 1 280 × 800 par `Emulation.setDeviceMetricsOverride`) :
  - `/marge?e=190`, `/marge?e=210` : espace de `100vh + e px`, cible de 400 px, 3 000 px après ; script différé
    `marge-<e>.js` ; lecture 3 s après `load`, sans défilement.
  - `/grande` : espace de `100vh + 1 000 px`, cible de 20 000 px ; script différé `grande.js` ; lecture 3 s après
    `load` (attendu : rien), puis `window.scrollTo(0, 900)` (haut de la cible à 100 px sous la fenêtre, dans la marge),
    lecture 3 s après.
  - `/ordre` : cible en haut de page ; `lent.js` (pose `window.lib`), `rapide.js` (note si `window.lib` existe), un
    script en ligne qui écoute `#c-loaded`.
  - `/nonce` : en-tête `Content-Security-Policy: script-src 'nonce-<valeur fixe>'` ; chargeur, `nonce.js` et un
    script en ligne différés avec le nonce ; `sans-nonce.js` différé sans nonce (témoin de la CSP) ; violations
    relevées par `securitypolicyviolation`.
  - `/absente` : script différé `absente.js` dont la cible n'existe pas ; lecture 3 s après `load`.
- `cdp.mjs` : client CDP sans dépendance (copie de `resource-hints-ecarts/cdp.mjs`) ; `chrome-headless-shell`
  159.0.8154.59 (Chrome for Testing, `vendor/recuperer-chrome.sh`, empreinte contrôlée), navigateur et profil neufs à
  chaque passage, onglet neuf par page.
- 5 passages. Banc de verdicts, sans durée publiée : la charge du poste est relevée au départ et imprimée, pas
  gardée. Port remplacé par `<port>` dans le brut. `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Cas | Attendu |
|---|---|
| `/marge?e=190` | `marge-190.js` demandé une fois |
| `/marge?e=210` | `marge-210.js` jamais demandé |
| `/grande`, avant défilement | `grande.js` jamais demandé |
| `/grande`, après défilement | `grande.js` demandé une fois |
| `/ordre` | journal : `inline` d'abord, `lent` avant `rapide:lib` (jamais `rapide:sans-lib`), deux événements `#c-loaded` dont `detail.src` finit par `lent.js` puis `rapide.js` |
| `/nonce` | `nonce.js` et le script en ligne exécutés ; attribut `nonce` lu vide ; `sans-nonce.js` refusé (une violation, aucune requête) ; aucune autre violation |
| `/absente` | `absente.js` jamais demandé |

## Témoins

- Page servie une fois par cas et chargeur demandé une fois par page.
- `/marge` : `scrollY` à 0 à la lecture (page immobile).
- `/nonce` : la CSP est appliquée (le témoin sans nonce est refusé).

## Limites

- Chrome seul ; Safari (repli `setTimeout`, sans `requestIdleCallback`) et Firefox non testés.
- Page immobile pour la marge : en défilement continu, la marge effective est plus courte (la fiche cite ~160 px),
  non mesurée ici.
- Le plafond de 2 s de `requestIdleCallback` sur un thread principal occupé n'est pas testé.
