# Résultats : serie-2026-12-11T09-21

- Partie A : Chrome 159.0.8154.58, sans bridage, 3 passages
- Partie B : Chrome 159.0.8154.58, processeur ×9, 10 passages par variante
- Indice à ×1 : 4134.5
- Calibrage du même lancement : cible 460, taux ×9, indice 434
- Page de la partie B : 1 000 liens, boutons `#action` et `#temoin`
- gtm.js : `e67ea938b25056f09e763d8a26ebfb73f976a873e4830d8a45b3eaccbd0b0345`
- Conteneur réel (variante `gtm-reel`) : 42 balises (`tag_id` de `data.resource.tags`)
- Hôtes externes coupés (aucun appel sorti) : unpkg.com, www.googletagmanager.com

## Partie A : exécutions d'une variable JavaScript personnalisée

| Cas | Après chargement | Après `e1` | Après `e2` | Événements traités (balise du cas) | Constance sur les passages |
|---|---|---|---|---|---|
| A1-html-3-citations | 3 | 3 | 3 | — | identique |
| A2-html-1-citation | 1 | 1 | 1 | — | identique |
| A3-10-declencheurs | 10 | 10 | 10 | — | identique |
| A4-non-citee | 0 | 0 | 0 | — | identique |
| A5-declencheur-e1 | 0 | 1 | 1 | — | identique |
| A6-tous-evenements | 5 | 6 | 7 | gtm.init_consent, gtm.init, gtm.js, gtm.dom, gtm.load, e1, e2 | identique |

Témoin du montage (`window.__lu`) : {"A1-html-3-citations": ["ok", "ok", "ok"], "A2-html-1-citation": ["ok", "ok", "ok"]}

## Partie B : démarrage et clic

Passages retenus : 70/70

Durées en ms, médiane [min, max] sur les passages retenus.

| Variante | n | ScriptDuration | dont au-delà de `sans-gtm` (médiane) | Scripts gtm.js dans les LoAF | Plus longue frame bloquante | Traitement du clic (3 clics) | Durée Event Timing, clics 2 et 3 | Présentation, clics 2 et 3 | Témoin : traitement moins le plus long clic action |
|---|---|---|---|---|---|---|---|---|---|
| sans-gtm | 10 | 4 [2, 6] | 0 | 0 [0, 0] | 97 [91, 114] | 0 [0, 2] | 16 [16, 24] | 13 [12, 21] | 49 [48, 51] |
| gtm-vide | 10 | 160 [147, 169] | 156 | 143 [133, 152] | 104 [93, 150] | 0 [0, 2] | 16 [16, 24] | 13 [11, 21] | 51 [49, 52] |
| gtm-ecouteur | 10 | 178 [167, 204] | 174 | 149 [137, 165] | 110 [96, 166] | 3 [1, 6] | 16 [16, 24] | 12 [9, 21] | 49 [47, 52] |
| gtm-10-webview | 10 | 184 [157, 199] | 179 | 150 [128, 162] | 105 [90, 114] | 4 [2, 8] | 16 [16, 24] | 11 [10, 18] | 48 [46, 48] |
| gtm-10-lit-page | 10 | 184 [171, 194] | 180 | 151 [139, 157] | 108 [97, 130] | 9 [7, 16] | 24 [24, 32] | 13 [12, 21] | 45 [41, 46] |
| gtm-10-datalayer | 10 | 176 [159, 201] | 171 | 144 [130, 167] | 102 [88, 188] | 4 [2, 12] | 20 [16, 24] | 14 [9, 18] | 47 [43, 49] |
| gtm-reel | 10 | 275 [256, 315] | 270 | 228 [207, 262] | 104 [98, 145] | 4 [2, 9] | 24 [16, 40] | 17 [10, 27] | 48 [45, 56] |

Exécutions de la variable par passage (4 clics : 3 `#action` + témoin) : gtm-10-webview/W = [40], gtm-10-lit-page/P = [40]
Partie A : événements visibles dans `dataLayer` après chargement : [3]


Événements de la couche de données à `load` + 3 s : gtm-vide : gtm.js,gtm.dom,gtm.load; gtm-ecouteur : gtm.js,gtm.dom,gtm.load; gtm-10-webview : gtm.js,gtm.dom,gtm.load; gtm-10-lit-page : gtm.js,gtm.dom,gtm.load; gtm-10-datalayer : gtm.js,gtm.dom,gtm.load; gtm-reel : gtm.js,custom.navigation,gtm.dom,gtm.load
