# Exporter la base pendant que le site sert du trafic

Question : que ressentent les visiteurs pendant un export, selon ses options et le compresseur ?

MariaDB 11.4 et MySQL 8.4 dans des conteneurs limités à deux processeurs, données en mémoire (`--tmpfs`), buffer pool de 2 Go, base d'environ 1,1 Go à la forme de WordPress (100 000 articles, 2 000 000 de métadonnées). Trafic : quatre visiteurs, 25 pages par seconde chacun, quatre lectures par page ; une page sur cinq écrit aussi (métadonnée, option, commande). L'attente se compte depuis l'heure prévue de la page : une page bloquée retarde les suivantes, comme pour un vrai visiteur. L'export tourne dans le conteneur de la base, fichier écrit en mémoire. Seules les pages prévues pendant l'export comptent. Ordre tiré au sort.

Attentes, écrites après un passage pilote et avant la série :

1. Les options d'usine verrouillent les tables : les écritures attendent la fin de l'export.
2. `--single-transaction` ne bloque ni lecture ni écriture.
3. gzip allonge l'export ; zstd à son niveau 3 l'allonge peu, pour un fichier de taille voisine.

Lecture du cas « aucun export » : ses durées sont plus longues que pendant un export, parce que la machine virtuelle s'endort entre deux pages et se réveille à chacune. Il montre seulement qu'aucune page n'attend sans export ; il ne permet pas de dire qu'un export accélère les lectures, ni de chiffrer un petit ralentissement.

Limites : tables InnoDB seulement (une table MyISAM n'est pas figée par `--single-transaction`) ; disque absent du banc, alors qu'en production la lecture de la base et l'écriture du fichier s'y ajoutent ; base entière en mémoire.
