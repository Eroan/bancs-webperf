# Protocole : sérialisation et compression du cache objet WordPress (phpredis)

## Question

Sur les valeurs qu'un WordPress écrit réellement dans Redis, combien de mémoire gagnent igbinary, lzf, lz4 et zstd, et que coûtent-ils au processeur par page ?

## Montage

- Valeurs : celles d'un WordPress 7.2 et WooCommerce 11.4 avec 200 produits (descriptions de 220 mots tirés au hasard : un texte répété se comprimerait trop bien), relevées par un `object-cache.php` de banc qui note chaque valeur écrite sur cinq pages
  (accueil, boutique, catégorie, produit, panier), dédoublonnées par clé ; écrites dans `brut/`, non publiées (elles contiennent des clés de session du banc).
- phpredis 6.4.0 (PHP 8.4.28), Redis 8.10.2, même conteneur, TCP local. Huit réglages : `SERIALIZER_PHP` ou `SERIALIZER_IGBINARY` × aucune compression, LZF, LZ4, ZSTD
  (niveau d'usine).
- Mesures : mémoire du jeu entier (`MEMORY USAGE` sommé), durée d'écriture puis de lecture de tout le jeu, une clé à la fois, 20 passages, ordre tourné ; et temps
  par taille de valeur (moins de 1 Ko, 1 à 10 Ko, plus de 10 Ko).
- Rejeu sur le même jeu avec 0,76 ms d'aller-retour environ (`tc netem`) : la compression gagne-t-elle quand Redis est sur un autre hôte ?

## Témoins

Chaque valeur relue est identique à la valeur écrite (`serialize()` comparé), dans les huit réglages.

## Rejouer

`bash run.sh && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
