# Protocole : composants au clavier, dans trois moteurs

## Questions

1. Carte cliquable : un lien étendu par `::after` laisse-t-il un bouton interne cliquable ? Un `span role="link"` réagit-il au clic du milieu ?
2. Case radio stylée et `dialog` : où entre et où sort la touche Tab, où revient le focus après Échap, que dit axe-core d'un dialogue sans nom ?
3. Lien d'évitement : où va le focus après Entrée, avec et sans `tabindex="-1"` sur la cible, avec une cible absente, avec un lien en `display: none` ?
4. Tiroir de menu fermé, caché par `transform` seul, avec `aria-hidden`, `visibility: hidden` ou `inert` : ses liens reçoivent-ils encore le focus, et axe-core le voit-il ?
5. Contour : que reste-t-il d'un `box-shadow` et d'un `outline` transparent en couleurs forcées ? Effet d'un `tabindex` positif, d'une touche Tab interceptée.
6. Message de statut : le focus reste-t-il en place, un message répété produit-il un changement, quelles régions Chrome expose-t-il ?

## Attendus (écrits avant la série)

- Un `z-index` sur le bouton le rend cliquable au-dessus du lien étendu ; sans lui, le clic suit le lien.
- `transform` et `aria-hidden` laissent les liens dans le parcours ; `visibility` et `inert` les en sortent. axe-core ne signale que le cas `aria-hidden`.
- `box-shadow` est à `none` en couleurs forcées.
- Une région en `display: none` n'est pas exposée.

## Méthode

Pages locales servies par interception de requête (`http://banc.test/`), sans réseau. Chrome installé, Firefox et WebKit de Playwright, sans fenêtre.
Souris et clavier du pilote. Sous WebKit la touche de parcours est `Alt+Tab`, réglage par défaut de Safari. Noms et régions lus par
`Accessibility.getFullAXTree` et `getPartialAXTree`, Chrome seulement. Aucune durée n'est mesurée.

`arrets.mjs` rejoue deux extraits publiés dans le wiki : la liste des arrêts de tabulation hors de l'écran, sur les quatre tiroirs, et le lien d'évitement sorti par
le haut (Chrome seulement ; attendu : `t1`, `t2`, `t3` pour `transform` et `aria-hidden`, rien ailleurs).

## Témoins

Bouton de la carte cliqué, contour natif présent, tiroir `transform` atteint par Tab : `synthese.py` sort en erreur si l'un manque.

## Limites

Aucun lecteur d'écran n'a été lancé : une région exposée n'est pas une annonce entendue. WebKit de Playwright n'est pas Safari. Les couleurs forcées
sont émulées, pas celles de Windows.
