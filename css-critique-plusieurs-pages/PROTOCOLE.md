# Protocole : CSS critique en ligne ou feuille externe, sur une visite de trois pages

## Questions

1. Le CSS critique en ligne gagne sur la première page. Que coûte-t-il sur les suivantes, où la feuille externe vient du cache et le HTML reste plus lourd ?
2. Vaut-il mieux le réserver à la première page de la visite, ou mettre une petite feuille entière en ligne ?

## Montage

- Trois pages de même forme (titre, image principale de 107,7 Ko propre à chaque page, texte, script commun différé), feuille de 14, 50 ou 100 Ko transmis, mise en cache un an ; HTML en `no-cache`.
- Quatre stratégies : feuille bloquante partout ; 7 Ko de CSS critique en ligne sur chaque page et feuille sans bloquer ; critique sur la première page puis feuille bloquante ; toute la feuille en ligne (14 Ko seulement).
- Une visite : trois navigations dans le même contexte, connexion gardée ouverte, page suivante demandée 300 ms après `load`. Réseau bridé côté serveur par `tc netem`, nginx 1.30.9 en HTTP/2, mobile émulé, processeur ralenti quatre fois, ordre tiré au sort.

## Attendus écrits avant la série

Page 1 : gain du critique, connu (banc `css-bloquant-poids`). Pages 2 et 3 : léger retard du critique, lié aux 7 Ko de HTML en plus ; critique réservé à la première page : meilleur cumul.

## Limites

Visite enchaînée : la feuille est déjà en cache à la page 2. Un visiteur qui revient après un vidage du cache retrouve le cas de la page 1. CSS critique complet par construction. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 5 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée (sept visites par case). La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.

## Série rejouée une seconde fois le 24 décembre 2026

`ignoreHTTPSErrors` de Playwright, seul, fait ouvrir à Chrome chaque connexion HTTPS deux fois : la série précédente (commit `cccd8ced74e9630b746b51b6bc8f88b913251818`) donnait des durées trop hautes d'environ deux allers-retours sur la première page. Le certificat est maintenant admis au lancement (`--ignore-certificate-errors`). Écarts entre variantes et conclusions inchangés.
