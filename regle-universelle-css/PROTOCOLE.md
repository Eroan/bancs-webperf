# Protocole : coût des règles posées sur `*`

## Question

Un reset (`* { margin: 0; padding: 0 }`) et `box-sizing` sur `*, *::before, *::after` allongent-ils le recalcul de style d'une grande page ?

## Méthode

- 5 000 lignes de 4 éléments. À chaque recalcul, `<body>` est retiré puis réinséré : les styles et la géométrie de tous les éléments sont calculés depuis zéro. Durée : lecture forcée de la géométrie et d'une couleur.
- 7 passes par variante, entrelacées, 20 recalculs par passe (les 2 premiers écartés ; 3 passes de 5 pour le témoin), médiane par passe puis médiane des passes.
- Attente du repos de la machine avant chaque moteur (`attendre-repos.sh`, durée plafonnée par `DELAI_MAX`) ; le relevé final figure dans `RESULTATS.md`. L'entrelacement répartit une charge résiduelle entre les variantes : les écarts se lisent entre variantes d'un même moteur, pas d'un moteur à l'autre.

## Témoin

200 règles à combinateur `~` et sujet `*` doivent allonger le recalcul d'au moins moitié dans chaque moteur, sinon `synthese.py` sort en erreur : l'instrument ne verrait pas un coût de sélecteur.

## Première série écartée

Une première série changeait la taille de police de la racine au lieu de réinsérer `<body>`. Le témoin y ressortait dans Chrome (3 840 ms contre 21,5) et WebKit (5 033 contre 38), pas dans Firefox (26 contre 21, sous le seuil) : ce geste n'y mesurait pas le coût des sélecteurs. Le geste a été changé pour les trois moteurs, le seuil du témoin gardé. Relevé brut : `brut/serie-taille-racine.json`.
