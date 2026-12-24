# Protocole : l'image principale passe-t-elle devant, selon le serveur ?

## Questions

1. Chrome demande l'image principale en priorité haute. Quel serveur en tient compte face à un script ou à huit autres images de la même origine ?
2. Le banc `nginx-http2-priority` a vu nginx 1.31 servir d'abord le moins urgent avec des clients en ligne de commande. Est-ce visible dans un vrai navigateur ?
3. Que devient `fetchpriority="high"` quand toutes les images le portent ?

## Montage

- nginx 1.30.9 et 1.31.11 en HTTP/2, Caddy 2.11.7 en HTTP/2 puis en HTTP/3, même certificat, mêmes fichiers compressés d'avance, réseau bridé à la sortie de chaque serveur (`tc netem`).
- Quatre pages : image principale de 107,7 Ko seule ; avec un script `async` de 100 Ko ; avec huit autres images du même poids ; avec les huit en `fetchpriority="high"`.
- Chrome sans fenêtre, mobile émulé, contexte neuf, serveurs et pages tirés au sort.

## Attendus écrits avant la série

Caddy en HTTP/3 : LCP proche de la page à image seule, sauf quand tout est en `high`. nginx 1.30.9 et Caddy en HTTP/2 : partage du débit, LCP retardé. nginx 1.31.11 : pire que 1.30.9 si l'ordre est inversé.

## Limites

Images du même poids, une seule origine. Le relais de ports de Docker Desktop termine la connexion TCP avant Chrome. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 5 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
