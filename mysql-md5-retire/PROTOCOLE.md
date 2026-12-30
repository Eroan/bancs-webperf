# Protocole : MD5() et SHA1() absents de MySQL depuis la 9.6

Question : que se passe-t-il pour une base qui se sert de `MD5()` ou de `SHA1()` quand MySQL passe de 8.4 à 9.7, et le composant `component_classic_hashing` suffit-il ?

- `run.sh` : pour chaque cas de `cas/`, un dossier de données est créé par `mysql:8.4`, arrêté proprement, puis rouvert par `mysql:9.7` (montée sur place). Les requêtes de `cas/<cas>.requetes` passent sans le composant, puis avec, puis après redémarrage. Quand 9.7 ne démarre pas, 8.4 est relancé sur les mêmes données.
- `detection.sql` : requête d'inventaire, passée en 8.4 avant la montée ; elle doit nommer l'objet de chaque cas et ne rien rendre pour `corrige-avant`.
- Un export 8.4 à colonne générée est importé dans un 9.7 neuf, sans puis avec le composant. MariaDB sert de témoin.
- Les verdicts attendus sont dans `synthese.py`, tirés du bogue MySQL 120948 avant la série. Les cas sans attendu (valeur par défaut, retour en 8.4, import) sont des constats.
- Extensions : `recuperer.py <dossier hors dépôt> brut/extensions-liste.tsv`, puis `php extensions.php <dossier> > brut/extensions.tsv`. Lecture des chaînes par `token_get_all`, commentaires et dossiers de tests exclus. TranslatePress, dont l'appel est connu, sert de témoin positif.

Limites : aucun temps mesuré ; le compte `root` sans mot de passe est propre au banc ; une requête assemblée par morceaux sans parenthèse après le nom de la fonction échappe au relevé ; les extensions payantes ne sont pas lues ; le relevé dit qu'un appel existe, pas à quel moment il s'exécute.
