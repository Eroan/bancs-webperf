# Certificat RSA ou ECDSA, TLS 1.2 ou 1.3, reprise de session et 0-RTT

Questions : combien de processeur coûte au serveur l'ouverture d'une connexion selon la clé du certificat ? Combien d'octets et de temps le visiteur y gagne-t-il, et que rapportent la reprise de session et le 0-RTT ?

Serveur : nginx 1.30.9 avec l'OpenSSL de son image. Quatre chaînes fabriquées à la forme de celles de Let's Encrypt (feuille et intermédiaire envoyées, racine non) : RSA 2 048, RSA 4 096, ECDSA P-256, ECDSA P-384 ; intermédiaire RSA 2 048 pour les clés RSA, P-384 pour les autres. Échange de clés X25519MLKEM768.

- **Processeur** : nginx tenu sur un cœur, six clients `openssl s_time` de 2 s sur d'autres cœurs, une requête par connexion. Temps de processeur du conteneur (`cpu.stat`) divisé par le nombre de connexions. Témoin : `s_time` marque chaque connexion reprise, et le banc les compte.
- **Délai** : `openssl s_client` à travers `tc netem` (150 ms et 1,6 Mbit/s ; 60 ms et 9 Mbit/s), du lancement au premier octet de la réponse, moins la durée d'un lancement à vide. Un ticket neuf avant chaque reprise ; le banc refuse une mesure où le client n'annonce pas l'état attendu (`New`, `Reused`, `Early data was accepted`).

Attentes, écrites après un passage pilote et avant la série :

1. RSA 4 096 coûte plusieurs fois RSA 2 048, qui coûte plus que l'ECDSA ; P-384 coûte plus que P-256.
2. La reprise efface l'écart entre certificats côté serveur.
3. En TLS 1.3, la reprise simple n'épargne aucun aller-retour ; le 0-RTT en épargne un. En TLS 1.2, la reprise en épargne un.

Limites : certificats sans horodatages de transparence (deux ajoutent environ 240 octets, chiffre non mesuré ici), donc tailles un peu plus basses qu'en production ; processeur Apple M4 Max, les rapports entre clés varient d'une architecture à l'autre ; client en ligne de commande, pas un navigateur.

Les conteneurs de Docker Desktop échangent d'usine des paquets de 65 535 octets : `run.sh` ramène le MTU à 1 500, sans quoi la fenêtre de départ de TCP laisserait passer plusieurs centaines de Ko d'un coup.
