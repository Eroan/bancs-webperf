# Protocole : jQuery 3 chargé en `defer`, `ready` avant les scripts différés qui le suivent

Écrit le 2026-12-11, avant la série. Point de départ : une intervention du 2026-12-09 (site WordPress, Perfmatters 2.7.1
avec « Include jQuery », jQuery 3.7.1 différé) où un formulaire restait inerte en navigation privée : son script
d'initialisation, appelé dans `jQuery(document).ready`, partait avant un script différé de l'extension pas encore
téléchargé. Un rechargement, cache plein, le réparait.

## Mécanisme attendu, lu dans le code

- jQuery 3.7.1, `src/core/ready.js` : si `document.readyState` n'est plus `loading` quand jQuery s'exécute (cas d'un
  script `defer`, exécuté en `interactive`), `ready` n'attend pas `DOMContentLoaded` : il est planifié par
  `window.setTimeout( jQuery.ready )`.
- Spécification HTML (« The end », fin de l'analyse) : avant chaque script de la liste des scripts différés, le
  navigateur « fait tourner la boucle d'événements » jusqu'à ce que ce script soit prêt ; les tâches en attente,
  minuteurs compris, s'exécutent pendant cette attente.
- `jQuery.holdReady(true)` incrémente `readyWait` (`src/deprecated.js`) : `ready` ne part qu'à `holdReady(false)`.

## Variantes

Page servie par `serveur.mjs` (Node, `no-store`). Trois scripts dans l'ordre : `jquery.min.js` (3.7.1, paquet npm)
dans le `<head>`, `soumission.js` (pose `jQuery(document).ready(…)`) et `avance.js` en fin de `<body>`. `avance.js`
est servi après 1 500 ms dans les variantes « lent ».

| Variante | jQuery | `soumission.js`, `avance.js` | `avance.js` lent | Correctif `holdReady` |
|---|---|---|---|---|
| `defer-lent` | `defer` | `defer` | oui | non |
| `defer-lent-correctif` | `defer` | `defer` | oui | oui (script en ligne avant jQuery) |
| `synchrone-lent` | synchrone | synchrone | oui | non |
| `synchrone-lent-correctif` | synchrone | synchrone | oui | oui |
| `defer-rapide` | `defer` | `defer` | non | non |

Le correctif est le script en ligne publié au wiki (`correctif.js`, lu tel quel par le serveur) : il guette
l'affectation de `window.jQuery`, pose `holdReady(true)` dans la tâche qui exécute jQuery, et le lève à
`DOMContentLoaded`.

Relevés dans la page : instant et ordre de `ready`, de l'exécution de `avance.js` et de `DOMContentLoaded`.

## Attendus, écrits avant la série

- `defer-lent` : `ready` avant `avance.js` dans les trois moteurs (minuteur exécuté pendant l'attente du script lent).
- `defer-lent-correctif` : `ready` après `avance.js` et pas avant `DOMContentLoaded`, trois moteurs.
- `synchrone-lent` (témoin négatif, ordre d'un jQuery synchrone) : `ready` après `avance.js`, trois moteurs.
- `synchrone-lent-correctif` : `ready` après `avance.js` (le correctif ne retarde rien d'un jQuery synchrone au-delà
  de `DOMContentLoaded`).
- `defer-rapide` : sans attendu, relevé pour dire si le défaut dépend d'un script en retard.

Témoins de validité : `avance.js` reçu à 1 500 ms au moins après sa demande dans les variantes lentes (journal du
serveur), une seule exécution de `ready` par chargement, aucune erreur de page.

## Conditions

Playwright 1.65.0, navigateurs sans fenêtre (Chrome stable par `channel: 'chrome'`, Firefox et WebKit de Playwright),
un contexte neuf par chargement, 5 passages, variantes alternées. Garde « machine au repos » de `run.sh` (inactivité
médiane ≥ 85 %). Pas de bridage processeur : le verdict porte sur un ordre, pas sur une durée.

## Reprise avec jQuery 4

Même banc, mêmes attendus, jQuery 4.1.0 servi à la place de la version 3 (paquet `jquery4`), 3 passages, le 2026-12-23. Résultats dans `RESULTATS-jquery4.md`.

`JQUERY=jquery4 NOM=jquery4-p3 PASSAGES=3 node banc.mjs && python3 synthese.py brut/jquery4-p3.json RESULTATS-jquery4.md`
