# Protocole : persistance de Redis pour un cache

## Questions

1. Que coûtent, sur chaque commande, un instantané RDB et un journal AOF, avec 125 Mo puis 1,2 Go de données ?
2. Que se passe-t-il quand l'instantané échoue (disque plein), réglages par défaut : pour les commandes, puis pour un WordPress avec Redis Object Cache ?

## Montage

- `run.sh` : Redis 8, 25 000 puis 250 000 clés de 4 Ko aléatoires, un client PHP qui alterne `GET` et `SET` toutes les 0,3 ms pendant 8 s. `BGSAVE` lancé à 2 s.
- Un disque plein ne se voit pas toujours après coup : Redis efface le fichier entamé.
- `panne.sh` : `/data` limité à 1 Mo, `--save '2 1'`, 2 000 clés écrites, instantané en échec ; puis lecture, écriture, suppression, et changement du titre d'un site WordPress.

- `redemarrage.sh` : persistance coupée à chaud, puis dans `redis.conf`, avec et sans l'ancien `dump.rdb`, Redis redémarré.
- Drop-in de SpinupWP : `DROPIN=<object-cache.php de l'extension spinupwp> SORTIE=<fichier> bash panne.sh`.

## Attendus écrits avant la série

`everysec` invisible sur la médiane, `always` nettement plus cher en écriture, `fork` proportionnel aux données. En panne : lectures servies, écritures refusées.
Témoins : nombre de clés, mode réellement actif, instantané réussi dans la série et en échec dans l'essai.

## Limites

Un seul client, disque du poste à travers une machine virtuelle : le coût de `always` dépend du disque. Les queues de latence sont celles du poste.

## Rejouer

`bash run.sh && bash panne.sh && bash redemarrage.sh && python3 synthese.py`
