# Résultats : appels HTTP sortants de WordPress

Série du 2026-12-23, WordPress 7.2, PHP 8.4.29, service en nginx/1.26.3, base et service en conteneurs voisins.

Témoins : conformes.

## Service lent, muet ou absent (ms, trois appels)

| Cas | Durée de l'appel | Résultat |
|---|---|---|
| réponse en 3 s, réglages d'usine | 3 016 (3 009 à 3 023) | 200 |
| réponse en 3 s, blocking => false | 3 010 (3 009 à 3 025) | réponse ignorée |
| réponse en 3 s, blocking => false, timeout => 0.01 | 1 003 (1 002 à 1 003) | réponse ignorée |
| réponse en 3 s, timeout => 0.5 | 1 003 (1 003 à 1 003) | cURL error 28: Operation timed out |
| serveur qui accepte et ne répond pas, réglages d'usine | 5 004 (5 003 à 5 009) | cURL error 28: Operation timed out |
| serveur qui accepte et ne répond pas, timeout => 2 | 2 008 (2 006 à 2 009) | cURL error 28: Operation timed out |
| connexion sans réponse, réglages d'usine | 5 006 (5 003 à 5 007) | cURL error 28: Connection timed out |
| connexion refusée | 1 (1 à 3) | cURL error 7: Failed to connect to banc-api:81 |
| nom inconnu | 11 (6 à 13) | cURL error 6: Could not resolve host: inconnu.example.test (Domain name not found) |

Les douze demandes de trois secondes ont toutes été menées à terme par le service (12 sur 12), y compris celles que WordPress avait abandonnées.

## Service rapide (ms, quinze mesures)

| Cas | Service voisin | Service à 20 ms |
|---|---|---|
| HTTP, un appel | 0,4 (0,3 à 3,4) | 46,3 (42,4 à 72,0) |
| HTTPS, un appel | 1,5 (1,3 à 5,0) | 72,9 (68,2 à 80,1) |
| HTTPS, cinq appels à la suite | 7,0 (6,2 à 7,6) | 368,8 (351,0 à 481,9) |
| HTTPS, cinq appels en parallèle | 3,7 (3,5 à 4,1) | 64,0 (63,8 à 67,3) |
| transient lu en base | 0,3 (0,2 à 0,4) | 0,3 (0,2 à 0,4) |

Le délai de 20 ms est posé sur le service ; le transient est lu dans la base, qui n'est pas retardée.

## Cinq processus Apache, service muet interrogé par la page (ms)

| Page | Durée |
|---|---|
| page sans appel, serveur libre | 28 (23 à 42) |
| page qui interroge le service muet | 5 050 (5 021 à 5 069) |
| page sans appel, pendant ces cinq attentes | 4 560 (4 538 à 4 618) |
| échec gardé 5 minutes, première page | 5 036 (5 036 à 5 036) |
| échec gardé 5 minutes, pages suivantes | 40 (24 à 50) |
