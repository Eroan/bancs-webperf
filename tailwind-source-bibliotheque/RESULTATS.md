# Résultats : `@source` déclaré par une bibliothèque installée sous `node_modules`, Tailwind CSS 4.3.5

Série du 2026-12-13, CLI `@tailwindcss/cli` 4.3.5. La bibliothèque fictive, présente seulement sous `projet/node_modules/`, porte une feuille `index.css` qui déclare `@source './components'` ; son composant emploie deux utilitaires que le site n'emploie pas.

Témoins : conformes.

| Feuille d'entrée | Utilitaire du site généré (témoin) | Utilitaires de la bibliothèque générés | CSS produit (octets) |
|---|---|---|---|
| defaut, sans la bibliotheque | oui | non | 4674 |
| defaut, feuille de la bibliotheque importee | oui | oui | 4843 |
| source(none) et @source du site, feuille de la bibliotheque importee | oui | oui | 4843 |
| source(none), @source du site et @source not du dossier de la bibliotheque | oui | non | 4674 |
| source(none) et @source du site, sans la bibliotheque | oui | non | 4674 |

Feuilles d'entrée :

- defaut, sans la bibliotheque :

```css
@import "tailwindcss";
```

- defaut, feuille de la bibliotheque importee :

```css
@import "tailwindcss";
@import "bibliotheque-banc/index.css";
```

- source(none) et @source du site, feuille de la bibliotheque importee :

```css
@import "tailwindcss" source(none);
@source "./page.html";
@import "bibliotheque-banc/index.css";
```

- source(none), @source du site et @source not du dossier de la bibliotheque :

```css
@import "tailwindcss" source(none);
@source "./page.html";
@import "bibliotheque-banc/index.css";
@source not "../node_modules/bibliotheque-banc/components";
```

- source(none) et @source du site, sans la bibliotheque :

```css
@import "tailwindcss" source(none);
@source "./page.html";
```
