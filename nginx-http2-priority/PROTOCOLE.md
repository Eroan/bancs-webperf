# Protocole : l'en-tête `Priority` sur nginx en HTTP/2

## Question

Une série du 2026-11-22 (curl 8.14.1) voyait nginx 1.31.9 servir d'abord le fichier le **moins** urgent. Est-ce le serveur,
ou le client ? Le code de nginx classe pourtant les trames par urgence croissante, puis par ordre de demande
(`ngx_http_v2_stream_precedes`, `src/http/v2/ngx_http_v2.h`, 1.31.11).

## Montage

- nginx officiel 1.30.9 (stable, sans RFC 9218), 1.31.9 et 1.31.11 (développement) ; un réseau Docker par serveur, client et
  serveur dans ce réseau ; sortie du serveur bridée à 80 Mbit/s par `tc netem` ; deux fichiers aléatoires de 8 Mio.
- `a.bin` demandé le premier, `b.bin` ensuite, sur une même connexion HTTP/2, en-tête `Priority` posé à la main.
- Quatre clients : curl de Debian 13 ; client HTTP/2 de Node avec une fenêtre de flux de 6 Mio (valeur annoncée par Chrome) ;
  le même avec 64 Kio (valeur par défaut du protocole) ; le même à 6 Mio, `b` demandé 200 ms après `a`.
- Dix passages par cas. Un transfert incomplet (taille, code) écarte le passage et fait échouer la synthèse.

## Attendus en 1.31 (RFC 9218 et code), écrits avant la série

| Cas | Attendu |
|---|---|
| a `u=5`, b `u=1` | b finit le premier |
| a `u=1`, b `u=5` | a finit le premier |
| a et b `u=3` | a finit le premier (ordre de demande) |

En 1.30.9, l'en-tête est ignoré : les trois cas doivent donner le même partage (témoin négatif). Témoin de réception :
l'en-tête relu dans le journal du serveur. Résultat écrit en décompte, jamais en « toujours ».

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

Ce que le rejeu change : l'effet à rebours de la 1.31, presque systématique dans la première série, n'est plus qu'une tendance.
