# Appels HTTP sortants de WordPress : ce qu'ils font attendre

Question : combien un appel `wp_remote_get()` coûte-t-il à la page quand le service distant est rapide, lent, muet ou absent, et que valent `blocking`, `timeout`, l'appel groupé et le transient ?

- Conteneurs : WordPress 7.2 (Apache, PHP 8.4), MariaDB 11.4, un service nginx et PHP-FPM, un serveur qui accepte la connexion et ne répond jamais, un serveur dont les réponses se perdent (route `blackhole`, la connexion n'aboutit pas).
- `appels.php`, joué par `wp eval-file` : chaque cas chronométré par `hrtime()`. Appels courts : quinze mesures, seuls sur la machine, sans délai puis avec 20 ms posés par `tc netem` sur le service. Attentes : trois mesures, dont la durée se compte en secondes.
- Pages : Apache réduit à cinq processus ; cinq visiteurs sur une page qui interroge le service muet, un sixième une demi-seconde plus tard sur une page qui n'appelle rien. Trois tours.
- `Requests::request_multiple()` ne lit pas l'option `verify` : le certificat de banc y est accepté par le crochet `curl.before_multi_add`.
- Témoins : code 200 de chaque appel rapide, cinq réponses sur cinq dans les appels groupés, douze traitements terminés côté service, code attendu de chaque page.

`bash run.sh && python3 synthese.py`. Image `phpbanc-fpm` : `docker build -t phpbanc-fpm ../php-sessions-verrou`.

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
