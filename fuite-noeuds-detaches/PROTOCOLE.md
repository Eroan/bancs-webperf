# Protocole : nœuds détachés gardés en mémoire

Question : une fenêtre retirée du document reste-t-elle en mémoire selon ce qui la cite encore (écouteur posé sur
`window`, `setInterval`, écouteur posé sur la fenêtre elle-même) et `AbortController` suffit-il à la libérer ?

Compteurs `Nodes`, `JSEventListeners`, `JSHeapUsedSize` du protocole DevTools après trois ramasse-miettes forcés.
Attendus : 50 × 201 nœuds gardés pour l'écouteur et le minuteur oubliés, 0 pour les trois autres, dont
`extrait.js`, le code publié au wiki (deux écouteurs et un minuteur). Chrome seul.
Rejouer : `npm i && bash run.sh`.
