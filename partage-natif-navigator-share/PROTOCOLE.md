# Protocole : bouton de partage natif, copie du lien et liens de repli

Question : un bouton de partage en `navigator.share()`, complété par une copie du lien et des liens ordinaires, tient-il
dans chaque situation : navigateur sans l'API, panneau fermé, partage refusé, copie refusée, page en HTTP, iframe,
JavaScript coupé ?

## Montage

`pages/partage.html` et `pages/partage.js` sont le composant publié. `banc.mjs` le sert sur une origine fictive en HTTPS
(routes de Playwright) dans Chrome stable, Firefox et WebKit sans fenêtre, et relève l'état visible après un vrai clic.
Aucune durée n'est mesurée.

## Instruments

- Présence de l'API : relevée sans doublure, dans chaque moteur.
- Partage accepté, annulé, déjà ouvert, refusé : `navigator.share` et `canShare` sont remplacés par une doublure qui
  rend l'issue voulue ; le panneau du système n'est jamais ouvert.
- Copie acceptée ou refusée : `navigator.clipboard` remplacé de même.
- Appel sans geste, et appel 8 s après le clic : vraie API, lancée par un script de la page. `page.evaluate()` de
  Playwright accorde lui-même une activation : l'appel fait par cette voie passait (premier essai, écarté).
- `synthese.py` porte les attendus et refuse la série si l'un manque.

## Limites

- Aucun essai du panneau réel sur un téléphone. Le WebKit de Playwright n'est pas Safari.
- Firefox sur ordinateur n'a pas l'API sans réglage caché ; Firefox pour Android n'est pas testé.

## Rejouer

```bash
npm ci && npx playwright install firefox webkit && bash run.sh
```
