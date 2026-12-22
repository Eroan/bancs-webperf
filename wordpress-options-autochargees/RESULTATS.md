# Résultats

Produit par `synthese.py` depuis `brut/`.

## Versions

```
7.2
WP-CLI 2.12.0
PHP 8.4.29
mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper
```

## Page d'accueil sans cache objet persistant (40 requêtes par état et par passage)

Options d'essai de 100 Ko chacune. A : états croissants ; B : états décroissants.

| Passage | Options ajoutées | Options chargées | Octets chargés | Lecture d'alloptions, médiane (ms) | Page, médiane [Q1 ; Q3] (ms) | Mémoire de pointe (Mo) |
|---|---|---|---|---|---|---|
| A | 0 en on | 119 | 57215 | 0.2 | 20 [20 ; 23] | 4.6 |
| A | 10 en on | 129 | 1057215 | 0.4 | 24 [22 ; 26] | 5.6 |
| A | 50 en on | 169 | 5057215 | 1.4 | 26 [25 ; 27] | 12.8 |
| A | 200 en on | 319 | 20057215 | 6.0 | 46 [40 ; 58] | 42.2 |
| A | 200 en off | 119 | 57215 | 0.2 | 23 [22 ; 25] | 4.6 |
| B | 200 en off | 119 | 57215 | 0.2 | 21 [20 ; 23] | 4.6 |
| B | 200 en on | 319 | 20057215 | 5.1 | 33 [31 ; 35] | 42.2 |
| B | 50 en on | 169 | 5057215 | 1.4 | 24 [23 ; 26] | 12.8 |
| B | 10 en on | 129 | 1057215 | 0.5 | 25 [24 ; 27] | 5.6 |
| B | 0 en on | 119 | 57215 | 0.2 | 25 [23 ; 29] | 4.6 |

Le mu-plugin relit `alloptions` à froid une seconde fois pour la chronométrer : la page porte donc deux lectures, une de plus qu'un site normal.

## Valeur d'autoload écrite selon l'appel

```
add_option petite, sans parametre : auto
add_option 160 Ko, sans parametre : auto-off
add_option 160 Ko, true : on
add_option petite, false : off
auto, puis valeur portee a 160 Ko : auto-off
auto-off, puis valeur redevenue petite : auto
ancienne ligne yes, puis valeur portee a 160 Ko : yes
wp_set_option_autoload( false ) : off
off, puis update_option sans parametre : off
off, puis update_option avec true : on
meme valeur, update_option avec false (valeur inchangee) : on
```

## Commandes

```
$ wp option list --autoload=on --format=total_bytes
1255670
$ wp option list --autoload=on --fields=option_name,size_bytes,autoload --format=csv | sort -t, -k2 -rn | head
banc_grosse,900000,on
banc_2,100000,on
banc_1,100000,on
banc_0,100000,on
_transient_wp_styles_for_blocks,26553,on
_transient_wp_core_block_css_files,24384,on
wp_user_roles,3133,on
cron,1214,on
_transient_doing_cron,33,on
ping_sites,27,on
$ SQL par préfixe
prefixe	n	ko
banc	4	1172
	3	50
wp	6	3
widget	18	1
cron	1	1
$ santé du site
critical : Autoloaded options are configuration settings for plugins and themes that are automatically loaded with every page load in WordPress. Having too many autoloaded options can slow down your site. Your site has 123 autoloaded options (size: 1 MB) in the options table, which could cause your site to be slow. You can review the options being autoloaded in your database and remove any options that are no longer needed by your site.
$ wp option get-autoload banc_grosse
on
$ wp option set-autoload banc_grosse off
Success: Updated autoload value for 'banc_grosse' option.
$ wp option get-autoload banc_grosse
off
$ wp option list --autoload=on --format=total_bytes
355670
$ wp option set-autoload banc_grosse on
Success: Updated autoload value for 'banc_grosse' option.
```
