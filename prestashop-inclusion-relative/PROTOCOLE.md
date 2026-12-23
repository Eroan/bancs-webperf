# Protocole : surcharger dans le thème un gabarit de module qui en inclut un autre (PrestaShop)

## Question

Un module inclut un partiel par chemin relatif (`{include file='./_partials/…'}`). Quand le thème surcharge le principal, le partiel, ou les
deux, quel fichier est rendu ? Relevé une première fois hors boutique le 2026-11-07, à rejouer dans une vraie boutique.

## Montage

- Image officielle `prestashop/prestashop:9.2.2-apache`, installation automatique, thème livré, MariaDB 11.4. Le dossier d'administration garde
  le nom `admin-dev` : avec un autre nom, l'installation de la 9.2.2 s'arrête sur l'absence de ce dossier.
- Module `bancrel/` accroché à `displayHome`, qui rend quatre fois son gabarit : inclusion relative ou par le préfixe `module:`, rendu par
  `$this->display(__FILE__, …)` ou par `$this->fetch('module:…')`.
- Cinq états dans le thème actif : aucune surcharge, partiel seul, principal seul, les deux, puis aucune (contrôle final). Compilation forcée et
  gabarits compilés vidés entre deux états. Rendu lu dans la page d'accueil servie, chaque gabarit nommant son origine.

## Témoins

HTTP 200 partout, quatre rendus par état, contrôle final identique au premier état.

## Rejouer

`bash run.sh 9.2.2-apache 8093 && python3 synthese.py`. Une seule exécution à la fois : les conteneurs portent un nom fixe.
