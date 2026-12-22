# Protocole : feuille d'impression et PDF

Question : que perd une page imprimée sans feuille d'impression, et que rétablit la feuille ?

- Trois moteurs : Chrome installé, Firefox et WebKit de Playwright (WebKit n'est pas Safari publié). Banc fonctionnel, aucune durée mesurée.
- Les fichiers de `pages/` sont le texte publié au wiki, lus tels quels par `banc.mjs`. Les attendus sont écrits dans `synthese.py`, qui refuse la série si l'un échoue.
- Styles calculés en média `print` dans les trois moteurs ; PDF produit par Chrome seul (`page.pdf`), lu par `pdftotext` et `pdfinfo` (nombre d'occurrences de repères dans le texte).
- Limites : ni imprimante réelle, ni PDF de Firefox ou de Safari.

Lancer : `npm ci && npx playwright install firefox webkit && bash run.sh`
