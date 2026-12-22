# Résultats : règle d'opacité sur la fiche produit d'une boutique réelle

Relevé du 2026-12-22. boutique réelle (copie hors ligne d'exploitation), WordPress 7.1.4, WooCommerce 11.2.1, thème Uncode, session d'administrateur ouverte, Chrome du poste, cadre de 412 x 800, sans bridage ; image produit resservie par le cache du navigateur. Script : `boutique-reelle.js`.

| Galerie | Passages | Image produit visible, médiane (ms) | Étendue (ms) | Attente après lecture de la galerie, médiane (ms) | LCP, médiane (ms) | LCP sur la bannière | Image produit candidate au LCP |
|---|---|---|---|---|---|---|---|
| d'origine | 6 | 1952 | 1854 à 2121 | 536 | 1930 | 6 sur 6 | 0 sur 6 |
| avec la règle | 6 | 1383 | 1359 à 1494 | 0 | 1972 | 6 sur 6 | 5 sur 6 |

Écart des médianes de visibilité : 569 ms.

Limites : une seule boutique, une seule fiche, aucun bridage, cadre dans une page et non navigation directe ; le LCP de cette fiche est une bannière placée au-dessus de la galerie, la règle ne le vise donc pas.
