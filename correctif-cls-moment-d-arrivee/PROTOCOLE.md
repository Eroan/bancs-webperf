# Protocole : un correctif de décalage arrive-t-il à temps ?

Questions :

1. La même règle `aspect-ratio` corrige-t-elle un décalage selon le moment où elle arrive : dans la feuille de la page,
   par un script d'initialisation, juste après `load`, ou une seconde après la fin du défilement ?
2. Que devient le décalage quand la hauteur réservée est trop courte (`min-height: 180px`) ?
3. Que rend un relevé arrêté dès que le titre de la section est visible, sans attendre l'image ?

## Montage

`banc.mjs` sert une page : un titre, un bloc image vide (hauteur 0), deux liens, un pied de page. Une image de 640 x 480
est ajoutée au bloc par script, au moins 2 s après la fin du défilement (position « bas », bloc sous la ligne de
flottaison) ou après le premier rendu (position « haut », bloc visible d'emblée). Chrome stable installé, par
Playwright 1.65.0, sans fenêtre, 390 x 844, un contexte neuf par passage. Défilement par la molette, 17 pas de 100 px.
Le cas `feuille-construite` exécute `publie/regle-avant-premier-rendu.js` tel quel : c'est l'extrait publié au wiki.

## Attendus, écrits avant la série

| Cas | Correctif | Attendu |
|---|---|---|
| `temoin` (bas, haut) | aucun | CLS au-dessus de 0,1 |
| `ecourte` (bas) | aucun, relevé arrêté au titre visible | CLS 0 |
| `tardif` (bas) | règle posée 1 s après la fin du défilement | CLS du témoin, décalage avant l'arrivée de l'image |
| `apres-load` (bas) | règle posée juste après `load`, avant le défilement | 0 (bloc hors écran) |
| `apres-load` (haut) | même injection, bloc visible | CLS du témoin, décalage avant l'arrivée de l'image |
| `initialisation` (bas, haut) | balise `<style>` posée par script d'initialisation | 0 |
| `feuille-construite` (bas, haut) | extrait publié, par script d'initialisation | 0 |
| `feuille` (bas, haut) | règle dans la feuille de la page | 0 |
| `min-height` (bas) | `min-height: 180px` dans la feuille | entre 0 et 0,1, liens encore déplacés |

Un banc de tri de la même page, passé avant celui-ci, avait déjà donné ces sens pour tous les cas sauf
`feuille-construite`, ajouté ici.

## Instruments

Entrées `layout-shift` relevées par un observateur posé avant tout script : valeur, `hadRecentInput`, sources. Le CLS
est la somme des entrées sans `hadRecentInput` (un seul décalage par passage, donc une seule fenêtre de session).
« Déplacement visible » : écart vertical du bloc des liens dans les sources de ces entrées. À côté de chaque mesure,
le ratio calculé du bloc et la présence de l'image prouvent que le cas a bien eu lieu. `synthese.py` sort en erreur
sur un écart à l'attendu, un passage incomplet ou un relevé qui varie.

## Limites

- Chrome seulement : l'API Layout Instability n'est exposée ni par Firefox ni par Safari.
- Fenêtre étroite sans `isMobile` : l'émulation mobile marque `hadRecentInput` au chargement
  (banc `cls-hadrecentinput-emulation-mobile`).
- Page d'essai : les valeurs de CLS dépendent de sa géométrie, seul le classement des cas se transpose. Sans image, les
  marges du titre et des liens fusionnent à travers le bloc vide : le déplacement dépasse donc un peu la hauteur de
  l'image.
- Aucune durée n'est publiée.

Idée des cas `tardif`, `min-height` et `ecourte` : Ivailo Hristov, Web Performance Calendar 2026
(https://calendar.perfplanet.com/2026/fix-me-fix-me-not-debugging-cls-with-ai-agents/). Page et code écrits par l'agence.

## Rejouer

```bash
npm i && bash run.sh
```
