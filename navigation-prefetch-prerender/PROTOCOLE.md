# Protocole : ce que prefetch et prerender rendent au clic

## Questions

1. Combien de temps sépare le clic de l'image principale affichée : sans préparation, avec prefetch, avec prerender ?
2. Que devient le gain quand la préparation ne commence que 100, 500 ou 2 000 ms avant le clic ?
3. Le serveur rapide (50 ms) et le serveur lent (800 ms) donnent-ils le même classement ?

## Montage

- Une page de départ insère une règle `speculationrules` (`eagerness: immediate`, une seule adresse), attend l'avance prévue, puis clique sur le lien. Trois navigations d'échauffement jetées, ordre tiré au sort. Feuille et script partagés, déjà en cache ; image de 107,7 Ko propre à chaque navigation.
- Serveur Node en HTTP/2, attente réglée avant l'envoi du HTML ; réseau bridé côté serveur par `tc netem`.
- Chrome installé, lancé seul sans fenêtre et sans client DevTools : un client attaché empêche le prerender. Les pages déroulent le scénario et envoient leurs mesures au serveur.
- Témoins : `activationStart`, `deliveryType`, en-tête `Sec-Purpose` et nombre de requêtes reçues.

## Attendus écrits avant la série

Prefetch : gain égal à l'attente du serveur, si l'avance la couvre. Prerender : affichage immédiat avec 2 000 ms d'avance, gain partiel en deçà.

## Limites

Clic déclenché par script et avance imposée : le banc ne mesure pas la capacité d'une règle à deviner le clic. Largeur d'ordinateur, processeur non ralenti. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`IMAGE=photo.jpg bash run.sh 5 && python3 synthese.py` (macOS, Chrome installé, Docker)

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
