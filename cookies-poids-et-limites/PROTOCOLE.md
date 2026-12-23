# Protocole : cookies trop lourds, erreur renvoyée par chaque serveur et coût en envoi

## Questions

1. À partir de quelle taille de l'en-tête `Cookie` chaque serveur refuse-t-il la requête, avec quel code et quel message, configuration d'usine ?
2. Quel réglage relève la limite ?
3. Combien d'octets un cookie de N Ko ajoute-t-il à chaque requête en HTTP/1.1 et en HTTP/2 (HPACK), et combien de temps sur une liaison montante lente ?

## Montage

- Serveurs d'usine : nginx 1.30.9, Apache 2.4.71, OpenLiteSpeed 1.9.6, Caddy 2.11.7, Node 24. Fichier statique de deux octets. curl dans le réseau du banc.
- Limite cherchée par dichotomie à l'octet près sur la taille de la valeur envoyée dans un seul en-tête `Cookie` ; code HTTP et message relevés juste au-dessus.
- Relèvement : nginx `large_client_header_buffers 4 32k`, Apache `LimitRequestFieldSize 32768`, rejoués avec 20 000 octets. nginx en HTTP/2 aussi (chaque cookie
  peut y voyager dans son propre champ).
- Valeurs tirées au hasard (lettres et chiffres) : une valeur répétitive se comprime en HPACK et fausse la limite en HTTP/2.
- Découpe : même poids total en un champ `cookie` ou en un champ par cookie (RFC 9113, § 8.2.3, ce que fait un navigateur), octets écrits par requête, client Node.
- Poids : 10 requêtes successives sur une connexion, cookie de 0, 1, 4 et 8 Ko, valeur aléatoire ; octets envoyés comptés sur l'interface du client
  (`/sys/class/net/eth0/statistics/tx_bytes`), débit montant bridé à 1 Mbit/s et 100 ms d'aller-retour par `tc`.

## Témoins

Cookie de 100 octets accepté (200) partout ; dichotomie bornée par une taille acceptée et une refusée.

## Rejouer

`bash run.sh && python3 synthese.py`
