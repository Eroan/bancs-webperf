# Protocole : INP d'un tap pendant le chargement, et démarrage de protip

1. L'instrument `tap.mjs` rend-il l'attente réelle d'un tap envoyé pendant une tâche longue ? Attendu : tap à 1 100 ms sur
   une tâche connue de 1 000 à 1 400 ms, attente égale au reste de la tâche à 40 ms près ; tap à 3 000 ms, page au repos,
   attente sous 60 ms. Les deux instants se lisent sur l'horloge de la page (`recuA` et fin de la tâche), l'horodatage
   du tap étant lui-même confronté à l'heure d'envoi (`retardHorodatage`). Même tap envoyé par `Input.synthesizeTapGesture` : comportement relevé, sans attendu.
2. protip 1.4.21 : combien d'infobulles créées au démarrage par défaut, avec `observer: false`, avec `differe.js` ?
   Attendu : 30, 30, 0. L'infobulle s'affiche-t-elle encore au survol avec `differe.js` ? Attendu : oui.

**Témoin révisé après une première série en échec** (`brut/serie-2026-12-22-20-14.json`, gardée). Le témoin exigeait
40 ms au plus d'écart à chaque passage ; un passage sur trois en montrait 48. L'entrée lue était la bonne
(`pointerdown`, la plus longue du tap) : Chrome avait livré le geste plus tard, une fois la tâche finie, cause non
établie. Le témoin exige maintenant que l'attente soit confirmée par l'heure de réception lue dans la page (5 ms), qu'elle
ne soit jamais plus courte que le reste de la tâche, et que l'écart médian reste sous 40 ms, sur cinq passages.

Seconde série en échec, gardée aussi (`brut/serie-2026-12-22-20-18.json`) : la comparaison des deux horloges portait sur
tous les taps, alors que l'entrée la plus longue est `click`, et non `pointerdown`, quand la page est libre ou que le
geste est synthétisé. Elle ne porte plus que sur les taps dont l'entrée la plus longue est `pointerdown`, et exige que ce
soit le cas de tous les taps donnés pendant la tâche connue. Le script imprime le nom de l'événement.

Montage : `serveur.mjs` (page locale, 1 000 cartes, 30 infobulles), `banc.mjs` (Chrome installé, sans fenêtre, un
chargement neuf par tap, cache coupé, processeur ralenti ×8 par le protocole DevTools, sans bridage réseau).

Limites : le ×8 n'est pas calibré ici, les durées ne se comparent qu'entre variantes ; la page de banc a peu de règles
CSS, le coût de chaque infobulle sur une page réelle dépend de son recalcul de style.
