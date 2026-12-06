# Protocole : le filtre `regex_replace` publié pose-t-il `loading="lazy"` sans casser les balises ?

Écrit le 2026-12-06, avant la série. Les essais précédents (2026-10-02 sous Smarty 3.1.48, 4.3.4, 4.5.7 et 5.8.4 ;
2026-11-07 par `preg_replace` sous PHP 8.5.6) n'ont pas été publiés ; un essai de tri du 2026-12-06 sous Smarty
5.9.1 a donné les cinq premiers attendus.

## Question

Dans un thème PrestaShop, le HTML d'un élément de méga-menu passe par un filtre Smarty qui ajoute
`loading="lazy"` à chaque `<img>` qui n'en a pas. Le bloc publié (fiche du wiki
`prestashop-images-prioritaires-et-chargement-differe`, section « Variante par filtre ») :

```smarty
<div class="html-block">
{$sub_menu_item.text|regex_replace:'/(<img\b(?![^>]*\sloading=)[^>]*?)\s*(\/?>)/i':'$1 loading="lazy"$2' nofilter}
</div>
```

Sous Smarty 5.9.1, quelle sortie donne-t-il sur les formes de balises courantes, et la limite connue (un `>` dans une
valeur d'attribut) est-elle toujours là ?

## Montage

- `tpl/bloc.tpl` : le bloc ci-dessus, extrait tel quel de la fiche le 2026-12-06.
- `composer.json` : `smarty/smarty` 5.9.1 (`composer install`).
- `banc.php` rend le gabarit pour chaque entrée de `cas.json` (compilation forcée à chaque rendu) et imprime la sortie
  entre les balises du `div`.
- `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série, champ `attendu` de `cas.json`)

| Cas | Attendu |
|---|---|
| image simple | attribut ajouté en fin de balise |
| auto-fermante `<img … />` | attribut posé avant `/>`, sans espace devant `/>` |
| `loading` déjà posé | balise inchangée |
| `data-loading` seul | attribut ajouté (l'anticipation exige un blanc avant `loading=`) |
| apostrophe dans le texte voisin | texte inchangé, attribut ajouté |
| deux images, la seconde déjà en `lazy` | attribut ajouté à la première seulement |
| balise en capitales | attribut ajouté (motif insensible à la casse) |
| aucune image (témoin négatif) | bloc inchangé |
| `>` dans `alt` (limite connue) | attribut inséré dans la valeur de `alt` : `<img alt="a loading="lazy">b" …>` |

## Limites

- Smarty 5.9.1 seul ; le rendu dans un thème PrestaShop réel (module de méga-menu, échappement préalable) n'est pas
  rejoué.
