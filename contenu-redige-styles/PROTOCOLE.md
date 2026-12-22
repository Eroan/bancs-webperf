# Protocole : styles d'un contenu rédigé

Question : après une remise à zéro, une feuille courte rétablit-elle tout ce qu'un éditeur peut produire, sans toucher aux composants insérés ?

- Trois moteurs : Chrome installé, Firefox et WebKit de Playwright (WebKit n'est pas Safari publié). Banc fonctionnel, aucune durée mesurée.
- Les fichiers de `pages/` sont le texte publié au wiki, lus tels quels par `banc.mjs`. Les attendus sont écrits dans `synthese.py`, qui refuse la série si l'un échoue.
- Fenêtre de 320 px. Remise à zéro par balise (puces, marges, tailles), puis la feuille, puis des classes de composants.
- `drapeau_s` : `CSS.supports('selector([type="a" s])')`.
- Limites : contenu de synthèse, pas un export d'éditeur réel.

Lancer : `npm ci && npx playwright install firefox webkit && bash run.sh`
