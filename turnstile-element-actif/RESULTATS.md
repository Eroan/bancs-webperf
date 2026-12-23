# Résultats : élément actif quand le focus entre dans un widget Turnstile

3 passages, série du 2026-12-23.

Témoins : conformes, relevés identiques d'un passage à l'autre.

| Moteur | Cas | Cadres vus par la page / présents | `activeElement` au premier appui sur Tab | Dans `blur`, tout de suite | Dans `blur`, après `setTimeout(…, 0)` |
|---|---|---|---|---|---|
| chrome 159.0.8154.113 | témoin : cadre ordinaire | 1 / 1 | `IFRAME` | `IFRAME` | `IFRAME` |
| chrome 159.0.8154.113 | passe toujours, visible | 0 / 1 | `DIV` | `DIV` | `DIV` |
| chrome 159.0.8154.113 | défi interactif forcé | 0 / 1 | `DIV` | `DIV` | `DIV` |
| firefox 159.0 | témoin : cadre ordinaire | 1 / 1 | `IFRAME` | `BODY` | `IFRAME` |
| firefox 159.0 | passe toujours, visible | 0 / 1 | `DIV` | `BODY` | `DIV` |
| firefox 159.0 | défi interactif forcé | 0 / 1 | `DIV` | `BODY` | `DIV` |
| webkit 27.2 | témoin : cadre ordinaire | 1 / 1 | `IFRAME` | `IFRAME` | `IFRAME` |
| webkit 27.2 | passe toujours, visible | 0 / 1 | `DIV` | `DIV` | `DIV` |
| webkit 27.2 | défi interactif forcé | 0 / 1 | `DIV` | `DIV` | `DIV` |
