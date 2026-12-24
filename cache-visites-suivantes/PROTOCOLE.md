# Ce que la politique de cache des fichiers change aux visites suivantes

Question : à la page suivante, au retour plus tard et au rechargement, combien coûte chaque politique de cache des fichiers statiques ?

Page : HTML toujours revalidé, une feuille et cinq scripts (compressés), une photo de premier écran, douze vignettes. Six politiques, une par dossier, posées par nginx 1.30.9 en HTTP/2. Client : Chrome 159 sans fenêtre, mobile 390 × 844, contexte neuf par parcours, ordre tiré au sort, médianes. Parcours : première page ; page suivante dans la foulée ; `about:blank` et 3,6 s d'attente, le temps que nginx ferme la connexion (`keepalive_timeout 3s`), puis troisième page ; rechargement. Réseau par `tc netem` : « lent » (1,6 Mbit/s, 150 ms) et « rapide » (9 Mbit/s, 60 ms), joués en même temps, chacun dans son Chrome et son conteneur. Requêtes et codes lus dans le journal de nginx.

Les comptes par moteur (Chrome, Firefox et WebKit de Playwright, HTTP/1.1, réseau local) ne donnent aucune durée. Le rechargement est celui du pilote (`page.reload()`), qui peut différer du bouton d'un navigateur installé.

Attentes, écrites après un passage pilote et avant la série :

1. Une revalidation en 304 coûte un aller-retour sur le premier affichage, et aucun transfert.
2. Sans ETag ni Last-Modified, `max-age=0` coûte autant que `no-store`.
3. `immutable` ne change rien dans Chrome, y compris au rechargement.
4. Un fichier ancien servi sans `Cache-Control` se comporte comme un fichier à durée longue.

La première page est la même dans les six cas : ses écarts (jusqu'à une centaine de millisecondes sur le réseau lent) donnent le bruit, une feuille et un HTML arrivant ou non dans la même fenêtre d'envoi.

Limites : fichiers en mémoire côté serveur ; cache du navigateur neuf et vide, donc jamais purgé faute de place.

Les conteneurs de Docker Desktop échangent d'usine des paquets de 65 535 octets : `run.sh` ramène le MTU à 1 500, sans quoi la fenêtre de départ de TCP laisserait passer plusieurs centaines de Ko d'un coup.
