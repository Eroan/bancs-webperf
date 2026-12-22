# Formulaire en plusieurs étapes : amélioration d'un formulaire complet

Le formulaire est servi entier (trois `fieldset`). `etapes.js`, publié au wiki, n'affiche qu'une étape à la fois. Page `naif.html` : les étapes masquées gardent des champs `required` et l'envoi du navigateur n'est pas intercepté.

Attendus, écrits avant le passage, dans Chromium, Firefox et WebKit :

1. sans JavaScript : les trois étapes visibles, l'envoi transmet tous les champs ;
2. « Suivant » avec un champ requis vide : l'étape ne change pas, le focus va au champ en erreur ;
3. « Suivant » valide : le focus va au titre de l'étape, le titre de la page porte « Étape 2 sur 3 » ;
4. touche Entrée dans un champ de l'étape 1 : passage à l'étape 2, aucun envoi ;
5. bouton Retour du navigateur : étape précédente, saisie conservée, page non quittée ;
6. rechargement : étape et saisie retrouvées, sauf le champ marqué `data-sans-memoire` ;
7. envoi final : tous les champs transmis, mémoire vidée ;
8. axe-core : aucune violation à chaque étape ;
9. page naïve : l'envoi depuis l'étape 1 est bloqué par le champ requis masqué, sans message visible.

Le Firefox 1555 de Playwright 1.64.1 ne se lance pas sur le poste (« Could not find profile folder ») : la série utilise le 1572, désigné par `BANC_FIREFOX`.

Premier passage du 2026-12-22 : sous Firefox, le champ `data-sans-memoire` retrouvait sa valeur au rechargement, restaurée par le navigateur et non par le script. La page porte donc aussi `autocomplete="off"` sur ce champ.
