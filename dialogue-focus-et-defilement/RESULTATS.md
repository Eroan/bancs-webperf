# Résultats : retour du focus et défilement sous un `<dialog>` modal

Série : `serie-2027-01-02T00-10.json`. chrome 159.0.8154.113, firefox 159.0, webkit 27.2. Protocole : `PROTOCOLE.md`.

## Élément actif après la fermeture

| Ouverture, fermeture | chrome | firefox | webkit |
|---|---|---|---|
| clic, echap | `ouvre` | `ouvre` | `body` |
| clic, bouton | `ouvre` | `ouvre` | `body` |
| clavier, echap | `ouvre` | `ouvre` | `ouvre` |
| clavier, bouton | `ouvre` | `ouvre` | `ouvre` |
| script, clic, echap | `ouvre` | `ouvre` | `ouvre` |
| script, clic, bouton | `ouvre` | `ouvre` | `ouvre` |
| script, clavier, echap | `ouvre` | `ouvre` | `ouvre` |
| script, clavier, bouton | `ouvre` | `ouvre` | `ouvre` |

Élément actif à l'ouverture : chrome ferme ; firefox ferme ; webkit ferme.

## Défilement de la page, dialogue ouvert (`scrollY` en px)

| Page | chrome | firefox | webkit |
|---|---|---|---|
| témoin, sans règle | molette 600, clavier 1360 | molette 600, clavier 1368 | molette 600, clavier 1240 |
| `html:has(dialog:modal) { overflow: hidden }` | molette 0, clavier 0 | molette 0, clavier 0 | molette 0, clavier 0 |
