# Résultats : première image retenue sous Lighthouse sans fenêtre

Produit par `synthese.py`. Lighthouse 13.6.0, mobile simulé, durées en ms, médianes. Critères : `PROTOCOLE.md`.

```
inactivité médiane 76.2 %
inactivité médiane 69.5 %
inactivité médiane 81.3 %
inactivité médiane 87.6 %
ProductName:		macOS
ProductVersion:		27.2.1
BuildVersion:		26B131
Apple M4 Max
v26.13.0
départ 2026-12-31 18:25:01
load averages: 3.66 6.46 7.00
fin 2026-12-31 19:07:09
```

## wordpress.org

| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |
|---|---|---|---|---|---|---|---|---|---|
| 157 | 1.2.2 (`RenderDocument` coupé) | 9/10 | 9/10 | 2400 [734, 2430] | 797 | 1057 | 2088 | 10614 [4451, 10657] | 66 [65, 83] |
| 157 | 1.2.3 | 0/10 | 0/10 | 726 [722, 762] | 787 | 1024 | 1783 | 4446 [4435, 4473] | 84 [82, 84] |
| 158 | 1.2.2 (`RenderDocument` coupé) | 0/10 | 0/10 | 736 [730, 763] | 802 | 1035 | 1777 | 4460 [4441, 4471] | 84 [83, 84] |
| 158 | 1.2.3 | 0/10 | 0/10 | 735 [730, 757] | 790 | 1030 | 1766 | 4444 [4246, 4472] | 83 [82, 85] |
| 159 | 1.2.3 | 0/10 | 0/10 | 736 [714, 752] | 804 | 1034 | 1769 | 4451 [4208, 4457] | 84 [83, 85] |

## horizon

| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |
|---|---|---|---|---|---|---|---|---|---|
| 157 | 1.2.2 (`RenderDocument` coupé) | 1/10 | 0/10 | 222 [194, 1273] | 359 | 1030 | 1233 | 6904 [2420, 11278] | 76 [69, 97] |
| 157 | 1.2.3 | 0/10 | 0/10 | 196 [158, 234] | 326 | 956 | 1176 | 5617 [2482, 8076] | 79 [73, 96] |
| 158 | 1.2.2 (`RenderDocument` coupé) | 0/10 | 0/10 | 218 [208, 244] | 392 | 1000 | 1217 | 6722 [3792, 7383] | 76 [75, 88] |
| 158 | 1.2.3 | 0/10 | 0/10 | 206 [164, 511] | 414 | 1002 | 1168 | 5741 [2537, 8686] | 78 [75, 96] |
| 159 | 1.2.3 | 0/10 | 0/10 | 232 [212, 269] | 397 | 1022 | 1226 | 4836 [2413, 7925] | 82 [74, 96] |

## developer.chrome.com

| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |
|---|---|---|---|---|---|---|---|---|---|
| 157 | 1.2.2 (`RenderDocument` coupé) | 0/10 | 0/10 | 940 [824, 1643] | 930 | 1254 | 2818 | 2818 [2790, 2895] | 89 [87, 90] |
| 157 | 1.2.3 | 0/10 | 0/10 | 1216 [952, 1787] | 1198 | 1444 | 2824 | 2824 [2696, 2945] | 88 [83, 90] |
| 158 | 1.2.2 (`RenderDocument` coupé) | 0/10 | 0/10 | 1004 [784, 1519] | 942 | 1251 | 2810 | 2812 [2692, 6257] | 88 [71, 89] |
| 158 | 1.2.3 | 0/10 | 0/10 | 987 [845, 1412] | 978 | 1208 | 2828 | 2828 [2797, 2864] | 89 [88, 89] |
| 159 | 1.2.3 | 0/10 | 0/10 | 1074 [824, 1339] | 1064 | 1354 | 2818 | 2818 [2805, 2851] | 89 [89, 90] |

## css-200

| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |
|---|---|---|---|---|---|---|---|---|---|
| 157 | 1.2.2 (`RenderDocument` coupé) | 0/5 | 5/5 | 245 [243, 254] | 18 | 236 | 751 | 751 [750, 751] | 100 [100, 100] |
| 157 | 1.2.3 | 0/5 | 5/5 | 260 [238, 262] | 20 | 223 | 751 | 751 [750, 751] | 100 [100, 100] |
| 158 | 1.2.2 (`RenderDocument` coupé) | 0/5 | 5/5 | 244 [234, 251] | 18 | 222 | 750 | 750 [750, 751] | 100 [100, 100] |
| 158 | 1.2.3 | 0/5 | 5/5 | 254 [233, 260] | 23 | 225 | 751 | 751 [750, 751] | 100 [100, 100] |
| 159 | 1.2.3 | 0/5 | 5/5 | 259 [243, 272] | 27 | 238 | 751 | 751 [750, 751] | 100 [100, 100] |

## voile-1500

| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |
|---|---|---|---|---|---|---|---|---|---|
| 157 | 1.2.2 (`RenderDocument` coupé) | 5/5 | 5/5 | 1529 [1528, 1533] | 18 | 18 | 619 | 619 [618, 622] | 100 [100, 100] |
| 157 | 1.2.3 | 5/5 | 5/5 | 1534 [1517, 1536] | 21 | 21 | 601 | 601 [601, 604] | 100 [100, 100] |
| 158 | 1.2.2 (`RenderDocument` coupé) | 5/5 | 5/5 | 1528 [1527, 1531] | 24 | 25 | 618 | 618 [616, 622] | 100 [100, 100] |
| 158 | 1.2.3 | 5/5 | 5/5 | 1529 [1517, 1544] | 19 | 19 | 602 | 602 [601, 605] | 100 [100, 100] |
| 159 | 1.2.3 | 5/5 | 5/5 | 1537 [1532, 1548] | 27 | 27 | 610 | 610 [605, 622] | 100 [100, 100] |

## Bilan des trois pages réelles

- Chrome 157 avec chrome-launcher 1.2.2 : 10 passages retenus sur 30.
- Les quatre autres cas : 0 sur 120.
- Écart entre DOMContentLoaded et première peinture, passages retenus : 700 à 1626 ms, médiane 1606 ms.
- Passages relancés après un échec de Lighthouse : 0.

## Verdict des témoins

Conformes : versions et drapeaux lus, compte de passages exact, voile vu à chaque passage.
