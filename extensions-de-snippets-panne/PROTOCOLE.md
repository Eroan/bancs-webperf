# Extensions de snippets : que se passe-t-il quand un extrait plante, et comment le couper

Question : pour WPCode, Code Snippets et FluentSnippets, un extrait PHP dont le code plante dans un rappel d’action (`wp_head`) laisse-t-il le site en erreur, l’extension le coupe-t-elle seule, et quels gestes le coupent sans administration ?

- Un site WordPress neuf par extension (image `wordpress:cli-php8.6`, `wp server`, MariaDB 11.4 en mémoire), extension en version épinglée, réglages par défaut.
- Deux extraits actifs, créés par les classes de l’extension : l’un ajoute un commentaire témoin au pied de page, l’autre appelle une fonction absente dans `wp_head`.
- Trois visites de l’accueil, la page de connexion, puis chaque moyen de coupure : paramètre d’adresse sans connexion, constante, désactivation de l’extension par WP-CLI, et mode autonome de FluentSnippets.

Limites : visites sans connexion seulement ; versions gratuites. Aucune mesure de durée.
Rejouer : `bash run.sh`.

Limite : PHP en ligne de commande, sans tampon de sortie. L’erreur survient après l’envoi des en-têtes, d’où un code 200 sur une page coupée ; avec un tampon (`output_buffering`), le même défaut peut rendre 500.
