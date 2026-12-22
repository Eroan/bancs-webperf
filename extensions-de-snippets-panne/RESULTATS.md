# Résultats

Produit par `synthese.py` depuis `brut/journal.txt`.

- TÉMOIN insert-headers-and-footers 2.4.3 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN code-snippets 4.2.0 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN easy-code-manager 10.60 sous WordPress 7.2, PHP 8.6.0

| Extension | Visite | Code HTTP | Page entière (`</html>`) | Témoin de l'extrait sain dans la page |
|---|---|---|---|---|
| insert-headers-and-footers | avant tout extrait | 200 | oui | non |
| insert-headers-and-footers | extrait sain actif | 200 | oui | oui |
| insert-headers-and-footers | extrait qui plante au rendu, 1re visite | 200 | non | non |
| insert-headers-and-footers | extrait qui plante au rendu, 2e visite | 200 | non | non |
| insert-headers-and-footers | extrait qui plante au rendu, 3e visite | 200 | non | non |
| insert-headers-and-footers | page de connexion pendant la panne | 200 | oui | non |
| insert-headers-and-footers | paramètre d'adresse, visiteur non connecté | 200 | non | non |
| insert-headers-and-footers | extension désactivée | 200 | oui | non |
| code-snippets | avant tout extrait | 200 | oui | non |
| code-snippets | extrait sain actif | 200 | oui | oui |
| code-snippets | extrait qui plante au rendu, 1re visite | 200 | non | non |
| code-snippets | extrait qui plante au rendu, 2e visite | 200 | non | non |
| code-snippets | extrait qui plante au rendu, 3e visite | 200 | non | non |
| code-snippets | page de connexion pendant la panne | 200 | oui | non |
| code-snippets | paramètre d'adresse, visiteur non connecté | 200 | non | non |
| code-snippets | constante CODE_SNIPPETS_SAFE_MODE | 200 | oui | non |
| code-snippets | constante retirée | 200 | non | non |
| code-snippets | extension désactivée | 200 | oui | non |
| easy-code-manager | avant tout extrait | 200 | oui | non |
| easy-code-manager | extrait sain actif | 200 | oui | oui |
| easy-code-manager | extrait qui plante au rendu, 1re visite | 200 | non | non |
| easy-code-manager | extrait qui plante au rendu, 2e visite | 200 | oui | oui |
| easy-code-manager | extrait qui plante au rendu, 3e visite | 200 | oui | oui |
| easy-code-manager | page de connexion pendant la panne | 200 | oui | non |
| easy-code-manager | constante FLUENT_SNIPPETS_SAFE_MODE | 200 | oui | non |
| easy-code-manager | constante retirée | 200 | oui | oui |
| easy-code-manager | extension désactivée | 200 | oui | non |
| easy-code-manager | mode autonome, extension désactivée | 200 | oui | oui |
| easy-code-manager | mode autonome, extension désactivée, 2e visite | 200 | oui | oui |

## Messages et relevés

```
TÉMOIN insert-headers-and-footers 2.4.3 sous WordPress 7.2, PHP 8.6.0
# extrait 7 enregistré
# relevé par WP-CLI :
#   ID	post_status	post_title
#   5	draft	Display a message after the 1st paragraph of posts
#   6	draft	Completely Disable Comments
#   7	publish	sain
# extrait 8 enregistré
# état : sain=publish front=publish Display a message after the 1st paragraph of posts=draft Completely Disable Comments=draft 
# Plugin 'insert-headers-and-footers' deactivated.
# Success: Deactivated 1 of 1 plugins.
TÉMOIN code-snippets 4.2.0 sous WordPress 7.2, PHP 8.6.0
# extrait 5 enregistré, actif
# relevé par WP-CLI :
#   id	active	scope	name
#   1	0	global	Make upload filenames lowercase
#   2	0	front-end	Disable admin bar
#   3	0	global	Allow smilies
#   4	0	content	Current year
#   5	1	global	sain
# extrait 6 enregistré, actif
# état : Make upload filenames lowercase=inactif Disable admin bar=inactif Allow smilies=inactif Current year=inactif sain=actif front=actif 
# Plugin 'code-snippets' deactivated.
# Success: Deactivated 1 of 1 plugins.
TÉMOIN easy-code-manager 10.60 sous WordPress 7.2, PHP 8.6.0
# extrait 1-sain.php enregistré
# relevé par WP-CLI :
#   wp-content/fluent-snippet-storage/1-sain.php
# extrait 2-front.php enregistré
# état : publiés : 1-sain.php, 2-front.php ; mis en quarantaine : 2-front.php
# Plugin 'easy-code-manager' deactivated.
# Success: Deactivated 1 of 1 plugins.
# mode autonome activé, quarantaine vidée
# mu-plugin : fluent-snippets-mu.php
```
