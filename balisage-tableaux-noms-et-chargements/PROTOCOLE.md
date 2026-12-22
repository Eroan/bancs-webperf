# Protocole : tableaux, noms accessibles et chargements conditionnels

Banc fonctionnel, sans durée publiée. Chrome installé, Firefox et WebKit de Playwright 1.65.0, tous sans fenêtre. Serveur local, réponses `no-store`, un contexte neuf par cas. L'arbre d'accessibilité se lit par CDP, donc sous Chrome seulement : aucun lecteur d'écran n'est lancé.

Les fichiers de `pages/` sont les blocs publiés tels quels dans le wiki de l'agence.

## Attendus, écrits avant le premier passage

1. **Tableau** : `<table>` simple et à libellés complets : rôles `table`, `row`, `columnheader`, `rowheader`, `cell`, titre comme nom, aucune violation axe-core. Témoin négatif : la même donnée en grille de `div` sans rôle n'a aucun rôle de tableau.
2. **Affichage du tableau changé en CSS** (`display: grid` sur `table`, `display: block` sur tous ses éléments) : relevé, sans attendu.
3. **Nom d'un bouton ou d'un lien** autour de `figure`, `article`, `aside`, `blockquote`, `section`, `div` : témoins `div` et `section` nommés par leur texte ; les autres sans nom dans l'arbre de Chrome d'après HTMHell 22. Verdict d'axe-core relevé.
   Ajouté après le premier passage, qui rendait un nom vide sans violation : bouton et lien vides comme témoins positifs d'axe-core (`button-name`, `link-name`), image et légende dans un `figure`, titre et texte dans un `article`, et la correction (lien dans la légende).
4. **`header` et `footer`** : `banner` et `contentinfo` à la racine du `body`, rien de tel dans `section`, `article`, `main`.
5. **`hidden="until-found"`** : panneau absent du PDF et masqué sans JavaScript ; présent et visible avec `until-found.css`.
6. **Image absente sur mobile** : témoin `display: none` seul, image demandée à 375 et 1280 px. `picture` à source vide : 0 demande à 375, 1 à 1280, avant la fin d'un script bloquant de 600 ms placé au-dessus.
7. **Viewport** : élément de 1 000 px dans un écran de 390 px. Avec `initial-scale=1`, échelle 1 ; sans, échelle inférieure à 1. Témoin sans débordement : échelle 1 dans les deux cas.
8. **Deux import maps** : la seconde est prise en compte par Chrome 133, Safari 18.4 et Firefox 162 au moins, donc pas par le Firefox 159 du banc.
9. **`datalist`** : valeur hors liste valide sans script ; invalide avec `datalist.js` ; valeur de la liste et champ vide valides.
10. **`text-box`** : hauteur du bouton rogné et hauteur du repli à 2 px près.
11. **`select` personnalisable** : le nom d'une option contient aussi sa description ; valeur du contrôle fermé relevée (Chrome).
12. **Bloc Tableau de WordPress** (ajouté ensuite, attendu écrit avant son premier passage) : la légende `figcaption` ne nomme pas le tableau ; passée par `pages/wp-titre-tableau.php`, elle devient son nom. `php wordpress.php <dossier wp-includes>` applique le filtre publié avec l'API HTML de WordPress 7.2 et écrit `pages/wp-rendu.html`, que le banc charge. Le balisage d'origine suit la fonction `save` du bloc dans WordPress 7.2 ; aucun site WordPress n'est lancé.
13. **Extrait de console** (`controle-tableaux.js`) : titre lu par `caption` comme par `aria-labelledby` ; bloc WordPress d'origine et tableau nu « (sans titre) », bloc filtré nommé, tableau de mise en page ignoré.
