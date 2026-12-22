# Résultats : carte SVG cliquable

Versions : chromium 156.0.8078.4, firefox 159.0, webkit 27.2

| Forme | moteur | liens dans l'arbre | arrêts au clavier | trait au focus | axe-core |
|---|---|---|---|---|---|
| liens | chromium | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | aucune |
| liens | firefox | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | aucune |
| liens | webkit | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | aucune |
| liens et liste | chromium | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agences, Est 5 agences, Sud 8 agences, Île 1 agence | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agenc, Est 5 agence, Sud 8 agence, Île 1 agence | 4px | aucune |
| liens et liste | firefox | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agences, Est 5 agences, Sud 8 agences, Île 1 agence | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agenc, Est 5 agence, Sud 8 agence, Île 1 agence | 4px | aucune |
| liens et liste | webkit | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agences, Est 5 agences, Sud 8 agences, Île 1 agence | 8 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence, Nord 3 agenc, Est 5 agence, Sud 8 agence, Île 1 agence | 4px | aucune |
| role-img | chromium | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | nested-interactive (1) |
| role-img | firefox | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | nested-interactive (1) |
| role-img | webkit | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4 : Nord, 3 agences, Est, 5 agences, Sud, 8 agences, Île, 1 agence | 4px | nested-interactive (1) |
| onclick | chromium | 0 :  | 0 :  | - | aucune |
| onclick | firefox | 0 :  | 0 :  | - | aucune |
| onclick | webkit | 0 :  | 0 :  | - | aucune |
| image | chromium | 0 :  | 0 :  | - | aucune |
| image | firefox | 0 :  | 0 :  | - | aucune |
| image | webkit | 0 :  | 0 :  | - | aucune |
| image-map | chromium | 0 :  | 4 : Nord, Est, Sud, Île | - | aucune |
| image-map | firefox | 0 :  | 4 : Nord, Est, Sud, Île | - | aucune |
| image-map | webkit | 0 :  | 4 : Nord, Est, Sud, Île | - | aucune |

Liens dans l'arbre d'accessibilité de Chromium lui-même (protocole DevTools) : liens 4 ; liens et liste 8 ; role-img 4 ; onclick 0 ; image 0 ; image-map 0

À 320 px de large, règles WCAG 2.2 AA d'axe : liens, chromium : aucune violation ; liens, firefox : aucune violation ; liens, webkit : aucune violation ; liens et liste, chromium : aucune violation ; liens et liste, firefox : aucune violation ; liens et liste, webkit : aucune violation

Image map réduite de moitié, point situé au centre de la région Est : chromium → Nord, firefox → Carte, webkit → Nord
