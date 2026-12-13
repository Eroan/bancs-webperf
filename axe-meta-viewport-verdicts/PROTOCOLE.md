# Protocole : verdicts de la règle axe « meta-viewport » selon la version

Question : quels contenus de `<meta name="viewport">` la règle d'axe-core « Zooming and scaling must not be
disabled » fait-elle échouer, et ses verdicts changent-ils entre axe-core 4.13.0 et 4.14.1 (la version que Lighthouse
13.8.0 embarque) ?

## Montage

`recuperer.sh` télécharge la fonction d'évaluation de la règle aux deux étiquettes (`vendor/`, non commité : code
MPL-2.0 de Deque). `banc.cjs` l'appelle telle quelle, hors navigateur, avec les options par défaut et un nœud factice
qui ne rend que l'attribut `content`, sur vingt-trois contenus : balise courante, `user-scalable` et `maximum-scale`
numériques et textuels, espaces, majuscules, déclarations en double, contenu vide.

## Instruments

Valeur de retour de la fonction (passe ou échoue) et donnée qu'elle rapporte. Témoins : la balise courante passe et
au moins un blocage du zoom échoue, sans quoi `synthese.py` sort en erreur.

## Limites

- La fonction est exécutée seule : ni le sélecteur de la règle, ni la règle sœur des grandes pages (`lowerBound`),
  ni le rapport de Lighthouse ne sont exercés.
- Un contenu que le navigateur interprète autrement que la règle n'est pas étudié ici.

## Rejouer

```bash
bash run.sh
```
