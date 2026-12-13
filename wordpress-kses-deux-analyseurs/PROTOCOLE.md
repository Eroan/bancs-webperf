# Protocole : `wp_kses()` sous les deux analyseurs de WordPress 7.2

Question : sur la version finale de WordPress 7.2, que rend `wp_kses()` avec la liste `$allowedposttags` pour des
entrées courantes d'un contenu (entités, esperluette nue, `script`, `style`, `noscript`, chevrons nus, SVG en ligne,
commentaires de blocs, balises en capitales, entrée tronquée, commentaire HTML malformé), avec l'analyseur par défaut
puis avec l'ancien, rétabli par le filtre `wp_kses_force_legacy_parser` ? Le banc rejoue sur la version livrée un
tableau relevé en octobre 2026 sur la branche de développement.

## Montage

`run.sh` monte un WordPress jetable (images Docker `wordpress:php8.6-apache`, `wordpress:cli-php8.6`, `mariadb:11.4`,
base en mémoire), attend la base par une requête réelle depuis le conteneur client, installe le site, puis lance
`b/kses.php` par `wp eval-file`. Ce script appelle `wp_kses( $entree, $allowedposttags )` sur chaque entrée, deux
fois : sans intervention, puis filtre `wp_kses_force_legacy_parser` à vrai. Il relève aussi la valeur du filtre sans
intervention et la présence de `wp_sanitize_html_kses()`. Les ressources du banc (préfixe `banc-kses2-`) sont
retirées à la sortie.

## Instruments

Chaîne rendue par `wp_kses()`, comparée entre les deux analyseurs. Témoins écrits avant le passage, pour chaque
analyseur : `<p>Bonjour</p>` sort inchangé ; la sortie de `Clic <script>alert(1)</script>!` ne contient plus de
balise `script`. `synthese.py` sort en erreur sinon.

## Limites

- `wp_kses()` appelé directement dans un WordPress chargé : l'enregistrement par l'éditeur ou par WP-CLI n'est pas
  exercé, ni `wp_kses_post()` et ses filtres.
- Une seule version de WordPress, celle de l'image du jour, et une seule version de PHP.
- Les entrées sont des cas d'école, pas un échantillon de contenus réels.

## Rejouer

```bash
bash run.sh
```
