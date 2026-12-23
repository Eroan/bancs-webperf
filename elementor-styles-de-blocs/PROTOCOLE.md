# Protocole : Elementor et la feuille complète des styles de blocs

## Question

Elementor pose un filtre qui coupe le tampon de sortie de WordPress 6.9 et plus, et la feuille complète des styles de blocs revient sur
les pages en blocs d'un thème classique. Relevé une première fois avec Elementor 4.3.5 et WordPress 7.1.3 : est-ce toujours vrai avec
Elementor 4.4.4, sur WordPress 7.1.5 et 7.2 ?

## Montage

- Images officielles `wordpress:7.1.5-php8.4-apache` et `wordpress:7.2-php8.4-apache`, MariaDB 11.4 ; thème GeneratePress et extension
  Elementor pris sur wordpress.org (`dl/`, hors dépôt), aucune autre extension.
- Une page d'un paragraphe en blocs ; une page Elementor (conteneur, titre, texte, bouton) enregistrée par l'API de documents d'Elementor.
- Trois états dans l'ordre : sans Elementor, Elementor actif, Elementor actif avec le mu-plugin `mu/correctif.php.txt`.

## Relevés

Pour chaque page servie à un visiteur anonyme : code HTTP, valeurs de `wp_should_output_buffer_template_for_enhancement()` et
`wp_should_load_block_assets_on_demand()` (lues par WP-CLI), feuilles liées dans le HTML, poids brut et poids après `gzip -6`.
Témoins : code 200 partout, texte du paragraphe présent, page Elementor enregistrée. Les poids des feuilles de Google Fonts dépendent du
User-Agent : ils sont exclus des totaux.

## Attendus

Feuille `block-library/style.min.css` absente sans Elementor, présente avec, absente avec le correctif, sur les deux versions.
Le rendu visuel n'est pas comparé ici.
