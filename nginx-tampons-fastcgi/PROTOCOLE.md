# nginx devant PHP-FPM : que coûte le fichier temporaire, que coûte de s'en passer

Questions :

1. Une page plus grosse que `fastcgi_buffers` passe par un fichier temporaire, avec un avertissement dans le journal. Combien cela coûte-t-il à la page, et au débit ?
2. Que se passe-t-il avec des visiteurs lents quand on supprime ce fichier (`fastcgi_max_temp_file_size 0`) ou tout tampon (`fastcgi_buffering off`) ?

Montage : nginx 1.30.9 et PHP-FPM 8.4.28 (cinq processus fixes) dans deux conteneurs qui partagent un socket Unix. `p.php` lit une page HTML toute faite de 50, 200 ou 800 Ko et l'envoie : le coût de PHP est presque nul, ce qui grossit celui de nginx. Cinq réglages, un port chacun :

| Réglage | `fastcgi_buffer_size` | `fastcgi_buffers` | Autre |
|---|---|---|---|
| usine | usine | usine (8 × une page mémoire) | |
| 256 Ko | 16k | 16 16k | |
| 1 Mo | 16k | 64 16k | |
| sans fichier | usine | usine | `fastcgi_max_temp_file_size 0` |
| sans tampon | usine | usine | `fastcgi_buffering off` |

Trois mesures :

- **Une page à la fois**, client local rapide : 200 requêtes par réglage et par taille, réglages alternés par tranches, avec et sans gzip.
- **Débit** : 40 visiteurs locaux en boucle fermée pendant 5 s, gzip actif, deux séries d'ordre inverse.
- **Visiteurs lents** : 20 visiteurs derrière une ligne commune de 8 Mbit/s et 60 ms (`tc netem` sur l'interface du conteneur nginx, paquets de 1 500 octets), gzip actif ou non, pendant 12 s ; en même temps, un visiteur local rapide demande la page de 50 Ko en boucle. La durée d'occupation d'un processus PHP se lit dans le journal d'accès de FPM (`%{mili}d`), le nombre de pages passées par le disque dans le journal d'erreurs de nginx, sa mémoire dans `/proc`.

Attentes écrites avant la série :

1. Le fichier temporaire coûte moins d'une milliseconde à 200 Ko et quelques-unes à 800 Ko ; le débit change de moins de 10 %.
2. Sans fichier ou sans tampon, un visiteur lent garde son processus PHP pendant tout son téléchargement dès que la page compressée dépasse ce que gardent les tampons du noyau ; le visiteur rapide attend alors des secondes. À 200 Ko compressés (une cinquantaine de Ko sur la ligne), rien ne se voit.
3. Avec les tampons d'usine et le fichier, PHP est libéré en quelques millisecondes quelle que soit la ligne.

Témoins : chaque réponse contient `</html>` ; nombre d'avertissements « buffered to a temporary file » nul pour « 1 Mo », « sans fichier » et « sans tampon » ; processus PHP au nombre de cinq.

Limites : disque virtuel de Docker Desktop, dont le cache de pages absorbe les écritures ; un serveur dont le disque est saturé paierait davantage. HTTP/1.1 en clair, pas de TLS.

Lecture :

1. Un client rapide ne fait jamais écrire de fichier temporaire, à aucune taille : la première mesure ne chiffre donc que les tampons, sans écart lisible. Le fichier n'apparaît qu'avec des visiteurs lents, sans coût visible ici.
2. Confirmée à 800 Ko. Démentie à 200 Ko pour « sans fichier » : le visiteur rapide attend déjà 0,87 s.
3. Confirmée.
