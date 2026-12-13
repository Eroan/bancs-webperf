# Protocole : icône CSS masquée sur un pseudo-élément

Question : une icône monochrome posée en CSS (pseudo-élément vide, `background-color: currentColor`, découpé par
`mask`) se comporte-t-elle comme attendu dans Chrome, Firefox et WebKit sur sept points que la feuille de style seule
ne dit pas ?

1. **Taille dans un bouton flex** : `width: 1em; aspect-ratio: 1` contre `width` et `height`, avec et sans
   `flex: none`, libellé court ou long ; même règle dans une grille et dans un bloc.
2. **Repli du masque** : `mask: var(--absente)` contre `mask: var(--absente, linear-gradient(#0000, #0000))`.
3. **Data-URL** : dièse brut dans le SVG, SVG sans `xmlns`.
4. **Icône en fichier** : même origine, fichier en 404, autre origine sans puis avec `Access-Control-Allow-Origin`.
5. **`summary::marker`** : `mask`, `width`, `height` et `background-color` y sont-ils appliqués ?
6. **URL relative dans une propriété personnalisée** : non enregistrée, puis enregistrée par `@property` sous cinq
   syntaxes, valeur posée sur `:root` ou par `initial-value` ; répertoire où le fichier est demandé.
7. **Couleurs forcées** : fond de l'icône sans réglage, avec `forced-color-adjust: none`, avec
   `preserve-parent-color`, et avec `preserve-parent-color` quand le pseudo-élément déclare sa propre `color`.

## Montage

- `serveur.mjs` : deux origines locales. A (`127.0.0.1`) sert les pages `/p/…`, les feuilles `/css/jetons/…` et
  `/css/composants/…`, et la même icône SVG (un triangle qui couvre la moitié du carré) pour tout chemin en `.svg`,
  sauf `/absente/…` (404). B (`localhost`) sert l'icône sous `/sans/` (sans en-tête CORS) et sous `/avec/`
  (`Access-Control-Allow-Origin: *`). Chaque requête est journalisée.
- `banc.mjs` : Playwright 1.65.0, Chrome stable installé (`channel: 'chrome'`), Firefox et WebKit de Playwright, sans
  fenêtre, fenêtre de 800 × 600, densité 1. Un contexte neuf par page, 500 ms d'attente après `load`.

## Instruments

- **Styles calculés** : `getComputedStyle(élément, '::before')` (taille, fond).
- **Pixels** : capture de la boîte de l'élément, décodée dans la page (`createImageBitmap`, `canvas`) ; part de pixels
  dont la moyenne des trois canaux est sous 128. Témoins sur chaque moteur : carré plein = 1, carré transparent = 0,
  icône en data-URL entre 0,4 et 0,6. Sans ces témoins conformes, `synthese.py` sort en erreur.
- **Journal du serveur** : répertoire de la requête vers `i-<cas>.svg` ; en-têtes `Sec-Fetch-Mode` et `Origin` des
  requêtes vers l'autre origine.

## Limites

- Les couleurs forcées sont celles que Playwright émule (`forcedColors: 'active'`), pas le mode contraste élevé d'un
  système : le fond de page et la couleur de texte restent ceux de la page. WebKit n'implémente pas
  `forced-color-adjust` ; sa colonne sert de témoin.
- WebKit de Playwright n'est pas Safari publié.
- Aucune durée n'est mesurée : pas de garde de repos de la machine dans `run.sh`.
- Chaque cas est rejoué trois fois par moteur ; `RESULTATS.md` signale toute valeur qui varie d'un passage à l'autre.

## Rejouer

```bash
npm i && npx playwright install firefox webkit
bash run.sh            # PASSAGES=3 par défaut ; MOTEURS=chrome,firefox pour restreindre
```
