# Protocole : coût des options de `WP_Query`, et latence entre PHP et la base

## Questions

1. Que coûtent, sur 20 000 articles, les réglages courants de `WP_Query` : comptage de la pagination, champs chargés, caches de métadonnées, tri aléatoire,
   filtre par métadonnée ou par taxonomie, pagination profonde ?
2. Combien de millisecondes une page WordPress perd-elle par dixième de milliseconde d'aller-retour vers la base ? Socket, TCP local, TCP distant, TLS, connexion
   persistante.

## Montage

- WordPress 7.2 (`wordpress:7.2-php8.4-apache`), MariaDB 11.4 en mémoire (`--tmpfs`, réglages d'usine, soit 128 Mo de buffer pool), un seul hôte Docker.
- 20 000 articles publiés (corps de 3 Ko), dix métadonnées chacun, une taxonomie `couleur` et une métadonnée `_couleur` de mêmes valeurs (20, réparties également).
  Lignes insérées en SQL dans la forme qu'écrit WordPress, comptages des termes recalculés, `ANALYZE TABLE` ensuite.
- Requêtes : `requetes.php` par `wp eval-file`, 15 passages après un échauffement, cache objet vidé avant chaque passage (`wp_cache_flush()`), ordre des cas tourné.
  Relevés : durée de `new WP_Query` et de l'usage dit, nombre de requêtes SQL, nombre d'articles trouvés.
- Latence, requêtes isolées : `latence.php`, 1 000 lectures d'une option par son nom, connexion par socket Unix, TCP sur 127.0.0.1, TCP par le réseau Docker, puis
  ce réseau avec 0,5, 1 et 2 ms ajoutées (`tc netem` côté base) ; coût d'une connexion neuve, avec et sans TLS, et persistante.
- Latence, page : accueil du thème Twenty Twenty-Five servi par Apache, 20 passages, durée totale du premier octet, nombre de requêtes imprimé par un mu-plugin.

## Témoins

20 000 articles, 200 000 métadonnées et 20 000 relations comptés par `COUNT(*)` ; les deux filtres (métadonnée, taxonomie) trouvent le même nombre d'articles ;
l'écart de la page est proportionnel à l'aller-retour mesuré, à 20 % près. (`netem` ajoute environ un demi-milliseconde au délai posé : tout se rapporte à l'aller-retour mesuré par requête.)

## Rejouer

`bash run.sh && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
