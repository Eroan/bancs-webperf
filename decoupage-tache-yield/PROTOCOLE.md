# Protocole : découper une tâche longue avec `yieldToMain`

Question : un clic donné pendant un traitement de 600 ms (300 éléments de 2 ms, durée tenue par `performance.now()`)
attend combien de temps, et combien le traitement s'allonge-t-il, selon qu'on ne cède jamais la main, après chaque
élément (`scheduler.yield()` ou `setTimeout`), ou par budget de temps (50 ou 16 ms) ?

`extrait.js` est le code publié au wiki, exécuté tel quel. Clic réel du pilote 150 ms après le départ ; attente =
`performance.now()` à l'entrée d'un écouteur en capture sur `window`, moins `event.timeStamp`. Contexte neuf et ordre
des variantes décalé à chaque passage.

Attendus : attente proche du reste du traitement sans découpage ; au plus un budget et un élément avec découpage ;
`setTimeout` après chaque élément plus long au total (4 ms minimum après cinq minuteurs imbriqués, spécification HTML).

Limites : machine partagée (les durées tenues par l'horloge y résistent, les maximums non), processeur non bridé.
Rejouer : `npm i && bash run.sh`.

## Attendus manqués

- **WebKit, budget de 50 ms** : l'attente dépasse un budget (voir `RESULTATS.md`). La suite posée par `setTimeout` passe
  devant le clic en attente ; cause non isolée. Le budget par défaut d'`extrait.js` a été abaissé de 50 à 16 ms après la série ;
  la page passe toujours le budget en argument, les mesures n'en dépendent pas.
- **Chrome, budget de 50 ms** : des tâches longues subsistent, le contrôle ayant lieu après l'élément qui dépasse.
- **Firefox, traitement d'un bloc** : attente relevée nulle alors que le fil est occupé. L'horodatage de l'événement n'y donne
  pas l'instant du geste dans ce montage ; les attentes de Firefox ne sont donc pas exploitées, seules ses durées totales le sont.
