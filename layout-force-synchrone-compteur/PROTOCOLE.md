# Protocole : mises en page forcées, compteur et Long Animation Frames

Questions :

1. Combien de mises en page Chrome fait-il pour une boucle qui, sur 500 éléments, écrit une classe puis lit
   `offsetHeight`, et pour ses deux corrections (lectures groupées d'abord, écritures groupées d'abord) ?
2. L'API Long Animation Frames distingue-t-elle ces trois cas par `forcedStyleAndLayoutDuration` du script, et quels
   champs de style et de mise en page l'entrée de trame et l'entrée de script exposent-elles ?
3. Firefox et WebKit rapportent-ils des entrées `long-animation-frame` ?

## Montage

- `page.html` : 500 `div` de 10 px de haut, 20 px avec la classe `open` ; les trois variantes et un témoin sans
  écriture ni lecture ; la même variante jouée dans une tâche prolongée de 80 ms d'attente active, pour que la trame
  dépasse 50 ms et soit rapportée.
- `banc.mjs` : Playwright 1.65.0, Chrome stable installé (`channel: 'chrome'`), sans fenêtre ; Firefox et WebKit de
  Playwright pour la seule question 3. Une page neuve par variante.

## Instruments

- **Compteur `LayoutCount`** (`Performance.getMetrics` du protocole DevTools), lu avant la variante puis après deux
  `requestAnimationFrame` : il additionne les mises en page forcées dans le script et celle, ordinaire, de l'image
  suivante quand la variante laisse la mise en page à refaire. Lu aussitôt après le script, il dépendrait de l'instant
  où cette image est produite. Témoin : la variante `aucune` doit donner 0.
- **Somme des hauteurs lues** : 5 000 quand la lecture précède l'écriture (500 × 10 px), 10 000 quand elle la suit.
- **Long Animation Frames** : `PerformanceObserver` de type `long-animation-frame` ; pour le script du banc,
  `forcedStyleAndLayoutDuration` nul ou non nul ; présence des champs par l'opérateur `in`.

## Limites

- Aucune durée n'est publiée : seuls des compteurs, des présences de champs et « nul ou non nul ».
- Le compteur ne sépare pas une mise en page forcée d'une mise en page d'image : c'est `forcedStyleAndLayoutDuration`
  qui le fait.
- Chrome seulement pour les questions 1 et 2 (compteur du protocole DevTools, API propre à Chromium).

## Rejouer

```bash
npm i && npx playwright install firefox webkit
bash run.sh            # PASSAGES=3 par défaut
```
