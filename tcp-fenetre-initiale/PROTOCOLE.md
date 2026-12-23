# Protocole : fenêtre TCP initiale et « règle des 14 Ko »

## Questions

1. Combien d'octets de HTML compressé arrivent au premier aller-retour, au deuxième, au troisième, avec la fenêtre initiale de Linux (10 segments) ?
2. Que gagne-t-on à la porter à 20 ou 30 segments (`ip route change … initcwnd`) ? Et sur une liaison qui n'a pas la file pour l'absorber ?
3. Que fait `ssl_buffer_size` de nginx (16 Ko d'usine) sur le premier octet utile ?

## Montage

- nginx 1.30.9 en TLS 1.3 et HTTP/2, fichiers aléatoires (incompressibles) de 5 à 300 Ko, client Node dans le même réseau Docker, un conteneur serveur par fenêtre.
- Aller-retour de 100 ms ajouté sur l'interface du client (`tc netem`, 50 ms dans chaque sens par une interface `ifb` absente ici : délai entier posé côté serveur).
- Client en TCP et TLS bruts : il note l'instant de chaque lecture et l'octet cumulé, à partir de l'envoi de la requête, connexion déjà ouverte
  depuis moins de 50 ms (fenêtre non encore élargie).
- Liaison étroite : 5 Mbit/s et file de 20 paquets côté serveur, pour la question 2.

- Contenu du premier envol : `tcpdump` côté client, TLS 1.3 puis HTTP en clair (ajouté après la première série, pour expliquer un seuil plus bas que 14 Ko).

## Attendus écrits avant la série

Fenêtre de 10 : environ 14 Ko au premier aller-retour, puis le double à chaque suivant. Un fichier de 12 Ko finit en un aller-retour, un de 20 Ko en deux.
Témoin : délai mesuré du premier octet entre 95 et 130 ms.

## Rejouer

`bash run.sh && python3 synthese.py`
