# Protocole : HTTP/2 ou HTTP/3 quand le réseau perd des paquets

## Questions

1. Sans perte, que gagne une première visite en HTTP/3 ?
2. À 1 % puis 3 % de paquets perdus, l'écart se creuse-t-il, en médiane et au neuvième décile ?

## Montage

- Deux serveurs, nginx 1.30.9 et Caddy 2.11.7, chacun dans les deux protocoles : un écart propre à un serveur ne se prend pas pour un effet du protocole. Page de 660 Ko environ : feuille, deux scripts différés, image principale, quatre autres images. Retard, débit et perte posés par `tc netem` sur un conteneur routeur par lequel passent les réponses de chaque serveur ; ils valent donc pour les données descendantes.
- Pourquoi un routeur : posé sur le serveur lui-même, `netem` agit sur des paquets encore groupés par le noyau (GSO) et sa perte est moins juste. Essai préalable, 25 téléchargements de 650 Ko à 3 % : 2,2 % de paquets perdus sur le serveur, 3,2 % sur le routeur. Une première série de 480 visites a été jetée : Caddy envoie en HTTP/3 des paquets UDP groupés (`tx-udp-segmentation`), restés groupés jusqu'au routeur, et n'y perdait que 2,0 % au lieu de 3. Ce regroupement est maintenant coupé, et la synthèse compare chaque taux relevé au taux demandé.
- Chrome sans fenêtre, un navigateur par protocole (HTTP/3 imposé dès la première requête, HTTP/2 avec QUIC coupé), contexte neuf, ordre tiré au sort. Vingt visites par case, la perte étant aléatoire.
- Témoins : protocole de chaque requête, paquets réellement perdus relevés sur chaque routeur.

## Attendus écrits avant la série

Sans perte : un aller-retour gagné à l'ouverture, rien d'autre. Avec perte : HTTP/3 plus rapide, surtout au neuvième décile et sur l'image principale. Le pilote (deux visites par case, nginx seul) a montré l'inverse : Caddy a été ajouté avant la série.

## Limites

HTTP/3 imposé : une vraie première visite commence en HTTP/2 sauf enregistrement DNS HTTPS. Le résultat vaut pour Chrome et ces deux serveurs, dont le contrôle de congestion diffère d'un protocole à l'autre. Le relais de ports de Docker Desktop termine la connexion TCP avant Chrome. Perte uniforme, alors qu'un réseau mobile perd par rafales. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 20 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.
