# Protocole : poids d'un bundle selon l'import, le découpage et la cible

Question : à fonction égale, combien d'octets livre-t-on selon la façon d'importer une bibliothèque (Lodash entier,
import nommé, sous-chemin, version ES), selon qu'elle est importée au démarrage ou au clic, et selon la cible de
navigateurs donnée à Babel (`browserslist`, polyfills core-js) ?

Builds de production de Vite et de webpack, versions exactes du `package.json`, tailles lues sur les fichiers produits.
Aucun chronométrage, aucun navigateur : le résultat ne dépend pas de la machine. Limite : quelques lignes de code
applicatif, le gain relatif d'un vrai projet sera différent. Rejouer : `npm i && bash run.sh`.
