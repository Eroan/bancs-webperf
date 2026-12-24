# Ce que coûte un WordPress en français

## Question

Combien de temps et de mémoire ajoute la traduction française d'une boutique, page par page ? Le format `.l10n.php` l'annule-t-il ? Que devient un tampon de chaînes internées d'OPcache laissé à 8 Mo ?

## Montage

- WordPress 7.2 sous PHP 8.4 (Apache), WooCommerce 11.4.1, Storefront, Yoast SEO, Contact Form 7, Redirection. 130 produits. MariaDB 11.4 en mémoire. Traductions installées par WP-CLI.
- Cinq conteneurs sur les mêmes fichiers et la même base, quatre cœurs chacun, OPcache de 512 Mo : anglais ; français ; français forcé au format `.mo` (`translation_file_format`) ; anglais et français avec un tampon de chaînes de 8 Mo, les trois autres en ayant 32.
- Sept pages : article, boutique, fiche produit variable, panier d'un client qui a un produit, tableau de bord, liste des produits, éditeur d'un article. Une requête à la fois, cas tiré au sort à chaque tour, huit tours à vide.
- Relevés : durée totale côté client, pic de mémoire de la requête, fichiers `.l10n.php` inclus, état d'OPcache en fin de série.
- Témoins : réponses 200, langue de la balise `html`, produit présent dans le panier, aucun fichier `.l10n.php` inclus en anglais ni en `.mo`.

## Attendus écrits avant la série

Français en `.l10n.php` : 5 % de plus au plus sur les pages publiques, un peu plus dans l'administration. Français en `.mo` : 15 à 30 % de plus et plusieurs mégaoctets par requête. Tampon de 8 Mo plein dans les deux langues, écart de durée non mesurable en anglais, visible en mémoire partagée.

## Limites

Pas de cache de page ni de cache d'objets. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 40 && python3 synthese.py`
