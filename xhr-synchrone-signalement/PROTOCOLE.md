# Protocole : signalement d'un XHR synchrone et lecture de Resource Timing

Questions :

1. Où Chrome signale-t-il un `XMLHttpRequest` synchrone lancé depuis le fil principal : dans le panneau Problèmes
   (événement `Audits.issueAdded` du protocole DevTools), dans la console, ou dans les deux ?
2. Que rapporte Resource Timing (`responseStatus`, durée) pour un appel lent, un 404, un appel annulé par la page, une
   erreur réseau, trois GET identiques, et un `fetch` dont le corps n'est jamais lu ?
3. Le temps d'un XHR synchrone apparaît-il dans `pauseDuration` d'un script d'une Long Animation Frame ?
4. L'extrait de console de la fiche du wiki relève-t-il le GET répété trois fois ?

## Montage

`banc.mjs` sert une page qui lance, après `load` : un XHR synchrone vers une API de 300 ms, un `fetch` de 1,2 s, un
`fetch` en 404, un `fetch` annulé au bout de 100 ms, un `fetch` vers un port fermé, trois `fetch` identiques dont le
corps est lu, et un `fetch` d'une réponse `no-store` dont le corps n'est jamais lu. Chrome stable installé, par
Playwright 1.65.0, sans fenêtre, un contexte neuf par passage.

## Instruments

`Audits.issueAdded` et `Log.entryAdded` du protocole DevTools, événements `console` du pilote, entrées
`resource` de Performance Timeline filtrées sur `fetch` et `xmlhttprequest`, `PerformanceObserver` de type
`long-animation-frame`. Témoins : le problème d'obsolescence du XHR synchrone et le 404 doivent être relevés, sans
quoi `synthese.py` sort en erreur.

## Limites

- Chrome seulement (panneau Problèmes et Long Animation Frames propres à Chromium).
- Le port fermé choisi (9) est refusé par Chrome comme port non sûr : c'est une erreur réseau parmi d'autres.
- Aucune durée n'est publiée hors « plus d'une seconde ou non ».

## Rejouer

```bash
npm i && bash run.sh
```
