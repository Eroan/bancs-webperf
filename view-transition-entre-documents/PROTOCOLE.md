# Protocole : transition de vue entre deux documents

Questions :

1. Sur la page d'arrivée d'une navigation entre deux documents de même origine, `pagereveal` est-il émis, et
   porte-t-il un `viewTransition` ?
2. Faut-il que les deux pages portent `@view-transition { navigation: auto }`, ou une seule suffit-elle ?
3. Que devient la transition quand deux éléments de la page d'arrivée portent le même `view-transition-name` ?
4. Et quand la page d'arrivée est d'une autre origine ?

## Montage

`banc.mjs` ouvre deux serveurs locaux (deux ports, donc deux origines). La page de départ porte un lien que le
pilote clique ; la page d'arrivée note dans un script de tête si `pagereveal` a eu lieu, s'il porte un
`viewTransition`, et l'issue de ses promesses `ready` et `finished`. Chrome stable installé, Firefox et WebKit de
Playwright 1.65.0, sans fenêtre, contexte neuf par cas, lecture 1,5 s après `load`.

## Instruments

Valeurs lues sur la page d'arrivée. Témoins, dans chaque moteur qui expose `onpagereveal` : une transition dont
`ready` est tenue entre deux pages inscrites, aucune transition quand aucune page n'est inscrite. `synthese.py`
sort en erreur si un témoin échoue, si aucun moteur n'expose l'événement ou si un relevé varie.

## Limites

- WebKit de Playwright, pas Safari ; Firefox de Playwright, antérieur à la version qui prend en charge ces
  transitions, pas le Firefox installé.
- Sans fenêtre : la transition n'est pas observée à l'écran, seules ses promesses le sont.
- Navigation par clic sur un lien ; ni retour arrière, ni envoi de formulaire, ni prerender.

## Rejouer

```bash
npm i && npx playwright install firefox webkit && bash run.sh
```
