# Protocole : modes de PHP-FPM, processus neuf et rafales

## Questions

1. Combien coûte une page servie par un processus neuf, face à un processus rodé, OPcache rempli ?
2. En `static`, `dynamic` et `ondemand` : première page après une pause, rafale de vingt pages, rafale de vingt pages qui attendent un service extérieur 500 ms ?

## Montage

- WordPress sans extension, page d'accueil sans cache, nginx, MariaDB 11.4 en mémoire, quatre cœurs par pool, vingt processus au plus.
- Ancienneté : pool d'un seul processus, remplacé toutes les vingt requêtes (`pm.max_requests = 20`), 400 requêtes espacées de 50 ms, l'une après l'autre.
- `dynamic` : deux processus au départ, un à trois en réserve. `ondemand` : arrêt après 1 s d'inactivité.
- Modes mesurés l'un après l'autre (une première série en parallèle a été écartée : les rafales d'un mode tombaient sur les pauses d'un autre).

## Attendus écrits avant la série

Processus neuf : plusieurs dizaines de millisecondes de plus, d'après la valeur de 50 à 200 ms lue ailleurs (démenti par la série).
Témoins : réponses 200 ; en `ondemand`, processus jamais vu à chaque reprise.

## Limites

La rafale sans attente varie beaucoup en `ondemand` d'une série à l'autre (médianes de 64 à 230 ms sur trois séries) : elle ne départage pas les modes. La première page après une pause est plus lente dans les trois modes, cause non cherchée. Une série avec 2 s de pause a été écartée par le témoin : des processus `ondemand` y survivaient.

Sans extension : un site chargé allonge toutes les pages, pas l'écart d'un processus neuf, dont le code compilé est déjà en mémoire partagée. `max_spawn_rate` laissé à 32.

## Rejouer

`bash run.sh 6 && python3 synthese.py`
