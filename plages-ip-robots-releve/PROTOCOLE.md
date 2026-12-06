# Protocole : relevé des plages d'adresses publiées par les opérateurs de robots

Écrit le 2026-12-06. Relevé précédent non publié : 2026-10-17 (même liste d'URL), repris dans la fiche du wiki
`robots-ia-verifier-l-identite-plages-ip-dns-inverse-web-bot-auth`.

## Question

Les opérateurs de robots (moteurs de recherche, robots et agents d'IA) publient les plages d'adresses de leurs
robots pour qu'un site vérifie qu'une requête vient bien d'eux. À une date donnée, combien de préfixes chaque liste
contient-elle, de quand date-t-elle (`creationTime`), sous quelle forme se lit-elle, et deux adresses données en
exemple par Google et Apple passent-elles le DNS inverse puis direct, et figurent-elles dans la liste ?

## Montage

- `listes.tsv` : 19 listes (OpenAI, Google, Perplexity, Apple, Amazon, Mistral, Anthropic), avec leur forme : JSON
  direct, page HTML d'Amazon qui embarque le JSON, ou fichier TOML au format SAIL (`draft-kelley-webbotauth-sail-00`,
  `claude.com/.well-known/sail`, ajouté le 2026-12-06 au second relevé : date `modified`, préfixes `ipv4_prefixes` et
  `ipv6_prefixes` des ensembles nommés, services qui s'en réclament).
- `releve.py` : téléchargement de chaque liste (bibliothèque standard de Python, user-agent de navigateur suivi de la
  mention du banc ; certaines listes refusent le user-agent par défaut de `urllib`), redirections suivies et adresse
  finale notée ; préfixes lus sous les clés `ipv4Prefix`, `ipv6Prefix` ou `ip_prefix`, comptés par famille ;
  `creationTime` tel que publié. Puis `192.178.4.1` (adresse de robot courant de Google) et `17.58.101.179` (adresse
  d'exemple de la page d'Applebot) : DNS inverse, contrôle du domaine, DNS direct du nom obtenu, présence dans la
  liste de l'opérateur.
- `synthese.py` imprime `RESULTATS.md`. Chaque relevé est un fichier `brut/releve-<horodatage>.jsonl` ; un relevé
  rejoué s'ajoute, il ne remplace pas le précédent.

## Témoin

- Chaque liste lue en HTTP 200 avec au moins un préfixe : une liste vide ou une page d'erreur invalide le relevé
  de cette liste (forme changée ou URL déplacée).

## Limites

- Résolveur DNS du poste : un résolveur filtrant peut faire échouer le DNS inverse sans rien dire de l'opérateur.
- Les listes changent sans préavis : un relevé ne vaut que pour son horodatage.
