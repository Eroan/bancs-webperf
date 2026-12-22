# Relais nginx d’un ancien serveur vers le nouveau

Question : pendant qu’un résolveur sert encore l’ancienne adresse, l’ancien serveur peut-il relayer vers le nouveau sans que le site voie la différence, et à quoi sert chaque ligne du relais ?

- Deux conteneurs nginx sur un réseau Docker, TLS des deux côtés, certificats autosignés. Le nouveau serveur porte deux sites ; le site par défaut n’est pas celui qu’on teste.
- Un client curl croit encore à l’ancienne adresse (`--resolve`) et envoie un POST.
- Le nouveau serveur répond ce qu’il a reçu : hôte, nom TLS (SNI), adresse du client, méthode, taille du corps.
- Quatre passages : relais complet, puis une ligne retirée à la fois.

Rejouer : `bash run.sh` (IMG=nginx:<version> pour une autre version). Aucune mesure de durée.
