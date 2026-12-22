# Protocole : mettre à jour une boutique PrestaShop 8.2 par le module Update Assistant, en ligne de commande

Écrit le 2026-12-22, avant la série.

## Question

Les commandes documentées du module (`autoupgrade`) mènent-elles une boutique 8.2.6 à la 8.2.9, puis à la 9.2.2, et la
restauration ramène-t-elle à l'état de départ ? Que deviennent les retouches faites hors des emplacements prévus ?

## Montage

- `monter.sh` : image officielle `prestashop/prestashop:8.2.6-8.1-apache`, MariaDB 11.4, données de démonstration.
- Module 7.6.7, archive de la page des versions du dépôt `PrestaShop/autoupgrade` (`SHA256SUMS`), dézippé dans `modules/`
  sans l'installer (la documentation dit que la ligne de commande n'en a pas besoin).
- Témoins posés avant la première mise à jour (`temoins.sh`) :
  1. une surcharge de classe `override/classes/Product.php` ;
  2. une ligne ajoutée à un gabarit du thème natif, `themes/classic/templates/index.tpl` ;
  3. une ligne ajoutée au gabarit d'un module natif, `modules/ps_banner/ps_banner.tpl` ;
  4. un fichier d'un thème à part, `themes/bancenfant/` (thème enfant déclaré par `parent: classic`, non activé) ;
  5. un module maison minimal, `modules/bancmaison`, installé et actif.
- `maj.sh` : sauvegarde, contrôles et mise à jour vers la version recommandée ; contrôles et mise à jour par le canal
  `online` ; puis restauration de la première sauvegarde. Après chaque étape : version en base et dans les fichiers,
  code HTTP de l'accueil et d'une page produit, état des témoins.

## Limites

- Boutique de démonstration, sans module tiers ni thème du commerce, un seul PHP (8.1) : ne dit rien de la
  compatibilité d'une boutique réelle.
- Les durées sont indicatives (machine partagée, série non chronométrée).
