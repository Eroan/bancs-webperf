# Résultats : appels HTTP sortants de WordPress

Série du 2026-12-23, WordPress 7.2, PHP 8.4.29, service en nginx/1.26.3, base et service en conteneurs voisins.

Témoins : conformes.

## Service lent, muet ou absent (ms, trois appels)

| Cas | Durée de l'appel | Résultat |
|---|---|---|
| réponse en 3 s, réglages d'usine | 3 017 (3 017 à 3 022) | 200 |
| réponse en 3 s, blocking => false | 3 012 (3 009 à 3 022) | réponse ignorée |
| réponse en 3 s, blocking => false, timeout => 0.01 | 1 005 (1 004 à 1 013) | réponse ignorée |
| réponse en 3 s, timeout => 0.5 | 1 005 (1 003 à 1 012) | cURL error 28: Operation timed out |
| serveur qui accepte et ne répond pas, réglages d'usine | 5 007 (5 005 à 5 010) | cURL error 28: Operation timed out |
| serveur qui accepte et ne répond pas, timeout => 2 | 2 006 (2 004 à 2 009) | cURL error 28: Operation timed out |
| connexion sans réponse, réglages d'usine | 5 006 (5 003 à 5 006) | cURL error 28: Connection timed out |
| connexion refusée | 1 (1 à 3) | cURL error 7: Failed to connect to banc-api:81 |
| nom inconnu | 6 (5 à 27) | cURL error 6: Could not resolve host: inconnu.example.test (Domain name not found) |

Les douze demandes de trois secondes ont toutes été menées à terme par le service (12 sur 12), y compris celles que WordPress avait abandonnées.

## Service rapide (ms, quinze mesures)

| Cas | Service voisin | Service à 20 ms |
|---|---|---|
| HTTP, un appel | 0,3 (0,2 à 2,1) | 50,6 (43,3 à 80,7) |
| HTTPS, un appel | 1,3 (1,2 à 4,3) | 78,5 (69,0 à 83,4) |
| HTTPS, cinq appels à la suite | 5,6 (5,3 à 6,2) | 401,8 (391,0 à 424,1) |
| HTTPS, cinq appels en parallèle | 3,2 (3,2 à 3,4) | 63,4 (63,0 à 67,4) |
| transient lu en base | 0,2 (0,1 à 0,4) | 0,2 (0,2 à 0,5) |

Le délai de 20 ms est posé sur le service ; le transient est lu dans la base, qui n'est pas retardée.

## Cinq processus Apache, service muet interrogé par la page (ms)

| Page | Durée |
|---|---|
| page sans appel, serveur libre | 8 (6 à 9) |
| page qui interroge le service muet | 5 018 (5 014 à 5 030) |
| page sans appel, pendant ces cinq attentes | 4 470 (4 465 à 4 502) |
| échec gardé 5 minutes, première page | 5 018 (5 018 à 5 018) |
| échec gardé 5 minutes, pages suivantes | 8 (7 à 10) |
