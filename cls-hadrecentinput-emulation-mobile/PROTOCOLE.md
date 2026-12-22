# Protocole : `hadRecentInput` vrai sans aucun geste, sous émulation mobile

**Question.** Un décalage de mise en page provoqué par script, sans la moindre interaction, sort-il avec `hadRecentInput: true` ? Sous quelle condition, et pendant combien de temps ?

**Hypothèse, tirée du code de Chromium 159** (`layout_shift_tracker.cc`, `NotifyViewportSizeChanged`) : un changement de taille du cadre principal est traité comme une saisie récente pendant 500 ms. Sous émulation mobile (`isMobile`), la taille du cadre change au premier rendu, puis à chaque fois que la largeur du contenu change l'échelle minimale de la page.

**Pages** (`www/`) : un bloc de 300 px inséré au-dessus d'un contenu, une seule fois, à un délai donné après le First Contentful Paint.
- `page.html` : balise viewport ordinaire ;
- `page.html?deborde=1` : 2 000 ms après le FCP, un élément deux fois plus large que l'écran est inséré hors du flux, puis le décalage est provoqué 200 ms ou 900 ms plus tard ;
- `page.html?deborde=1&min=1` : le même, avec `minimum-scale=1` dans la balise viewport.

**Contextes** : 412 × 823 avec `isMobile` et `hasTouch` ; témoin de même largeur sans `isMobile` ; témoin avec `hasTouch` seul.

**Délais** : 100, 300, 450, 700 et 1 300 ms après le FCP. Cinq chargements par case, contexte neuf à chaque fois.

**Témoin positif** : chaque chargement doit rendre exactement un décalage de valeur supérieure à 0,05, marqué ou non. Une case sans décalage fait échouer le banc.

**Relevé** : `hadRecentInput`, écart réel au FCP, somme brute, somme filtrée, et ce que rend le snippet `sonde-cwv-parcours-init-script` du wiki (`summary()`), injecté dans une série à part.

**Limite** : émulation seulement, aucun appareil réel. Aucune durée d'exécution n'est publiée, la charge de la machine est sans effet sur le verdict.
