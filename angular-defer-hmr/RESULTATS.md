# Résultats : `@defer` d'Angular sous rechargement à chaud

Angular CLI : 22.3.2 ; Angular : 22.3.4 ; core 22.3.4 ; Chrome 159.0.8154.113 ; 5 passages, 2026-12-23.

Témoins : conformes, relevés identiques d'un passage à l'autre.

| `ng serve` | Affichés à 0,3 s | Affichés après 2,2 s sans geste | Affichés après clic et survol | Code reçu avant tout geste | Avertissement |
|---|---|---|---|---|---|
| `--hmr` | `idle` | `timer`, `idle` | `timer`, `idle`, `interaction`, `hover` | `timer` principal, `idle` principal, `interaction` principal, `hover` principal | NG0751 |
| sans option | `idle` | `timer`, `idle` | `timer`, `idle`, `interaction`, `hover` | `timer` principal, `idle` principal, `interaction` principal, `hover` principal | NG0751 |
| `--no-hmr` | `idle` | `timer`, `idle` | `timer`, `idle`, `interaction`, `hover` | `timer` séparé, `idle` séparé, `interaction` non reçu, `hover` non reçu | aucun |
