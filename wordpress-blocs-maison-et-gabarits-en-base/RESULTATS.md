# Résultats : blocs maison, gabarits en base, blocs GenerateBlocks 1.x

Série `serie-2026-12-22T12-46`.

## Installation

```
WordPress 7.2
name,version,status
blocs-banc,1.0,active
generateblocks,2.5.2,active
secure-custom-fields,6.9.12.1,active
blocs-v1-grille 4
sans-bloc 5
avec-blocs 6
blocs-v1 7
```

## Blocs maison sur le site public

| Thème | Page | Rendu | Feuilles et script chargés |
|---|---|---|---|
| generatepress | avec-blocs | rendu dynamique oui, php-seul oui, acf oui | style oui, viewStyle oui, viewScript oui, style acf oui |
| generatepress | sans-bloc | rendu dynamique non, php-seul non, acf non | style non, viewStyle non, viewScript non, style acf non |
| twentytwentyfive | avec-blocs | rendu dynamique oui, php-seul oui, acf oui | style oui, viewStyle oui, viewScript oui, style acf oui |
| twentytwentyfive | sans-bloc | rendu dynamique non, php-seul non, acf non | style non, viewStyle non, viewScript non, style acf non |

## Blocs connus de l'éditeur

| Option | Bloc | Connu de l'éditeur | Proposé à l'insertion |
|---|---|---|---|
| gb_use_v1_blocks absente | `banc/dynamique` | non | non |
| gb_use_v1_blocks absente | `banc/php-seul` | oui | oui |
| gb_use_v1_blocks absente | `acf/carte` | oui | oui |
| gb_use_v1_blocks absente | `generateblocks/container` | oui | non |
| gb_use_v1_blocks absente | `generateblocks/element` | oui | oui |
| gb_use_v1_blocks = 1 | `banc/dynamique` | non | non |
| gb_use_v1_blocks = 1 | `banc/php-seul` | oui | oui |
| gb_use_v1_blocks = 1 | `acf/carte` | oui | oui |
| gb_use_v1_blocks = 1 | `generateblocks/container` | oui | oui |
| gb_use_v1_blocks = 1 | `generateblocks/element` | oui | non |

## GenerateBlocks 1.x

- option gb_use_v1_blocks : absente
- rendu oui, conteneur oui, CSS du conteneur oui, CSS du titre oui

## Conversion 1.x vers 2.x par l'API de l'éditeur

- contenus portant un bloc 1.x avant : page publish 2;;
- blocs-v1 : refusés au moins une fois : [] ; reste en 1.x : rien ; blocs 2.x : 2 ; blocs invalides 0 ; enregistré true
- blocs-v1 : valeurs présentes avant : abcdef 123456  ; après : abcdef 123456
- blocs-v1-grille : refusés au moins une fois : [generateblocks/container dddd4444, generateblocks/container eeee5555, generateblocks/container aabb7777] ; reste en 1.x : generateblocks/container aabb7777 ; blocs 2.x : 6 ; blocs invalides 0 ; enregistré true
- blocs-v1-grille : valeurs présentes avant : 31px 11px 33px 21px 0a0b0c 0d0e0f fafbfc  ; après : 31px 11px 33px 21px 0a0b0c 0d0e0f fafbfc
- géométrie à 1280, 900 et 375 px, avant puis après : 1280 px [GRILLE un x 80 y 326 l 432 taille 33px, GRILLE deux x 542 y 326 l 278 taille 33px, BOUTONV1 x 80 y 388 l 89 taille 17px] ; 900 px [GRILLE un x 40 y 326 l 306 taille 33px, GRILLE deux x 376 y 326 l 194 taille 33px, BOUTONV1 x 40 y 388 l 89 taille 17px] ; 375 px [GRILLE un x 30 y 296 l 315 taille 21px, GRILLE deux x 30 y 373 l 315 taille 21px, BOUTONV1 x 30 y 420 l 89 taille 17px] ; 1280 px [GRILLE un x 80 y 326 l 426 taille 33px, GRILLE deux x 536 y 326 l 284 taille 33px, BOUTONV1 x 80 y 388 l 89 taille 17px] ; 900 px [GRILLE un x 40 y 326 l 250 taille 33px, GRILLE deux x 320 y 326 l 250 taille 33px, BOUTONV1 x 40 y 388 l 89 taille 17px] ; 375 px [GRILLE un x 30 y 296 l 315 taille 21px, GRILLE deux x 30 y 373 l 315 taille 21px, BOUTONV1 x 30 y 420 l 89 taille 17px]
- contenus portant un bloc 1.x après : page publish 1;;

## Après désactivation d'une extension

- Secure Custom Fields : dynamique oui, acf non, donnée visible non, témoin oui
- blocs-banc : dynamique non, php-seul non, témoin oui
- GenerateBlocks : titre v1 oui, conteneur v1 non

## Gabarit d'un thème à blocs

- installation neuve : thème twentytwentyfive  :  gabarit page : source theme, fichier du thème true  :  wp_template 0, wp_template_part 0, wp_global_styles 2 : GABARITBASE non, GABARITFICHIER non
- PUT 200 source custom wp_id 16
- modifié par l'API : thème twentytwentyfive  :  gabarit page : source custom, fichier du thème true  :  wp_template 1, wp_template_part 0, wp_global_styles 2 : GABARITBASE oui, GABARITFICHIER non
- fichier du thème modifié ensuite : thème twentytwentyfive  :  gabarit page : source custom, fichier du thème true  :  wp_template 1, wp_template_part 0, wp_global_styles 2 : GABARITBASE oui, GABARITFICHIER non
- thème GeneratePress actif : thème generatepress  :  gabarit page : source custom, fichier du thème false  :  wp_template 1, wp_template_part 0, wp_global_styles 2 : GABARITBASE non, GABARITFICHIER non
- retour à Twenty Twenty-Five : thème twentytwentyfive  :  gabarit page : source custom, fichier du thème true  :  wp_template 1, wp_template_part 0, wp_global_styles 2 : GABARITBASE oui, GABARITFICHIER non
- DELETE 200 DELETE sur un gabarit de fichier : 400 rest_invalid_template
- après suppression : thème twentytwentyfive  :  gabarit page : source theme, fichier du thème true  :  wp_template 0, wp_template_part 0, wp_global_styles 2 : GABARITBASE non, GABARITFICHIER oui
- inséré oui, source sans terme : theme source avec terme : custom

## Styles globaux

- avant : fedcba non
- POST 200 wp-global-styles-twentytwentyfive {"styles":{"color":{"background":"#fedcba"}},"settings":[],"isGlobalStylesUserThemeJSON":true,"version":3}
- après : fedcba oui
- wp post list : post_name,post_status wp-global-styles-generatepress,publish wp-global-styles-twentytwentyfive,publish
- publication supprimée : fedcba non

## Export du thème

- 239 fichiers, theme.json oui, templates/page.html oui
