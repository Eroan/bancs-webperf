# Protocole : codes courts cités par des entités, sous WordPress 7.2

Question : un contenu qui cite un code court (documentation, tutoriel) et passe par les filtres kses à
l'enregistrement reste-t-il cité au rendu, selon la forme écrite : crochets nus, entités `&#91;`, `&#091;` ou
`&lbrack;`, crochets doublés, crochet ouvrant isolé dans une balise ? Que fait l'analyseur par défaut de WordPress 7.2
des entités, et que fait l'ancien, rétabli par le filtre `wp_kses_force_legacy_parser` ?

## Montage

`run.sh` monte un WordPress jetable (images Docker `wordpress:php8.6-apache`, `wordpress:cli-php8.6`, `mariadb:11.4`,
base en mémoire), attend la base par une requête réelle depuis le conteneur client, installe le site, puis lance
`b/kses.php` par `wp eval-file`. Ce script enregistre un code court factice `sitemap` qui renvoie un marqueur,
applique `wp_kses_post()` puis `do_shortcode()` à chaque forme, deux fois : analyseur par défaut, puis filtre
`wp_kses_force_legacy_parser` à vrai. Les ressources du banc (préfixe `banc-kses-`) sont retirées à la sortie.

## Instruments

Chaîne stockée, chaîne rendue, présence du marqueur. Témoins, pour chaque analyseur : crochets nus exécutés, crochet
ouvrant dans une balise cité. `synthese.py` sort en erreur sinon.

## Limites

- `wp_kses_post()` appelé directement : l'enregistrement d'un article par l'éditeur ou par WP-CLI n'est pas exercé,
  ni le rendu par `the_content` en entier (seul `do_shortcode()` l'est).
- Une seule version de WordPress, celle de l'image du jour ; les versions antérieures ne sont pas rejouées.

## Rejouer

```bash
bash run.sh
```
