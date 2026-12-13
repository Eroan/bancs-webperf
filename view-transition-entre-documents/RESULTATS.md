# Résultats : transition de vue entre deux documents (`@view-transition { navigation: auto }`)

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Playwright 1.65.0 : chrome 159.0.8154.58, firefox 159.0, webkit 27.2 (Chrome stable installé, Firefox et WebKit de Playwright).

Témoins : conformes. Chaque relevé est identique d'un passage à l'autre.

| Cas | chrome | firefox | webkit |
|---|---|---|---|
| deux pages inscrites, un nom partagé (témoin) | transition, `ready` tenue, `finished` tenue | `pagereveal` non émis | transition, `ready` tenue, `finished` tenue |
| départ non inscrit, arrivée inscrite | `pagereveal` émis, sans transition | `pagereveal` non émis | `pagereveal` émis, sans transition |
| départ inscrit, arrivée non inscrite | `pagereveal` émis, sans transition | `pagereveal` non émis | `pagereveal` émis, sans transition |
| aucune page inscrite | `pagereveal` émis, sans transition | `pagereveal` non émis | `pagereveal` émis, sans transition |
| deux pages inscrites, nom dupliqué sur la page d'arrivée | transition, `ready` rejetée : InvalidStateError, `finished` tenue | `pagereveal` non émis | transition, `ready` rejetée : InvalidStateError, `finished` tenue |
| deux pages inscrites, arrivée sur une autre origine | `pagereveal` émis, sans transition | `pagereveal` non émis | `pagereveal` émis, sans transition |

| Moteur | `onpagereveal` exposé par `window` |
|---|---|
| chrome 159.0.8154.58 | oui |
| firefox 159.0 | non |
| webkit 27.2 | oui |
