# Protocole : poids des scripts publics d'outils de mesure, de publicité, de chat et de carte

Rédigé le 2026-12-22, après le relevé (aucun attendu n'avait été écrit avant).

## Question

Combien pèse le fichier que chaque outil fait charger en premier, transféré et décodé, et combien de temps le navigateur
le garde-t-il ?

## Montage

- `scripts.tsv` : famille, nom, URL publique du fichier. Aucun compte, aucun identifiant réel ; un identifiant exigé par
  l'URL est factice.
- `run.sh` : une requête par fichier en acceptant Brotli et gzip (octets transférés), une seconde décompressée (octets
  décodés), en-têtes `Content-Encoding` et `Cache-Control` relevés.

## Limites

- Fichier seul : la configuration du compte et les modules chargés ensuite n'y sont pas. Les lignes « chargeur »
  sous-estiment donc fortement le total de la page.
- Aucune mesure de temps d'exécution.
- Un fichier varie d'un jour à l'autre et selon la région qui répond.

## Relancer

`bash run.sh`
