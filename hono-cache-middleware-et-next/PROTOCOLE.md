# Protocole : middleware de cache Hono et appel à `next()`

**Question.** Un middleware de cache qui trouve une copie, la pose dans `c.res` puis appelle `next()` épargne-t-il l'origine ?

**Montage.** Hono sous Node, une route qui interroge une origine simulée (réponse après 300 ms), et trois écritures du middleware : copie posée puis `next()` ; copie posée puis retour ; `Response` rendue. Le runtime de Cloudflare n'est pas en jeu : l'enchaînement des middlewares est celui de la bibliothèque.

**Témoin.** Sans copie en cache, chaque variante doit appeler l'origine exactement une fois.

**Relevé.** Nombre d'appels à l'origine, réponse retenue ou non par son délai, corps et en-tête reçus par le client. Le délai est posé par le banc, ce n'est pas une mesure de performance.
