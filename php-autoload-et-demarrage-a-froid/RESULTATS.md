# Résultats : autoload de Composer, préchargement et premier affichage après un redémarrage de PHP

Série du 2026-12-23, PHP 8.4.28 (FPM, un processus), Composer version 2.10.3, WordPress 7.2, disque local rapide, pages de code déjà en mémoire.

Témoins : conformes.

## Charger 300 classes sur 3 000 (µs, 150 pages)

| Autoload | Contrôle des dates des fichiers | Durée |
|---|---|---|
| PSR-4, réglage par défaut | à chaque page | 564 (446 à 954) |
| PSR-4, réglage par défaut | jamais | 402 (288 à 552) |
| table de classes (-o) | à chaque page | 440 (271 à 1 051) |
| table de classes (-o) | jamais | 92 (56 à 176) |
| table seule (-a) | à chaque page | 338 (225 à 744) |
| table seule (-a) | jamais | 93 (58 à 152) |
| table seule (-a) | toutes les 2 s | 100 (58 à 256) |
| table seule (-a), préchargement | jamais | 41 (17 à 198) |
| table seule (-a), OPcache coupé | sans objet | 9 852 (8 987 à 11 688) |

## Accueil de WordPress après un redémarrage de PHP-FPM (ms, quinze redémarrages)

| OPcache | Première page | Quatrième page |
|---|---|---|
| OPcache en mémoire seulement | 217 (210 à 225) | 19 (17 à 20) |
| avec cache sur disque | 39 (39 à 40) | 17 (16 à 17) |
| cache sur disque seulement | 34 (33 à 43) | 30 (29 à 35) |
| OPcache coupé | 91 (89 à 104) | 87 (85 à 93) |

Cache sur disque après ces pages : 512 fichiers, 25936 Ko.

## Code servi après modification d'un fichier

| Contrôle des dates | sans rien faire | après opcache_reset() | après redémarrage de PHP-FPM | dossier vidé, puis redémarrage |
|---|---|---|---|---|
| à chaque page, avec cache sur disque | nouveau | nouveau | nouveau | nouveau |
| jamais, avec cache sur disque | ancien | ancien | ancien | nouveau |
| jamais, sans cache sur disque | ancien | nouveau | nouveau | nouveau |

## Démarrage de PHP-FPM avec `opcache.preload`

| Liste de préchargement | Démarrage |
|---|---|
| classe mère absente | réussi |
| fichier de la liste supprimé | refusé (code 70) |
