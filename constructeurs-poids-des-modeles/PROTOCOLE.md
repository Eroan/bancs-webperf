# Protocole : poids de modèles publics de constructeurs de sites

Question : que transfère la page d'accueil d'un site neuf chez Wix, Squarespace, Webflow et Framer, avant que le client
n'y ajoute ses scripts ?

- **Échantillon** (`modeles.json`) : cinq modèles publics par constructeur, pris dans leur galerie le 2026-12-22, sans tri
  sur la performance. Ce sont des démonstrations publiées par l'éditeur ou ses créateurs, pas des sites de clients.
- **`releve.py`**, sans navigateur : curl avec un agent utilisateur de Chrome et `Accept-Encoding: br, gzip` ; octets du
  HTML ; fichiers JavaScript référencés par `<script src>`, `modulepreload` ou `preload as=script` ; part du HTML occupée
  par `<style>` et les attributs `style`. Les fichiers que le JavaScript charge ensuite n'y sont pas.
- **`banc.mjs`**, Chromium par Playwright, un contexte neuf par page, vue mobile (412 × 823, densité 1,75) et bureau
  (1 350 × 940) : octets par type (`encodedDataLength` de `Network.loadingFinished`, en-têtes compris) jusqu'à 5 s après
  `load`, sans défilement ni clic ; part du JavaScript exécutée (couverture) ; images de plus de 20 000 px² visibles au
  premier écran, et celles d'entre elles en `lazy`. Résultats dans `brut/serie-<constructeur>.json`.

## Témoins

- **Instrument** : avant chaque constructeur et dans chaque vue, une page locale de 200 000 octets de JavaScript, dont la
  moitié jamais exécutée, et d'une image de 80 000 octets en `lazy` au premier écran. Écart admis : les en-têtes HTTP.
- **Page** : code 200, chargement sans erreur, JavaScript reçu, et au moins un fichier servi par le domaine du constructeur
  (`parastorage.com`, `sqspcdn.com`, `website-files.com`, `framerusercontent.com`). Une page de blocage est donc refusée.
- Un seul témoin en échec : sortie 1, aucun résultat écrit pour ce constructeur.

## Limites

- Cinq pages par plateforme, un seul jour, un contenu différent d'un modèle à l'autre : une plage, pas un classement.
- Les démonstrations Squarespace chargent aussi des fichiers propres à l'aperçu des modèles (`dynamic-templates-preview`,
  `sign-up-pill`).
- Dans Chromium, les requêtes parties d'une iframe d'un autre site ou d'un service worker ne sont pas comptées.
- Bandeaux de consentement laissés tels quels, sans clic.
- Aucune durée n'est mesurée.

## Rejouer

```bash
npm ci
python3 releve.py                       # curl
CHROME=<chemin d'un Chromium> bash navigateur.sh   # Chromium, puis synthese.py ; sans CHROME, celui de Playwright
```
