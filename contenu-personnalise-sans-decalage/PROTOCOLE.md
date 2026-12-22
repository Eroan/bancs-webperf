# Protocole : insérer un contenu personnalisé au-dessus du premier écran sans décaler la page

Écrit le 2026-12-22, après un banc de tri et un passage pilote, avant la série. Point de départ : « Web Personalisation
above the fold without the Layout Shift cost » (Ian Duffy, Web Performance Calendar, 2026-12-21), qui retient le premier
rendu par `<script async blocking="render">` pour un bloc « recherches récentes » lu dans `localStorage`. Le billet ne
publie pas de mesure ; son code n'est pas repris ici.

## Question

Un bloc rempli depuis `localStorage`, placé avant la bannière, décale-t-il la bannière après le premier rendu, et de
combien le premier rendu est-il retenu, selon la façon de l'insérer et selon le moteur ?

## Cas

Définis dans `serveur.mjs` (`CAS`), avec l'attendu de chacun par moteur. Script externe servi à 300 ms, donnée réseau à
500 ms de plus, `no-store` partout. « neuf » : visiteur sans rien dans `localStorage`.

- `temoin-vide` : aucun bloc (témoin négatif) ; `async` : script `async` simple (témoin positif du décalage) ;
- `async-blocking`, `defer-blocking` : même script avec `blocking="render"` (l'article montre `async`, sa démo `defer`) ;
- `en-ligne` : extrait publié `publie/en-ligne.html`, script juste après la zone vide ;
- `reserve` : extrait publié `publie/reserve.html`, hauteur réservée depuis le `<head>`, contenu par script `async` ;
- `module-await-fetch`, `module-import-json` : module `blocking="render"` qui attend un `fetch()` avant de définir
  l'élément, ou qui importe la même donnée par `import … with { type: 'json' }` ;
- `corps-tardif/querySelector`, `corps-tardif/element` : corps du document envoyé à 600 ms, donc après le script ; script
  classique qui cherche la zone, ou élément personnalisé.

## Mesure

Playwright 1.65.0, sans fenêtre : Chrome installé, Firefox et WebKit de Playwright, contexte neuf par chargement, 1000 ×
700, aucun bridage. Une sonde `requestAnimationFrame` relève le haut de la bannière à chaque image : il y a décalage quand
la valeur change après le premier rendu (FCP). Elle vaut dans les trois moteurs, l'API Layout Instability n'existant que
dans Chromium, où le CLS est relevé en plus. Série : 5 passages.

Les FCP servent à dire si le premier rendu attend le script (plancher de 300 ou 800 ms) ou non (sous 300 ms) ; ils ne se
comparent pas entre eux à la milliseconde.

## Critères

`synthese.py` sort en 1 si un cas s'écarte de son attendu (décalage, bloc affiché, plancher ou plafond du FCP), si une
page lève une erreur, ou si une entrée piégée de `localStorage` donne un autre nombre de liens que prévu.

## Limites

- Firefox 159.0 de Playwright ne connaît pas `blocking="render"` : ses cas `blocking` montrent le repli d'un navigateur
  sans l'attribut. Firefox 162, qui l'active, n'est pas testé.
- WebKit de Playwright n'est pas Safari.
- Le stockage bloqué est simulé par un accès à `localStorage` qui lève `SecurityError`.
- Page locale minimale : les durées montrent un ordre, pas le gain sur un site réel.
