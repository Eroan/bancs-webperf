# Protocole : réduire la feuille de Bootstrap

## Question

Que gagne-t-on à ne compiler que les composants employés, ou à passer PurgeCSS, et que perd-on des classes posées par script ?

## Méthode

- Bootstrap 5.3.9 ; Sass partiel (`partiel.scss`) compilé par sass 1.69.7 ; PurgeCSS 9.1.0 sur `page.html` et `page.js` ; tout est minifié par Lightning CSS, sauf la feuille d'origine, déjà minifiée.
- Le script de la page pose une classe écrite entière (`show`) et une classe composée (`alert-${type}`).
- Poids : octets et gzip de niveau 9.

## Témoins

- `btn-primary`, écrite dans le HTML, reste dans toutes les feuilles.
- `carousel`, absente de la page, disparaît de toutes les sorties de PurgeCSS.
