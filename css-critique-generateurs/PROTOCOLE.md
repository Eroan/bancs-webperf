# Protocole : CSS critique d'une même page par trois générateurs

## Question

Sur une page Bootstrap, que pèse le CSS critique de critical (moteurs statique et de rendu) et de Beasties, et peint-il le premier écran comme la feuille entière ?

## Méthode

- Page unique écrite par `banc.mjs` (barre de navigation, bandeau, 12 cartes, tableau, formulaire, accordéon), feuille `bootstrap.min.css` 5.3.9.
- critical : moteur statique sans repère de pli, puis moteur de rendu aux dimensions 375 × 800 et 1 440 × 900. Beasties : réglages par défaut.
- critical et la mesure pilotent le Chrome installé (`channel: 'chrome'`), à la place du Chromium que critical lancerait seul : il n'a pas d'option de navigateur.
- Chaque CSS remplace la feuille ; la position et la taille des éléments du premier écran (800 px) sont comparées au rendu avec la feuille entière, à 375, 768, 1 280 et 1 440 px. Écart : plus d'un pixel.
- Aucune durée n'est citée.

## Témoins

- La feuille entière ne donne aucun écart.
- Le CSS du moteur de rendu, règles `.container` neutralisées, en donne.

## Limites

Une seule page, un seul framework : l'ordre de grandeur se transpose, pas le chiffre. Penthouse n'est pas essayé (dernière version de mai 2022).
