# Résultats : en-tête masqué à la descente, rendu à la remontée

Série du 2026-12-22, 5 passages par moteur et par préférence de mouvement ; chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

| Attendu | chrome | firefox | webkit |
|---|---|---|---|
| visible au départ (haut 0) | 10/10 | 10/10 | 10/10 |
| masqué après 800 px de descente (haut -60) | 10/10 | 10/10 | 10/10 |
| rendu après 200 px de remontée (haut 0) | 10/10 | 10/10 | 10/10 |
| tiroir `position: fixed` haut de toute la fenêtre (600 px) à l'état visible | 10/10 | 10/10 | 10/10 |
| masqué de nouveau | 10/10 | 10/10 | 10/10 |
| rendu quand un lien de l'en-tête reçoit le focus clavier (haut 0) | 10/10 | 10/10 | 10/10 |
| défilement inchangé par ce focus | 10/10 | 10/10 | 10/10 |
| transition de 0,25 s, nulle sous `prefers-reduced-motion: reduce` | 10/10 | 10/10 | 10/10 |
| CLS 0 (Chrome seul l'expose) | 10/10 | 10/10 | 10/10 |

Témoin, même code sans la règle `.entete:has(:focus-visible) { transition: none }`, mouvement non réduit : défilement avant puis après le focus.

| Moteur | Passages où la page a défilé | Premier passage |
|---|---|---|
| chrome | 5/5 | 1000 px puis 649 px |
| firefox | 5/5 | 1000 px puis 649 px |
| webkit | 5/5 | 1000 px puis 649 px |
