# Protocole : le même code en un fichier ou en plusieurs, selon la version de HTTP

## Questions

1. À code égal, combien coûte le découpage en 6, 25, 100 ou 300 fichiers en HTTP/1.1, HTTP/2 et HTTP/3 ?
2. Que change 1 % de paquets perdus ?

## Montage

- 1 800 petits modules JavaScript tirés d'un dictionnaire, répartis dans 1 à 300 fichiers `defer`, compressés d'avance (`gzip -6`).
- nginx, un serveur par configuration, 10 Mbit/s et 50 ms posés par `tc netem` côté serveur ; pertes de 1 % sur ce que le serveur envoie.
- Chrome installé, sans fenêtre, un contexte neuf par passage (cache vide, connexion à ouvrir), ordre tiré au sort. HTTP/3 forcé dès la première requête (`--origin-to-force-quic-on`).
- Les cinq configurations tournent en même temps : la durée est faite du réseau simulé, non du processeur.
- Lien `node_modules` vers une installation de Playwright, posé avant le lancement.

## Attendus écrits avant la série

HTTP/1.1 se dégrade dès 25 fichiers (six connexions). HTTP/2 et HTTP/3 : peu d'écart jusqu'à 25, visible à 100 et 300.
Témoins : protocole de chaque réponse, 1 800 modules exécutés, nombre de fichiers.

## Limites

Fichiers sans dépendances entre eux : une chaîne d'`import` ajoute un aller-retour par niveau. Poste rapide : le coût d'exécution de 300 scripts est plus fort sur un téléphone.

## Rejouer

`bash run.sh 9 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.
