# Résultats : Lighthouse 13.6.0, 13.7.0 et 13.8.0

Séries `serie-2026-12-10T13-32`, `serie-2026-12-10T13-49`. Protocole et attendus : `PROTOCOLE.md`.

`serie-2026-12-10T13-32` (audits.json, mesures-fin.json) : ProductName:		macOS ; ProductVersion:		27.2.1 ; BuildVersion:		26B131 ; Apple M4 Max ; Google Chrome 158.0.8127.108  ; v26.13.0 ; départ 2026-12-10 13:32:42 ; processeur inactif : 88.73 % ; série audits : début 13:32:42 ; processeur inactif : 81.96 % ; série fin : début 13:36:07 ; processeur inactif : 83.78 % ; fin 2026-12-10 13:48:52 ; processeur inactif : 84.25 %

`serie-2026-12-10T13-49` (mesures-duree.json, mesures-lantern.json) : ProductName:		macOS ; ProductVersion:		27.2.1 ; BuildVersion:		26B131 ; Apple M4 Max ; Google Chrome 158.0.8127.108  ; v26.13.0 ; départ 2026-12-10 13:49:42 ; processeur inactif : 89.2 % ; série lantern : début 13:49:42 ; processeur inactif : 79.5 % ; série duree : début 13:56:17 ; processeur inactif : 88.29 % ; fin 2026-12-10 14:43:51 ; processeur inactif : 85.82 %

## Série A : même relevé, audité par chaque version

Collecte 13.8.0, 6 relevés par page, mobile simulé, Chrome 158.0.0.0 (agent réduit), versions lues dans les rapports : 13.6.0, 13.7.0, 13.8.0. Médianes [min, max], ms.

| Page | Élément LCP observé | Protocoles | Score 13.6 | Score 13.7 | Score 13.8 | FCP 13.6 | FCP 13.7 | LCP 13.6 | LCP 13.7 | LCP 13.8 | SI 13.6 | SI 13.7 | TBT 13.6 | TBT 13.7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| texte-preload | texte ou même image que le FCP | http/1.1 4 | 100 [94, 100] | 100 [100, 100] | 100 [100, 100] | 601 [600, 601] | 601 [600, 601] | 601 [600, 3151] | 601 [600, 601] | 601 [600, 601] | 601 [600, 601] | 601 [600, 601] | 0 [0, 43] | 0 [0, 42] |
| module-tete | texte ou même image que le FCP | http/1.1 3 | 100 [99, 100] | 100 [100, 100] | 100 [100, 100] | 600 [600, 609] | 600 [600, 609] | 600 [600, 2250] | 600 [600, 609] | 600 [600, 609] | 600 [600, 609] | 600 [600, 609] | 4 [0, 24] | 4 [0, 12] |
| module-flux | texte ou même image que le FCP | http/1.1 3 | 100 [100, 100] | 100 [100, 100] | 100 [100, 100] | 600 [600, 601] | 600 [600, 601] | 600 [600, 601] | 600 [600, 601] | 600 [600, 601] | 600 [600, 601] | 600 [600, 601] | 0 [0, 6] | 0 [0, 6] |
| css-bloquante | texte ou même image que le FCP | http/1.1 3 | 96 [96, 96] | 96 [96, 96] | 96 [96, 96] | 2250 [2250, 2250] | 2250 [2250, 2250] | 2250 [2250, 2250] | 2250 [2250, 2250] | 2250 [2250, 2250] | 2250 [2250, 2250] | 2250 [2250, 2250] | 0 [0, 0] | 0 [0, 0] |
| image-locale | texte ou même image que le FCP | http/1.1 3 | 77 [77, 77] | 77 [77, 77] | 77 [77, 77] | 601 [600, 602] | 601 [600, 602] | 6750 [6750, 6750] | 6675 [6675, 6675] | 6675 [6675, 6675] | 601 [600, 602] | 601 [600, 602] | 0 [0, 16] | 0 [0, 16] |
| image-concurrence | image | http/1.1 11 | 75 [75, 75] | 75 [75, 75] | 75 [75, 75] | 600 [600, 602] | 600 [600, 602] | 39526 [39526, 39526] | 24301 [24301, 24301] | 24301 [24301, 24301] | 600 [600, 602] | 600 [600, 602] | 0 [0, 40] | 0 [0, 40] |
| iframe-css | texte ou même image que le FCP | http/1.1 4 | 95 [95, 95] | 100 [100, 100] | 100 [100, 100] | 2401 [2400, 2401] | 600 [600, 760] | 2401 [2400, 2401] | 600 [600, 760] | 600 [600, 760] | 2401 [2400, 2401] | 600 [600, 760] | 0 [0, 0] | 0 [0, 41] |
| awp-accueil | texte ou même image que le FCP | h3 35, data 1 | 100 [100, 100] | 100 [100, 100] | 100 [100, 100] | 975 [962, 1078] | 975 [962, 1078] | 1671 [1591, 1753] | 1367 [1295, 1445] | 1367 [1295, 1445] | 975 [962, 1078] | 975 [962, 1078] | 0 [0, 0] | 0 [0, 0] |
| awp-article | image | h3 16, h2 2, data 1 | 100 [99, 100] | 100 [100, 100] | 100 [100, 100] | 1124 [1110, 1155] | 1131 [1117, 1237] | 1700 [1543, 1814] | 1594 [1534, 1664] | 1594 [1534, 1664] | 1124 [1110, 1155] | 1131 [1117, 1237] | 0 [0, 0] | 0 [0, 0] |
| horizon | image | h3 264, h2 78, ? 0 | 92 [87, 94] | 97 [96, 98] | 97 [96, 98] | 1130 [1117, 1898] | 1130 [1117, 1898] | 3106 [3023, 4066] | 2345 [2058, 2573] | 2345 [2058, 2573] | 2882 [2536, 3268] | 3051 [2676, 3431] | 18 [16, 52] | 18 [16, 52] |

### Écart relevé par relevé (13.7.0 moins 13.6.0)

| Page | Score | FCP | LCP | Score monte | Score baisse | LCP baisse | LCP monte |
|---|---|---|---|---|---|---|---|
| texte-preload | 0 [0, 6] | 0 [0, 0] | 0 [-2549, 0] | 1/6 | 0/6 | 1/6 | 0/6 |
| module-tete | 0 [0, 1] | 0 [0, 0] | 0 [-1649, 0] | 1/6 | 0/6 | 1/6 | 0/6 |
| module-flux | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/6 | 0/6 | 0/6 | 0/6 |
| css-bloquante | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] | 0/6 | 0/6 | 0/6 | 0/6 |
| image-locale | 0 [0, 0] | 0 [0, 0] | -75 [-75, -75] | 0/6 | 0/6 | 6/6 | 0/6 |
| image-concurrence | 0 [0, 0] | 0 [0, 0] | -15225 [-15225, -15225] | 0/6 | 0/6 | 6/6 | 0/6 |
| iframe-css | 5 [5, 5] | -1800 [-1800, -1640] | -1800 [-1800, -1640] | 6/6 | 0/6 | 6/6 | 0/6 |
| awp-accueil | 0 [0, 0] | 0 [0, 0] | -262 [-454, -225] | 0/6 | 0/6 | 6/6 | 0/6 |
| awp-article | 0 [0, 1] | 0 [0, 127] | -112 [-196, 0] | 2/6 | 0/6 | 5/6 | 0/6 |
| horizon | 4 [4, 10] | 0 [0, 0] | -825 [-1725, -675] | 6/6 | 0/6 | 6/6 | 0/6 |

### Attendus de la série A

- texte-preload : 13.6 = 13.7 à 1 ms près : **ÉCART**
- module-tete : 13.6 = 13.7 à 1 ms près : **ÉCART**
- module-flux : 13.6 = 13.7 à 1 ms près : conforme
- css-bloquante : 13.6 = 13.7 à 1 ms près : conforme
- image-locale : écart de LCP nul ou presque (≤ 50 ms) : **ÉCART** (médiane -75 ms)
- image-concurrence : LCP 13.7 < LCP 13.6 sur chaque relevé : conforme ; FCP inchangé : conforme
- iframe-css : FCP 13.7 ≤ FCP 13.6 : conforme (médiane -1800 ms)
- awp-accueil : LCP 13.7 ≤ LCP 13.6 : conforme (6/6)
- awp-article : LCP 13.7 ≤ LCP 13.6 : conforme (6/6)
- horizon : LCP 13.7 ≤ LCP 13.6 : conforme (6/6)
- 13.7 = 13.8 sur chaque relevé (FCP, LCP, SI, TBT à 1 ms, score) : 60/60 : conforme

### Témoins de la série A

- Instrument : FCP et LCP observés identiques entre audits d'un même relevé : 60/60
- Relevés de texte où le LCP 13.6.0 dépasse son FCP : module-tete n° 3 (FCP observé 38 ms, LCP observé 38 ms, LCP simulé 2250 ms, 13.7.0 : 601 ms); texte-preload n° 4 (FCP observé 52 ms, LCP observé 52 ms, LCP simulé 3151 ms, 13.7.0 : 601 ms)
- Déterminisme : doubles audits 13.8.0 identiques : 10/10

## Série B : durée de collecte

4 passages par version, ordre des versions tourné. Durée du processus (horloge du lanceur) et `timing.total` du rapport, médianes [min, max] en ms ; gain = médiane 13.7.0 moins médiane 13.8.0.

| Mode | Page | Processus 13.6 | Processus 13.7 | Processus 13.8 | Gain | Gain en % | Navigation 13.7 | Navigation 13.8 | Capture pleine page 13.7 | Capture pleine page 13.8 |
|---|---|---|---|---|---|---|---|---|---|---|
| perf | texte-preload | 9644 [9481, 9684] | 9616 [9513, 9639] | 3866 [3801, 3915] | 5750 | 60 % | 2372 [2363, 2377] | 1216 [1200, 1225] | 1072 [1071, 1079] | 66 [60, 69] |
| perf | image-concurrence | 9682 [9514, 9708] | 9676 [9549, 9702] | 4954 [4849, 4987] | 4722 | 49 % | 2361 [2351, 2369] | 1214 [1196, 1231] | 1085 [1077, 1099] | 1088 [1079, 1094] |
| perf | awp-article | 10005 [9916, 10061] | 10042 [9952, 10261] | 5634 [5617, 5648] | 4408 | 44 % | 2606 [2544, 2827] | 1394 [1373, 1426] | 1452 [1426, 1478] | 1429 [1426, 1452] |
| perf | horizon | 13560 [12893, 14286] | 13522 [12816, 15008] | 9616 [8839, 11119] | 3906 | 29 % | 5334 [4673, 6780] | 4283 [4064, 4832] | 1109 [1095, 1115] | 1102 [1089, 3213] |
| defaut | texte-preload | 9748 [9647, 9821] | 9731 [9631, 9771] | 4252 [4225, 4280] | 5479 | 56 % | 2368 [2345, 2391] | 1200 [1194, 1211] | 1066 [1055, 1079] | 61 [54, 69] |
| defaut | image-concurrence | 9766 [9719, 9797] | 9766 [9703, 9800] | 5348 [5188, 5361] | 4418 | 45 % | 2371 [2360, 2383] | 1212 [1208, 1216] | 1092 [1082, 1099] | 1083 [1080, 1089] |
| defaut | awp-article | 11133 [10938, 11330] | 10876 [10865, 11001] | 6744 [6692, 7532] | 4132 | 38 % | 2530 [2525, 2572] | 1392 [1365, 1458] | 1446 [1437, 1466] | 1452 [1448, 1510] |
| defaut | horizon | 15924 [14083, 16455] | 15463 [14410, 15808] | 10552 [9736, 13503] | 4911 | 32 % | 6148 [5240, 6482] | 4421 [3567, 7378] | 1116 [1095, 4359] | 1106 [1097, 1112] |
| inventaire | texte-preload | 9710 [9700, 9738] | 9702 [9635, 9753] | 4210 [4165, 4289] | 5492 | 57 % | 2373 [2355, 2378] | 1205 [1195, 1221] | 1076 [1072, 1084] | 64 [63, 70] |
| inventaire | image-concurrence | 9730 [9633, 9773] | 9740 [9611, 9761] | 5192 [5144, 5263] | 4548 | 47 % | 2360 [2345, 2372] | 1199 [1192, 1203] | 1088 [1085, 1101] | 1096 [1076, 1099] |
| inventaire | awp-article | 10286 [10273, 10361] | 10318 [10274, 10468] | 6164 [6129, 8784] | 4154 | 40 % | 2604 [2541, 2836] | 1448 [1391, 4022] | 1457 [1429, 1465] | 1459 [1453, 1465] |
| inventaire | horizon | 14941 [13780, 19230] | 15166 [13244, 19401] | 9992 [9439, 42382] | 5174 | 34 % | 6612 [4645, 10745] | 4521 [3978, 32424] | 1112 [1097, 1118] | 1117 [1096, 4796] |
| devtools | texte-preload | 22666 [22576, 22819] | 22694 [22615, 22809] | 9350 [9280, 9523] | 13344 | 59 % | 15262 [15243, 15264] | 6607 [6603, 6635] | 1078 [1064, 1084] | 68 [57, 76] |
| devtools | image-concurrence | 53807 [53739, 53852] | 53702 [53683, 53726] | 50422 [50334, 50656] | 3280 | 6 % | 45003 [45003, 45004] | 45004 [45003, 45004] | 1072 [1069, 1076] | 1076 [1071, 1082] |
| devtools | awp-article | 21637 [21551, 21664] | 21600 [21549, 21605] | 12378 [12334, 12492] | 9222 | 43 % | 13804 [13790, 13806] | 7780 [7767, 7947] | 1464 [1454, 1487] | 1464 [1446, 1529] |
| devtools | horizon | 33221 [32223, 34471] | 32852 [32378, 33640] | 23596 [22745, 23748] | 9256 | 28 % | 24210 [23671, 24775] | 18240 [17444, 18287] | 2162 [1115, 3231] | 1110 [1105, 1119] |

`timing.total` du rapport, médianes :

| Mode | Page | 13.6 | 13.7 | 13.8 |
|---|---|---|---|---|
| perf | texte-preload | 4983 | 4997 | 2864 |
| perf | image-concurrence | 5061 | 5059 | 3942 |
| perf | awp-article | 5849 | 5877 | 4610 |
| perf | horizon | 9170 | 9135 | 8546 |
| defaut | texte-preload | 5162 | 5154 | 3214 |
| defaut | image-concurrence | 5213 | 5218 | 4298 |
| defaut | awp-article | 7056 | 6794 | 5779 |
| defaut | horizon | 11729 | 11405 | 9502 |
| inventaire | texte-preload | 5136 | 5147 | 3172 |
| inventaire | image-concurrence | 5189 | 5188 | 4228 |
| inventaire | awp-article | 6192 | 6167 | 5135 |
| inventaire | horizon | 11295 | 10839 | 8915 |
| devtools | texte-preload | 18100 | 18093 | 8358 |
| devtools | image-concurrence | 49374 | 49529 | 49375 |
| devtools | awp-article | 17443 | 17406 | 11325 |
| devtools | horizon | 29072 | 29546 | 22524 |

### Attendus de la série B

- perf : gain médian par page de 3906 à 5750 ms (29 à 60 %)
- defaut : gain médian par page de 4132 à 5479 ms (32 à 56 %)
- inventaire : gain médian par page de 4154 à 5492 ms (34 à 57 %)
- devtools : gain médian par page de 3280 à 13344 ms (6 à 59 %)
- 13.6.0 et 13.7.0 à durée égale : écart médian de 0 % (max 3 %) entre leurs médianes

Durée du processus moins `timing.total` (lancement de Node et de Chrome, sortie du processus), médiane [min, max] en ms, tous modes :

- 13.6.0 : 4416 [2050, 4710]
- 13.7.0 : 4374 [1134, 4681]
- 13.8.0 : 1041 [909, 1145]

Chrome lu dans les rapports : 158.0.0.0.

## Série C : fin de trace

3 passages. « Vu » : CLS > 0 (`cls-tardif`) ou LCP observé postérieur à `load` (`lcp-tardif`). Fin de trace moins `load` : `observedTraceEnd` moins `observedLoad`, médiane [min, max] en ms.

| Mode | Page | d | Vu 13.6 | Vu 13.8 | Attendu 13.6 / 13.8 | Verdict | Verdict, critère d'origine | CLS 13.6 | CLS 13.8 | LCP observé − load 13.6 | LCP observé − load 13.8 | Fin − load 13.6 | Fin − load 13.8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| simule | cls-tardif | 500 | 3/3 | 3/3 | vu / vu | conforme | conforme | 174 [174, 174] ‰ | 174 [174, 174] ‰ | 23 [14, 26] | 15 [13, 23] | 2358 [2342, 2362] | 1189 [1187, 1199] |
| simule | cls-tardif | 1500 | 3/3 | 0/3 | vu / absent | conforme | conforme | 174 [174, 174] ‰ | 0 [0, 0] ‰ | 24 [11, 28] | 11 [11, 12] | 2351 [2342, 2357] | 1186 [1183, 1186] |
| simule | cls-tardif | 2500 | 0/3 | 0/3 | absent / absent | conforme | conforme | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 24 [24, 25] | 18 [17, 25] | 2355 [2352, 2356] | 1194 [1192, 1198] |
| simule | lcp-tardif | 500 | 3/3 | 3/3 | vu / vu | conforme | conforme | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 527 [511, 527] | 516 [513, 518] | 2342 [2342, 2353] | 1186 [1184, 1189] |
| simule | lcp-tardif | 1500 | 3/3 | 0/3 | vu / absent | conforme | écart | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 1530 [1522, 1530] | 15 [9, 16] | 2347 [2341, 2350] | 1189 [1184, 1190] |
| simule | lcp-tardif | 2500 | 0/3 | 0/3 | absent / absent | conforme | écart | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 15 [11, 16] | 18 [17, 20] | 2340 [2339, 2349] | 1194 [1190, 1194] |
| devtools | cls-tardif | 3000 | 3/3 | 3/3 | vu / vu | conforme | conforme | 174 [174, 174] ‰ | 174 [174, 174] ‰ | 35 [11, 40] | 32 [7, 38] | 11396 [11389, 11414] | 5452 [5429, 5462] |
| devtools | cls-tardif | 7000 | 3/3 | 0/3 | vu / absent | conforme | conforme | 174 [174, 174] ‰ | 0 [0, 0] ‰ | 31 [26, 32] | 7 [3, 28] | 11404 [11398, 11410] | 5429 [5424, 5447] |
| devtools | cls-tardif | 12000 | 0/3 | 0/3 | absent / absent | conforme | conforme | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 33 [5, 39] | 26 [14, 27] | 11405 [11386, 11409] | 5448 [5435, 5448] |
| devtools | lcp-tardif | 3000 | 3/3 | 3/3 | vu / vu | conforme | conforme | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 9932 [9928, 9932] | 9930 [9930, 9931] | 11387 [11382, 11389] | 11085 [11084, 11088] |
| devtools | lcp-tardif | 7000 | 0/3 | 0/3 | vu / absent | **ÉCART** | écart | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 24 [17, 30] | 18 [12, 23] | 11397 [11378, 11401] | 5442 [5434, 5445] |
| devtools | lcp-tardif | 12000 | 0/3 | 0/3 | absent / absent | conforme | écart | 0 [0, 0] ‰ | 0 [0, 0] ‰ | 18 [6, 34] | 9 [2, 12] | 11394 [11389, 11398] | 5429 [5426, 5431] |

Fin de trace moins `load`, toutes pages d'un mode, contre les bornes écrites avant la série :

- devtools, 13.6.0 : 11396 [11378, 11414] ; dans [10000, 11500] : 18/18
- devtools, 13.8.0 : 5444 [5424, 11088] ; dans [5000, 6300] : 15/18
- simule, 13.6.0 : 2350 [2339, 2362] ; dans [1900, 2700] : 18/18
- simule, 13.8.0 : 1189 [1183, 1199] ; dans [900, 1600] : 18/18

## Série D : audits selon la réponse du serveur

| Cas | Version | Code | Audit présent | Score | Explication ou premier message |
|---|---|---|---|---|---|
| llms markdown text/markdown | 13.6.0 | 0 | True | 1 |  |
| llms markdown text/markdown | 13.7.0 | 0 | True | 1 |  |
| llms markdown text/markdown | 13.8.0 | 0 | True | 1 |  |
| llms page HTML de défi en 200 | 13.6.0 | 0 | True | 0 | File is missing a required H1 header (e.g., "# Title").; File does not appear to contain any links. |
| llms page HTML de défi en 200 | 13.7.0 | 0 | True | 0 | File is missing a required H1 header (e.g., "# Title").; File does not appear to contain any links. |
| llms page HTML de défi en 200 | 13.8.0 | 0 | True | 0 | Received an HTML page instead of the llms.txt file. The server may have returned a fallback page because the file is missing, or a CDN or bot protection may hav |
| llms markdown en text/html | 13.6.0 | 0 | True | 1 |  |
| llms markdown en text/html | 13.7.0 | 0 | True | 1 |  |
| llms markdown en text/html | 13.8.0 | 0 | True | 1 |  |
| llms markdown en text/html, commentaire en tête | 13.6.0 | 0 | True | 1 |  |
| llms markdown en text/html, commentaire en tête | 13.7.0 | 0 | True | 1 |  |
| llms markdown en text/html, commentaire en tête | 13.8.0 | 0 | True | 1 |  |
| robots Agentmap | 13.6.0 | 0 | True | 0 | Unknown directive |
| robots Agentmap | 13.7.0 | 0 | True | 1 |  |
| robots Agentmap | 13.8.0 | 0 | True | 1 |  |
| robots Schemamap | 13.6.0 | 0 | True | 0 | Unknown directive |
| robots Schemamap | 13.7.0 | 0 | True | 0 | Unknown directive |
| robots Schemamap | 13.8.0 | 0 | True | 1 |  |
| robots témoin directive inconnue | 13.6.0 | 0 | True | 0 | Unknown directive |
| robots témoin directive inconnue | 13.7.0 | 0 | True | 0 | Unknown directive |
| robots témoin directive inconnue | 13.8.0 | 0 | True | 0 | Unknown directive |
| extra-headers Cookie et Authorization | 13.6.0 | 0 | False | None |  |
| extra-headers Cookie et Authorization | 13.7.0 | 0 | False | None |  |
| extra-headers Cookie et Authorization | 13.8.0 | 0 | False | None |  |
| deux iframes au même titre | 13.6.0 | 0 | False | None |  |
| deux iframes au même titre | 13.7.0 | 0 | False | None |  |
| deux iframes au même titre | 13.8.0 | 0 | True | 1 |  |

`--extra-headers` (valeurs fictives) :

- 13.6.0 : `configSettings.extraHeaders` = `{"Cookie": "apercu=jeton-fictif-3f9c", "Authorization": "Bearer jeton-fictif-7a1d"}` ; valeurs retrouvées dans le JSON : 2/2, dans le HTML : 2/2 ; Cookie reçu par le serveur : True ; Authorization reçu : True
- 13.7.0 : `configSettings.extraHeaders` = `{"Cookie": "apercu=jeton-fictif-3f9c", "Authorization": "Bearer jeton-fictif-7a1d"}` ; valeurs retrouvées dans le JSON : 2/2, dans le HTML : 2/2 ; Cookie reçu par le serveur : True ; Authorization reçu : True
- 13.8.0 : `configSettings.extraHeaders` = `{"Cookie": "[REDACTED]", "Authorization": "[REDACTED]"}` ; valeurs retrouvées dans le JSON : 0/2, dans le HTML : 0/2 ; Cookie reçu par le serveur : True ; Authorization reçu : True

