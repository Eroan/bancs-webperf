# Protocole : outils tiers nommés dans le HTML d'accueil des premiers domaines en .fr

Rédigé le 2026-12-22, après le relevé (aucun attendu n'avait été écrit avant).

## Question

Quelles CMP, quels chats, outils de mesure, pixels, outils de courriel, cartes et widgets d'avis rencontre-t-on sur les
sites français, et dans quelles proportions ?

## Montage

- Population : les 1 500 premiers domaines en `.fr` de la liste Tranco, identifiant de liste noté dans le brut.
- Une requête GET par domaine (puis une sur `www.` si la première échoue), redirections suivies, sans exécuter de
  JavaScript, avec l'agent utilisateur d'un Chrome de bureau pour recevoir la page servie aux navigateurs. Une page
  refusée (code autre que 2xx), de moins de 3 000 caractères ou sans `<body>` est écartée, jamais retentée autrement.
- Reconnaissance par expressions régulières sur le HTML (`signatures.json`) : domaines de l'éditeur, noms de fichiers,
  objets globaux.
- Le brut ne garde que le rang, l'état et les outils reconnus, sans nom de domaine. Le rang et l'identifiant de la liste
  publique permettent toutefois de retrouver le domaine : le relevé n'est pas anonyme, il ne porte que sur des balises que
  la page d'accueil montre à tout visiteur.

## Limites

- Un outil posé par un gestionnaire de balises, ou inséré seulement après l'accord du visiteur, n'est pas dans le HTML :
  toutes les parts sont des minimums.
- La population n'est pas celle d'un parc de PME : grands médias, services publics, marchands et opérateurs y dominent.
  La colonne WordPress est plus proche d'un parc d'agence, sur moins de 200 pages : un point de pourcentage y vaut deux sites.
- Les sites français en `.com` et les pages intérieures ne sont pas couverts.
- « Bibliothèque nommée cookieconsent » réunit plusieurs projets distincts qui portent ce nom.

## Relancer

`bash run.sh <top-1m.csv> <identifiant de liste> 1500`, la liste venant de https://tranco-list.eu/.
