# Protocole : tableau triable accessible

Question : un tableau HTML trié par script garde-t-il son ordre, ses saisies, le focus et des annonces correctes ?

- Trois moteurs : Chrome installé, Firefox et WebKit de Playwright (WebKit n'est pas Safari publié). Banc fonctionnel, aucune durée mesurée.
- Les fichiers de `pages/` sont le texte publié au wiki, lus tels quels par `banc.mjs`. Les attendus sont écrits dans `synthese.py`, qui refuse la série si l'un échoue.
- Colonnes texte (accents, casse, nombres dans le texte), prix français, dates par `<time>`, valeurs vides. Clic et clavier. `focus : page` après un clic sous WebKit : ce moteur ne donne pas le focus à un bouton cliqué.
- Limites : aucun lecteur d'écran réel, tableaux à cellules fusionnées non traités.

Lancer : `npm ci && npx playwright install firefox webkit && bash run.sh`
