# Protocole : calcul au clic sur le thread principal ou dans un Web Worker

Question : quand un clic lance un filtrage puis un tri de 200 000 objets, que deviennent l'INP de ce clic et celui
d'un second clic donné 50 ms plus tard, selon que le calcul tourne sur le thread principal, dans un worker où les
données résident, dans un worker qui reçoit le tableau cloné à chaque clic, ou par Comlink ? Que coûte le
`postMessage` du tableau ?

## Montage

`banc.mjs` est la copie du snippet `banc-web-worker-calcul-au-clic` du wiki technique (seule la sortie change). Une
page par variante ; données générées de façon déterministe ; Chrome stable installé, par Playwright, sans fenêtre,
contexte neuf par passage, cinq passages alternés par variante. Deux séries : sans bridage, puis avec un bridage
CPU ×4 posé par le protocole DevTools, qui ne ralentit que le thread principal. `globaux-worker.mjs` relève à part
la présence d'une liste d'objets globaux dans un worker dédié.

## Instruments

Event Timing (durée et attente de chaque interaction), tâches longues, `performance.now()` autour du calcul, du
`postMessage` et de la lecture de la réponse. Témoins : même nombre de résultats et même premier élément dans les
quatre variantes, second clic pris en compte, aucune tâche longue avec un worker à données résidentes ; dans un
worker, `self` présent et `document` absent. `synthese.py` sort en erreur si un témoin échoue.

## Limites

- Les durées dépendent du poste et de sa charge, notée au lancement de chaque série dans RESULTATS.md ; elles sont
  données en médiane avec leur étendue, sans contrôle de stabilité.
- Event Timing arrondit à 8 ms et n'émet rien sous 16 ms : « non relevé » veut dire une interaction plus courte.
- Le bridage du protocole DevTools ne touche pas le worker : les chiffres ×4 des variantes à worker sont optimistes.
- Chrome seulement.

## Rejouer

```bash
npm i && bash run.sh
```
