# Résultats : Lenis 1.3.32 face au défilement natif

Série du 2026-12-22, 5 passages par cas ; chrome 159.0.8154.113, firefox 159.0, webkit 27.2. `lenis.min.js` : 24636 octets, 6931 gzip (niveau 9).

| Moteur | Page | Molette annulée (`defaultPrevented`) | Appels à `requestAnimationFrame` en 1 s, page au repos | Défilement après 600 px de molette | En-tête `sticky` collé | Page suivante au clavier annulée |
|---|---|---|---|---|---|---|
| chrome | natif | 0/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| chrome | lenis | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| chrome | lenis-reduit | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| firefox | natif | 0/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| firefox | lenis | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| firefox | lenis-reduit | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| webkit | natif | 0/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| webkit | lenis | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |
| webkit | lenis-reduit | 5/5 | 0 [0, 0] | 600 [600, 600] | 5/5 | 0/5 |

Écouteurs de défilement posés par Lenis (premier passage, Chrome) : `scroll:sans option:window`, `scrollend:sans option:window`, `wheel:non passif:window`, `touchstart:non passif:window`, `touchmove:non passif:window`, `touchend:non passif:window`
