# Résultats : filtrer et trier 200 000 objets au clic, thread principal ou Web Worker

Témoins : conformes. « non relevé » : aucune entrée Event Timing de plus de 16 ms pour ce clic.

## Sans bridage

Série `serie-cpu1-p5.json` du 2026-12-13, 5 passages alternés par variante, Chrome 159.0.8154.58 sans fenêtre, Playwright 1.65.0, Comlink 4.4.2, 200000 objets. Charge du poste au lancement : 6.8 sur 14 cœurs (4.7 à la fin). Résultat du calcul : 31164 résultats, identique dans les quatre variantes.

| Variante | INP du clic de calcul (ms) | INP du second clic (ms) | dont attente (ms) | Calcul (ms) | Clic → affichage (ms) | `postMessage` (ms) | Lecture de la réponse (ms) | Tâche longue max (ms) |
|---|---|---|---|---|---|---|---|---|
| Thread principal | 184 [168–200] | 136 [120–152] | 113 [97–128] | 157 [148–163] | 157 [148–164] | non relevé | non relevé | 164 [148–168] |
| Worker, données résidentes | 40 [32–40] | non relevé | non relevé | 160 [145–164] | 161 [146–165] | non relevé | non relevé | 0 [0–0] |
| Worker, tableau cloné à chaque clic | 80 [80–88] | 32 [24–32] | 4 [3–7] | 131 [130–132] | 237 [235–238] | 55 [54–58] | 5 [4–5] | 55 [54–58] |
| Worker par Comlink, données résidentes | 40 [32–40] | non relevé | non relevé | 157 [152–159] | 157 [152–160] | non relevé | non relevé | 0 [0–0] |

## Bridage CPU ×4 du thread principal (protocole DevTools, le worker n’est pas bridé)

Série `serie-cpu4-p5.json` du 2026-12-13, 5 passages alternés par variante, Chrome 159.0.8154.58 sans fenêtre, Playwright 1.65.0, Comlink 4.4.2, 200000 objets. Charge du poste au lancement : 4.7 sur 14 cœurs (5.6 à la fin). Résultat du calcul : 31164 résultats, identique dans les quatre variantes.

| Variante | INP du clic de calcul (ms) | INP du second clic (ms) | dont attente (ms) | Calcul (ms) | Clic → affichage (ms) | `postMessage` (ms) | Lecture de la réponse (ms) | Tâche longue max (ms) |
|---|---|---|---|---|---|---|---|---|
| Thread principal | 616 [600–624] | 568 [544–568] | 538 [514–541] | 580 [560–587] | 581 [561–587] | non relevé | non relevé | 585 [566–593] |
| Worker, données résidentes | 32 [24–32] | 16 [16–16] | 1 [1–1] | 143 [140–145] | 143 [141–146] | non relevé | non relevé | 0 [0–0] |
| Worker, tableau cloné à chaque clic | 192 [184–200] | 136 [136–144] | 110 [106–115] | 136 [136–137] | 351 [346–356] | 153 [149–157] | 18 [18–18] | 155 [152–160] |
| Worker par Comlink, données résidentes | 32 [24–32] | 16 [16–16] | 1 [1–1] | 141 [138–146] | 141 [139–147] | non relevé | non relevé | 0 [0–0] |

## Objets globaux dans un worker dédié

Chrome 159.0.8154.58, relevé du 2026-12-13 (`globaux-worker.mjs`).

Absents : `document`, `window`, `localStorage`, `sessionStorage`, `DOMParser`, `alert`.

Présents : `fetch`, `XMLHttpRequest`, `WebSocket`, `indexedDB`, `OffscreenCanvas`, `requestAnimationFrame`, `structuredClone`, `self`.
