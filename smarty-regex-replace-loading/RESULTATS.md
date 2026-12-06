# Résultats : `regex_replace` qui pose `loading="lazy"` dans un bloc HTML de Smarty

Série `serie-2026-12-06T15-25.jsonl`, Smarty 5.9.1, PHP 8.5.13, gabarit `tpl/bloc.tpl` (bloc publié). Protocole : `PROTOCOLE.md`.

## Témoin

- OK : bloc sans image rendu inchangé

## Cas

| Cas | Entrée | Sortie | Conforme à l'attendu |
|---|---|---|---|
| image simple | `<img src="a.jpg" alt="x">` | `<img src="a.jpg" alt="x" loading="lazy">` | oui |
| auto-fermante | `<img src="a.jpg" />` | `<img src="a.jpg" loading="lazy"/>` | oui |
| loading déjà posé | `<img src="a.jpg" loading="eager">` | `<img src="a.jpg" loading="eager">` | oui |
| data-loading seul | `<img data-loading="x" src="a.jpg">` | `<img data-loading="x" src="a.jpg" loading="lazy">` | oui |
| apostrophe dans le texte voisin | `<p>L'offre</p><img src="b.png">` | `<p>L'offre</p><img src="b.png" loading="lazy">` | oui |
| deux images | `<img src="a.jpg"><img src="b.jpg" loading="lazy">` | `<img src="a.jpg" loading="lazy"><img src="b.jpg" loading="lazy">` | oui |
| majuscules (IMG) | `<IMG SRC="a.jpg">` | `<IMG SRC="a.jpg" loading="lazy">` | oui |
| témoin négatif : aucune image | `<p>texte</p><picture></picture>` | `<p>texte</p><picture></picture>` | oui |
| limite connue : > dans une valeur d'attribut | `<img alt="a>b" src="c.jpg">` | `<img alt="a loading="lazy">b" src="c.jpg">` | oui |

8/8 cas ordinaires conformes ; limite connue reproduite : oui (attribut inséré dans la valeur `alt`).

