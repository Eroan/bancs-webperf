# Protocole : blocs maison, gabarits et styles d'un thème à blocs en base, blocs GenerateBlocks 1.x

Écrit le 2026-12-22, avant la série. Banc de comportement : aucune durée, aucun poids de page.

## Questions

1. **Blocs maison.** Trois façons d'enregistrer un bloc rendu par PHP (`block.json` avec `render`, PHP seul avec
   `autoRegister`, bloc ACF déclaré par la clé `acf` de `block.json`, ici avec Secure Custom Fields) : feuilles et scripts
   chargés seulement sur la page qui porte le bloc ? disponible dans l'éditeur sans JavaScript ? que reste-t-il à l'écran
   une fois l'extension désactivée ?
2. **Thème à blocs.** Un gabarit modifié par l'API vit en base : prime-t-il sur le fichier du thème, survit-il à une
   modification du fichier et à un changement de thème, que rend sa suppression ? Même question pour les styles globaux.
   Un `wp_template` inséré sans le terme `wp_theme` est-il pris ?
3. **GenerateBlocks 1.x.** Des blocs `container` et `headline` de la première génération sont-ils rendus et stylés par la
   2.5.2 avec l'option `gb_use_v1_blocks` absente ? Les transformations 1.x vers 2.x que l'éditeur propose bloc par bloc
   s'appellent-elles par script (`wp.blocks.switchToBlockType`), sur tout un contenu, sans perdre les styles ?

## Montage

- Docker, conteneurs préfixés `edl-generatepress-gutenberg`, supprimés à la fin : `wordpress:7.2-php8.4-apache`,
  `mariadb:11.4`, `wordpress:cli-php8.4` ; installation neuve.
- Extension `blocs-banc` (ce dossier) : les trois blocs. Secure Custom Fields 6.9.12.1, GenerateBlocks 2.5.2,
  GeneratePress 3.6.1, depuis wordpress.org (empreintes dans `vendor/SHA256SUMS-zips`).
- Scènes en PHP lancées par `wp eval-file`, pages lues par `curl`, éditeur ouvert par Playwright, qui pilote le Chrome
  installé sur le poste, avec le compte administrateur jetable de l'installation.
- Ajouté après une première série, avant celle qui est publiée : seconde page de blocs 1.x (grille 60/40, tailles par
  appareil, bouton avec survol, conteneur à enveloppe intérieure), convertie par `conversion-page.js`, le code publié dans
  le wiki ; géométrie relevée à 1280, 900 et 375 px avant et après ; décompte des contenus qui portent un bloc 1.x.

## Attendus (écrits avant la série)

- `style`, `viewStyle` et `viewScript` absents de la page sans bloc ; les trois blocs rendus sur la page qui les porte ;
  bloc `render` seul inconnu de l'éditeur, bloc `autoRegister` et bloc ACF connus ; après désactivation, rien à l'écran.
- Gabarit en base prioritaire sur le fichier, conservé mais inactif sous un autre thème, fichier rendu après
  suppression ; gabarit sans terme `wp_theme` ignoré.
- Blocs 1.x rendus et stylés sans l'option ; transformations appelables par script, couleurs conservées.

## Limites

- Secure Custom Fields est un fork d'ACF : le comportement d'ACF PRO, payant, n'est pas testé.
- Une version de chaque outil ; un seul thème à blocs (Twenty Twenty-Five).
