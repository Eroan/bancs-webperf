# Protocole : poids et balisage d'une même page sous six thèmes WordPress

Écrit le 2026-12-22, avant la série.

## Question

À contenu identique (blocs du cœur, aucune extension), que coûte le thème : HTML, feuilles de style, scripts, jQuery,
nombre d'éléments, polices tierces ? Thèmes : GeneratePress, Kadence, Astra, Blocksy, Hello Elementor et le thème à
blocs du cœur, Twenty Twenty-Five.

## Montage

- Docker, conteneurs préfixés `edl-generatepress-gutenberg-themes`, réseau et volume dédiés, supprimés à la fin :
  `wordpress:7.2-php8.4-apache`, `mariadb:11.4`, `wordpress:cli-php8.4`.
- Installation neuve, archives des thèmes prises sur wordpress.org (empreintes dans `vendor/SHA256SUMS-zips`), réglages
  d'une installation neuve, aucune extension active.
- Une page et un article au même contenu : titre `h2`, paragraphe, trois colonnes (`h3` et paragraphe), un bouton, ni
  image ni icône. Un menu classique de cinq entrées dont un sous-menu, affecté à l'emplacement principal du thème.
  Twenty Twenty-Five n'a pas d'emplacement de menu : son bloc Navigation affiche la liste des pages publiées.
- `banc.mjs` : Chrome installé sur le poste, piloté par Playwright, 412 × 823, profil neuf par passage, attente `load` puis 2 s. Relève le HTML et
  chaque ressource, compressés en gzip niveau 6 ; octets des `<style>` et `<script>` en ligne ; éléments de la page et
  profondeur maximale ; présence de jQuery ; hôtes tiers. Deux passages par page, témoins de stabilité.
- Banc de poids : aucune durée mesurée, charge de la machine non gardée.

## Attendus (écrits avant la série)

- GeneratePress et Hello Elementor : les plus légers ; Astra, Kadence et Blocksy : davantage de CSS en ligne ou en
  fichier ; aucun thème ne charge jQuery sur cette page ; aucune police tierce sans réglage.
- Twenty Twenty-Five : une seule petite feuille, polices servies par le site, module de scripts du bloc Navigation.

## Témoins

- Code 200 ; le texte « Contenu du banc » présent dans le HTML ; thème actif lu dans `installation.txt` ; deux passages
  identiques.

- Le worker `blob:` du détecteur d'emoji du cœur (nom aléatoire, corps vide) est écarté des ressources comparées.
- Première série écartée : l'entrée de sous-menu était restée au premier niveau (paramètre WP-CLI erroné), corrigé avant la
  série publiée.

## Limites

- Réglages neufs : un site réel ajoute la version payante du thème, un constructeur et des extensions.
- Le poids n'est pas la vitesse ressentie ; ni LCP ni INP ici.
