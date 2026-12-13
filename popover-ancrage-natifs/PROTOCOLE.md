# Protocole : Popover API, popovers imbriqués, ancrage CSS et repli

Questions, chacune portée par un fichier de test et sa page :

- `popover` : un popover ouvert passe-t-il au-dessus d'un bloc en `z-index` maximal depuis un parent en
  `overflow: hidden` ? Clic extérieur et Échap ferment-ils `auto`, `hint` et `manual` ? Où va le focus à l'ouverture,
  au Tab suivant, à Échap ? Que reçoit l'arbre d'accessibilité (`expanded`, `details`, rôle) pour `popovertarget`,
  `commandfor` et `showPopover({ source })` ? `interestfor` ouvre-t-il au survol ? Clic extérieur sur un `<dialog>`
  modal, avec et sans `closedby="any"`.
- `imbrique` : Échap depuis un sous-menu (popover `auto` imbriqué) : qui se ferme, où va le focus, avec et sans la
  parade par `beforetoggle` et `toggle`.
- `ancrage` : `top: anchor(bottom)`, repli `flip-block` en bas de fenêtre, comportement sans repli, suivi de l'ancre
  dans un conteneur qui défile.
- `repli` : menu placé par `position-area` sous `@supports`, et le même sans ancrage (popover centré par la feuille
  du navigateur) ; infobulle au survol par le script de repli.

## Montage

Pages statiques de `www/`, servies en local par `banc.mjs`. Playwright 1.65.0 : Chrome stable installé
(`channel: 'chrome'`), Firefox et WebKit de Playwright, sans fenêtre, 1 000 × 800. Les fichiers `tests-*.mjs` sont
ceux de la série d'octobre 2026 (Chromium 156, Chrome 155, WebKit 27.2 par Playwright 1.64.1, Firefox 153 installé
piloté par puppeteer-core), non publiée, que cette série rejoue telle quelle.

## Instruments

Styles et géométrie lus dans la page (`getBoundingClientRect`, `elementFromPoint`, `:popover-open`,
`document.activeElement`), clavier et souris du pilote, arbre d'accessibilité par
`Accessibility.getPartialAXTree` (Chrome seulement). Témoin de la couche supérieure : avant l'ouverture, le point
visé doit désigner le bloc couvrant.

## Limites

- WebKit de Playwright n'est pas Safari publié ; sous macOS, Tab n'y parcourt pas les boutons (réglage du système).
- Firefox est celui de Playwright, pas le Firefox installé.
- L'arbre d'accessibilité de Firefox et de WebKit n'est pas lu.
- Les relevés sont des états et des positions ; les deux délais de l'infobulle sont lus par tranches de 100 ms.

## Rejouer

```bash
npm i && npx playwright install firefox webkit
bash run.sh
```
