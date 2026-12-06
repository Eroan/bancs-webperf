# Résultats : relever le XPath évalué par un SDK de placement, depuis la console

Série `serie-2026-12-06T15-53.json`, 2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 5 passages par cas, onglet neuf par cas (charge au départ : inactivité médiane 66.6 %), extrait `extrait.js` évalué en mode console (`replMode`). Protocole : `PROTOCOLE.md`.

## Témoins

- OK : le SDK du banc a placé son élément à chaque chargement (#zone + #insere)
- OK : aucune exception à l'exécution de l'extrait
- OK : témoin positif : document.evaluate intercepté, pose avant le SDK
- OK : témoin négatif : même API, extrait posé après le SDK, rien relevé

## Par API d'évaluation

| Cas | API du SDK | Extrait posé | XPath relevés (valeurs distinctes) | Conforme à l'attendu | Élément placé |
|---|---|---|---|---|---|
| `evaluate` | `evaluate` | avant le SDK | `["//div[@id='zone']"]` | 5/5 | 5/5 |
| `XPathEvaluator` | `XPathEvaluator` | avant le SDK | `[]` | 5/5 | 5/5 |
| `createExpression` | `createExpression` | avant le SDK | `[]` | 5/5 | 5/5 |
| `evaluate-pose-tardive` | `evaluate` | après le SDK | `[]` | 5/5 | 5/5 |
