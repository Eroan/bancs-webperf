# Protocole : ce que le .htaccess commande sous OpenLiteSpeed, et quand

Question : sous OpenLiteSpeed, quelles directives d'un `.htaccess` d'Apache agissent, une modification est-elle prise en
compte sans redémarrage, et que devient PHP (OPcache, requêtes en cours) au redémarrage doux ?

Écrit avant la mesure (2026-12-22).

## Montage

Image officielle `litespeedtech/openlitespeed:1.9.6-lsphp84`, hôte virtuel `localhost` du modèle livré (réécriture et
`autoLoadHtaccess` actifs). Un fichier témoin par directive.

## Attendu

Imprimé par `scenario.sh` ; « ? » quand la documentation ne tranche pas. D'après la documentation d'OpenLiteSpeed :
redémarrage nécessaire après toute modification, seules les règles de `mod_rewrite` sont lues, les autres directives
sont ignorées.

## Ajout au second passage

Un seul `curl` après une modification donnait des réponses contradictoires (huit processus de travail). Le second passage
envoie 40 requêtes à chaque relevé et compte les réponses.

## Limites

- OpenLiteSpeed seulement : LiteSpeed Enterprise, sous licence, n'est pas testé.
- Une version, la configuration livrée avec l'image.

## Rejouer

```bash
bash run.sh
```
