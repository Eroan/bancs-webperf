# Résultats : « charger plus »

| Relevé | chromium 156.0.8078.4 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| sansJs | ["/?page=2", 12] | ["/?page=2", 12] | ["/?page=2", 12] |
| pied_charger_plus | true | true | true |
| clic | [24, "Article 13", "/?page=2", "12 éléments ajoutés, 24 affichés"] | [24, "Article 13", "/?page=2", "12 éléments ajoutés, 24 affichés"] | [24, "Article 13", "/?page=2", "12 éléments ajoutés, 24 affichés"] |
| double_clic_appels | 1 | 1 | 1 |
| retour | {"cache_arriere": false, "elements": 12, "position_retrouvee": false, "premier": "Article 25"} | {"cache_arriere": false, "elements": 12, "position_retrouvee": false, "premier": "Article 25"} | {"cache_arriere": false, "elements": 12, "position_retrouvee": false, "premier": "Article 25"} |
| recharge | [12, "Page précédente"] | [12, "Page précédente"] | [12, "Page précédente"] |
| derniere | [0, "Article 49"] | [0, "Article 49"] | [0, "Article 49"] |
| erreur500 | ["/?page=2", 12] | ["/?page=2", 12] | ["/?page=2", 12] |
| infini | {"pied_atteint": false, "elements": 132} | {"pied_atteint": false, "elements": 132} | {"pied_atteint": false, "elements": 132} |
| retour_cache_arriere | {"cache_arriere": true, "elements": 36, "position": 2500} | null | null |
