# Protocole : à partir de quel poids une feuille bloquante coûte-t-elle, et que rend le CSS critique ?

## Questions

1. De combien une feuille bloquante de 7 à 200 Ko transmis retarde-t-elle le premier affichage et l'image principale ?
2. Le CSS critique en ligne (7 Ko transmis), feuille complète chargée sans bloquer, supprime-t-il ce retard, et à partir de quel poids vaut-il la peine ?

## Montage

- Une page : titre, image principale de 107,7 Ko en `fetchpriority="high"`, texte, script différé de 92 Ko ; feuilles faites de règles jamais appliquées, poids réglé après gzip.
- nginx 1.30.9 en HTTP/2, réseau bridé côté serveur par `tc netem` ; Chrome sans fenêtre, mobile émulé (390 px, densité 2), processeur ralenti quatre fois, contexte neuf à chaque chargement, ordre tiré au sort.
- « Critique » : règles du premier écran en `<style>`, feuille complète en `media="print"` avec `onload`.
- Le premier écran est identique dans toutes les variantes : le CSS critique est donc complet par construction.

## Attendus écrits avant la série

Retard proportionnel au poids une fois la fenêtre TCP initiale dépassée ; critique : premier affichage constant quel que soit le poids de la feuille.

## Limites

Règles artificielles, sans feuille tierce ni `@import`. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ. Aucune mesure de la page suivante, où la feuille externe vient du cache et pas le CSS en ligne.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 7 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.

## Série rejouée une seconde fois le 24 décembre 2026

`ignoreHTTPSErrors` de Playwright, seul, fait ouvrir à Chrome chaque connexion HTTPS deux fois : la série précédente (commit `cccd8ced74e9630b746b51b6bc8f88b913251818`) donnait des durées trop hautes d'environ deux allers-retours sur la première page. Le certificat est maintenant admis au lancement (`--ignore-certificate-errors`). Écarts entre variantes et conclusions inchangés.
