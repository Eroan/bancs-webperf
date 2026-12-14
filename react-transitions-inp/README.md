# Transitions React et INP : ce que `startTransition` et `useDeferredValue` retirent, et ce qu'ils laissent

Protocole, attendus et lecture des écarts : [`PROTOCOLE.md`](PROTOCOLE.md). Résultats :
`brut/serie-*/RESULTATS.md` (imprimé par `synthese.py`).

Rejeu du billet « What startTransition can and can't do for INP » (Tejas Kumar, Web Performance
Calendar, 2026-12-13). La page de la liste (`page/`) reprend celle de son dépôt
[`TejasQ/react-transitions-inp`](https://github.com/TejasQ/react-transitions-inp) (commit `69f736f`,
licence MIT, © 2026 Tejas Kumar), avec des ajouts signalés en tête de fichier. Le volet chargement
mesure le composant React du banc [`composant-interactif-frameworks/`](../composant-interactif-frameworks/)
(même source, fichier construit identique) face au même composant rendu par `flushSync`.

```bash
npm install
bash run.sh 20 10 10      # construction, garde de repos, calibrage, séries, synthèse (~40 min), Chrome sans fenêtre
bash relancer-serie.sh brut/serie-<date> prod 20   # relance d'une seule série dans un dossier existant
```

- `construire.mjs` : quatre fichiers (`dist/`), empreintes dans `brut/serie-*/SHA256SUMS-dist`.
- `banc.mjs` : séries `serie`, `traces` et `chargement`, CDP brut (`cdp.mjs`), serveur local
  (`serveur.mjs`, port libre).
- `calibrage.mjs` : taux de bridage qui amène l'indice de Lighthouse vers 460, sans fenêtre.
- Traces : `brut/serie-*/traces/*.json.gz` (build de profilage, pistes de React lisibles dans le
  panneau Performance de Chrome), `brut/serie-*/chargement-traces-traces/`.

Code du banc : licence MIT du dépôt. Code repris de `TejasQ/react-transitions-inp` (`page/App.jsx`,
`page/main.jsx`, feuille et sonde de `serveur.mjs`) : licence MIT de son auteur, reproduite en entier dans
[`page/LICENSE-react-transitions-inp`](page/LICENSE-react-transitions-inp).
