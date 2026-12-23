# Protocole : ce que coûte la revérification des fichiers par OPcache

## Question

`opcache.validate_timestamps=1` fait relire la date de chaque fichier, au plus une fois toutes les `opcache.revalidate_freq` secondes. Combien d'appels système et de millisecondes par page WordPress à `revalidate_freq=0`, à 2 (défaut) et sans revérification ?

## Montage

- WordPress 7.2 et WooCommerce 11.4.0, 16 produits, sans cache de page. Trois PHP-FPM d'un processus sur les mêmes fichiers, qui ne diffèrent que par ces deux réglages.
- Une requête à la fois, réglage tiré au sort à chaque tour, pages chauffées avant.
- Appels système comptés par `strace` sur le processus du pool pendant une page, juste après une autre (0 s) puis après 3 s de pause.

## Attendus écrits avant la série

À 0 : un appel par fichier chargé à chaque page. À 2 : autant, mais seulement après la pause. Sans revérification : aucun sur les fichiers en cache. Écart de durée sous la milliseconde sur un disque local.
Témoins : réglages lus dans la requête, fichiers en cache, pages complètes.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ : les écarts de quelques pour cent ne sont pas à interpréter.
Disque local de la machine virtuelle : sur un stockage en réseau (NFS de certains mutualisés), chaque appel peut coûter un aller-retour.

## Rejouer

`bash run.sh 120 && python3 synthese.py`
