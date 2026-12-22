# Protocole : téléversement de fichiers

Question : que fait un champ de fichiers natif au second choix, au dépôt et au clavier, et que doit contrôler le serveur ?

- Trois moteurs : Chrome installé, Firefox et WebKit de Playwright (WebKit n'est pas Safari publié). Banc fonctionnel, aucune durée mesurée.
- Les fichiers de `pages/` sont le texte publié au wiki, lus tels quels par `banc.mjs`. Les attendus sont écrits dans `synthese.py`, qui refuse la série si l'un échoue.
- Fichiers fabriqués dans un dossier temporaire, serveur PHP local (`upload_max_filesize=2M`). Dépôt par glisser-déposer synthétisé par le protocole DevTools : Chrome seulement.
- `focus_possible` : un champ `hidden` et un champ masqué à l'œil reçoivent-ils le focus ?
- Limites : pas d'appareil photo ni de mobile réel.

Lancer : `npm ci && npx playwright install firefox webkit && bash run.sh`
