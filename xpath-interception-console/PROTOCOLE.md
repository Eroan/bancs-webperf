# Protocole : l'extrait de console qui relève le XPath d'un SDK de placement voit-il toutes les API XPath ?

Écrit le 2026-12-06, avant la série. Constats précédents non publiés : 2026-10-13 (Chrome 152, `document.evaluate`)
et 2026-10-23 (Chrome 155, `XPathEvaluator` et `createExpression` non relevés).

## Question

Un SDK publicitaire place un format après l'élément que désigne un XPath configuré chez la régie
(`//div[@id='…']`). Avant une refonte de thème, l'extrait suivant (fiche du wiki
`regies-publicitaires-format-mal-place-apres-une-refonte-de-theme`, copié tel quel dans `extrait.js`) relève ce
XPath depuis la console, en enveloppant `Document.prototype.evaluate` :

```js
window.__xp = [];
const evaluerOrigine = Document.prototype.evaluate;
Document.prototype.evaluate = function (x, ...reste) { window.__xp.push(String(x)); return evaluerOrigine.call(this, x, ...reste); };
// quelques secondes plus tard :
[...new Set(window.__xp)]
```

Relève-t-il le XPath quand le SDK passe par `document.evaluate`, par `new XPathEvaluator().evaluate` ou par
`document.createExpression(…).evaluate` ? Le placement reste-t-il intact ?

## Montage

- `banc.mjs` : serveur local (port choisi par le système, marqueur `/__banc`) ; page avec `<div id="zone">` et un
  « SDK » qui, 1,5 s après son exécution, évalue `//div[@id='zone']` par l'API du cas et insère `<p id="insere">`
  après l'élément trouvé.
- `cdp.mjs` : client CDP sans dépendance (WebSocket de Node) ; `chrome-headless-shell` 159.0.8154.59 (Chrome for
  Testing, `vendor/recuperer-chrome.sh`, empreinte contrôlée), un onglet neuf par cas.
- Par cas : navigation, attente de `load`, première partie de l'extrait évaluée en mode console
  (`Runtime.evaluate`, `replMode: true`) avant que le SDK n'agisse, attente de 3 s, seconde partie (la ligne qui suit
  le commentaire) évaluée de même ; placement lu (`#zone + #insere`).
- 5 passages, ordre des cas inversé un passage sur deux. Banc de verdicts, sans durée publiée : la charge du poste est relevée au départ et imprimée, pas gardée. `synthese.py` imprime `RESULTATS.md`.

## Cas et attendus (écrits avant la série)

| Cas | API du SDK | Extrait posé | Attendu |
|---|---|---|---|
| `evaluate` (témoin positif) | `document.evaluate` | avant le SDK | `["//div[@id='zone']"]` |
| `XPathEvaluator` | `new XPathEvaluator().evaluate` | avant le SDK | `[]` |
| `createExpression` | `document.createExpression(…).evaluate` | avant le SDK | `[]` |
| `evaluate-pose-tardive` (témoin négatif) | `document.evaluate` | après le SDK | `[]` |

Dans tous les cas, l'élément est placé (l'enveloppe ne change pas le résultat de l'évaluation).

## Témoins

- Le SDK a placé son élément à chaque chargement ; aucune exception à l'évaluation de l'extrait.
- Positif et négatif ci-dessus.

## Limites

- Un SDK réel peut évaluer le XPath dans un `iframe` ou un worker, ou le relire dans sa configuration sans
  l'évaluer : l'extrait ne voit que les appels faits dans le document principal.
