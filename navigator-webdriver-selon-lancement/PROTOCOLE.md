# Protocole : `navigator.webdriver` selon l'outil qui lance Chrome

Question : un script tiers qui s'arrête quand `navigator.webdriver` est vrai, ou quand la fenêtre mesure 0 × 0,
s'exécute-t-il dans un Chrome sans fenêtre lancé par chrome-launcher (le lanceur de Lighthouse en ligne de commande)
ou par Playwright ?

## Montage

`banc.mjs` lance Chrome sans fenêtre de trois façons, ouvre `about:blank` et évalue `navigator.webdriver`, l'agent
utilisateur, `outerWidth` et `outerHeight`. chrome-launcher prend le premier Chrome qu'il trouve sur le poste ;
Playwright prend le Chrome stable installé.

## Instruments

Une évaluation par le protocole DevTools. Témoin : avec `--disable-blink-features=AutomationControlled`, la valeur
doit être fausse, ce qui prouve que la lecture distingue les deux états. `synthese.py` sort en erreur sinon.

## Limites

- Chrome sans fenêtre seulement : un Chrome avec fenêtre (Lighthouse lancé sans `--headless`, panneau Lighthouse des
  DevTools) et PageSpeed Insights ne sont pas mesurés.
- Lighthouse lui-même n'est pas lancé : seul son lanceur l'est, avec le drapeau `--headless=new`.
- Un seul passage : la valeur ne dépend pas du temps.

## Rejouer

```bash
npm i && bash run.sh
```
