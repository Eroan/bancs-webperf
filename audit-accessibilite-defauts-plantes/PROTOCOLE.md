# Protocole : défauts d'accessibilité plantés, relevés par trois outils

## Question

Sur une page qui contient 26 défauts connus, lesquels sont signalés par axe-core, par HTML_CodeSniffer (moteur par défaut de Pa11y) et par la catégorie
Accessibilité de Lighthouse ? Que gagne-t-on à les réunir, et que reste-t-il au contrôle humain ?

## Montage

- `page.html` : un défaut par élément, repéré par son `id` ; la liste et leur description sont dans `defauts.json`.
- `banc.mjs` : axe-core par `@axe-core/playwright`, toutes règles par défaut ; Pa11y avec `htmlcs`, WCAG2AA, avertissements relevés à part ; Lighthouse, catégorie Accessibilité seule.
- Un défaut compte comme trouvé quand l'outil signale **en erreur** l'élément planté. « À vérifier » : résultat incomplet d'axe-core ou avertissement de HTML_CodeSniffer.
- `plan-de-page.js` sort titres, langue et zones de la même page.

## Attendus (écrits avant la série)

- Trouvés par les trois : langue, `alt` absent, contraste de texte, champ, bouton et lien sans nom.
- Trouvés par aucun : `alt` faux, faux titre, contour de champ pâle, message d'erreur non relié, contour de focus supprimé, tiroir focalisable.
- Lighthouse ne trouve rien qu'axe-core ne trouve pas.

## Témoins

L'image sans `alt` doit être signalée par les trois outils ; sinon la série est à jeter.

## Limites

Les défauts sont choisis, pas tirés d'un échantillon de sites : la proportion trouvée décrit cette page, elle n'est pas un taux de détection général. La
page est relevée à son état initial, sans interaction.
