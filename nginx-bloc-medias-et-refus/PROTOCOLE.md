# nginx : le bloc des médias `^~` et les refus écrits en expression régulière

Question : `location ^~ /wp-content/uploads/` laisse-t-il s'appliquer un `location ~* … { deny all; }` qui protège `wc-logs` et les sauvegardes ?

- 8081 : bloc des médias seul, refus en expression régulière placé avant.
- 8082 : bloc des médias avec refus de PHP imbriqué, refus des dossiers en préfixes `^~` plus longs.
- 8083 : refus en expression régulière, sans bloc des médias (témoin).

Fichiers fabriqués dans le conteneur, aucune donnée réelle. Lancer : `bash lancer.sh` dans ce dossier (Docker, image `nginx:stable`). Codes HTTP du 2026-12-22, nginx 1.30.6 : `resultat.txt`.

Lecture : 8081 rend 200 sur le journal, l'archive et le fichier PHP ; 8082 rend 403 sur les trois et 200 sur l'image ; le journal d'accès ne garde que les réponses en échec.
