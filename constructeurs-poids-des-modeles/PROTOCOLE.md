# Protocole : poids de modèles publics de constructeurs de sites

Question : que transfère la page d'accueil d'un site neuf chez Wix, Squarespace, Webflow et Framer, avant que le client
n'y ajoute ses scripts ?

- **Échantillon** (`modeles.json`) : cinq modèles publics par constructeur, pris dans leur galerie le 2026-12-22, sans tri
  sur la performance. Ce sont des démonstrations publiées par l'éditeur ou ses créateurs, pas des sites de clients.
- **`releve.py`**, sans navigateur : curl avec un agent utilisateur de Chrome et `Accept-Encoding: br, gzip` ; octets du
  HTML ; fichiers JavaScript référencés par `<script src>`, `modulepreload` ou `preload as=script` ; part du HTML occupée
  par `<style>` et les attributs `style`. Les fichiers que le JavaScript charge ensuite n'y sont pas.
- **`banc.mjs`**, Chromium par Playwright, un contexte neuf par page, vue mobile (412 × 823, densité 1,75) et bureau :
  octets par type (`encodedDataLength` de `Network.loadingFinished`) jusqu'à 5 s après `load`, sans défilement ; part du
  JavaScript exécutée (couverture). Résultats dans `brut/serie-<constructeur>.json`, présents seulement si cette partie a
  tourné.

## Limites

- Cinq pages par plateforme, un seul jour, un contenu différent d'un modèle à l'autre : une plage, pas un classement.
- Les démonstrations Squarespace chargent aussi des fichiers propres à l'aperçu des modèles (`dynamic-templates-preview`,
  `sign-up-pill`).
- Aucune durée n'est mesurée.

## Rejouer

```bash
python3 releve.py
for F in wix squarespace webflow framer; do F=$F node banc.mjs; done
python3 synthese.py
```
