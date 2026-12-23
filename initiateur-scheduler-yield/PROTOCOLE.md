# Protocole : initiateur d'une requête lancée après `scheduler.yield()`

## Question

Une image demandée après `await scheduler.yield()` perd son initiateur dans DevTools (page de test de Stoyan Stefanov). Un rejeu du
2026-11-07 retrouvait pourtant l'attribution au second chargement, réponses en cache, alors que la capture « cache enabled » de
l'auteur la montre perdue. Qu'est-ce qui décide : la version de Chrome, le cache mémoire ou le cache disque ?

## Montage

- Une page, un script externe qui pose six images par une même fonction utilitaire : appel direct, promesse résolue par `setTimeout`,
  écouteur `load`, puis les trois mêmes moments après `await scheduler.yield()` (premier niveau, `DOMContentLoaded`, `load`).
- Images et script servis avec `max-age=3600`, document en `no-store`. Chrome stable sans tête, par Playwright.
- Cinq chargements dans l'ordre : premier (réseau), rechargement du même onglet, retour par navigation dans le même onglet, nouvel onglet,
  rechargement cache désactivé.
- Initiateur lu dans `Network.requestWillBeSent`, avec `Debugger.enable` et une profondeur asynchrone de 32, puis sans. Provenance lue dans
  `Network.requestServedFromCache` (cache mémoire) et `response.fromDiskCache` (cache disque).

## Critère

« Attribuée » : type `script` et premier cadre de pile dans `app.js`. Témoin : l'appel direct est attribué au premier chargement avec le
débogueur actif. Provenance identique pour les six images d'un chargement, sinon la série échoue.

## Rejouer

`npm i && node banc.mjs && python3 synthese.py`
