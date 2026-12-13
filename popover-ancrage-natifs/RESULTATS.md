# Résultats : Popover API, popovers imbriqués, ancrage CSS et repli

Série du 2026-12-13, Playwright 1.65.0. Moteurs lancés : chrome 159.0.8154.58, firefox 159.0, webkit 27.2.

Relevés : 405. Erreurs de test : aucune.

Un relevé absent pour un moteur est noté « non relevé » (arbre d'accessibilité : Chrome seulement, par le protocole DevTools).

## Test `popover` (`tests-popover.mjs`, page `www/popover.html`)

| Relevé | chrome | firefox | webkit | Identique |
|---|---|---|---|---|
| `support.popover` | true | true | true | oui |
| `support.hint` | hint | hint | hint | oui |
| `support.interestfor` | true | false | false | non |
| `support.commandfor` | true | true | true | oui |
| `support.closedby` | true | true | true | oui |
| `support.anchor` | true | true | true | oui |
| `support.positionArea` | true | true | true | oui |
| `support.ariaExpandedAttr` | null | null | null | oui |
| `temoinAvant` | couvercle | couvercle | couvercle | oui |
| `ouvertApresClic` | true | true | true | oui |
| `pointApres` | p1 | p1 | p1 | oui |
| `rects.boutonBas` | 31 | 32 | 30 | non |
| `rects.popoverHaut` | 31 | 32 | 30 | non |
| `rects.boutonGauche` | 20 | 20 | 20 | oui |
| `rects.popoverGauche` | 0 | 0 | 0 | oui |
| `rects.boutonCentre` | 50 | 48 | 47 | non |
| `rects.popoverCentre` | 119 | 117 | 109 | non |
| `focusApresClic` | b1 | b1 | BODY | non |
| `axOuvert.b1.role` | button | non relevé | non relevé | non |
| `axOuvert.b1.name` | Menu 1 | non relevé | non relevé | non |
| `axOuvert.b1.ignored` | false | non relevé | non relevé | non |
| `axOuvert.b1.props.invalid` | false | non relevé | non relevé | non |
| `axOuvert.b1.props.focusable` | true | non relevé | non relevé | non |
| `axOuvert.b1.props.focused` | true | non relevé | non relevé | non |
| `axOuvert.b1.props.expanded` | true | non relevé | non relevé | non |
| `axOuvert.p1.role` | group | non relevé | non relevé | non |
| `axOuvert.p1.name` |  | non relevé | non relevé | non |
| `axOuvert.p1.ignored` | false | non relevé | non relevé | non |
| `axOuvert.b2.role` | button | non relevé | non relevé | non |
| `axOuvert.b2.name` | Menu 2 | non relevé | non relevé | non |
| `axOuvert.b2.ignored` | false | non relevé | non relevé | non |
| `axOuvert.b2.props.invalid` | false | non relevé | non relevé | non |
| `axOuvert.b2.props.focusable` | true | non relevé | non relevé | non |
| `axOuvert.b2.props.expanded` | false | non relevé | non relevé | non |
| `axOuvert.p2.role` | none | non relevé | non relevé | non |
| `axOuvert.p2.ignored` | true | non relevé | non relevé | non |
| `focusApresTab` | p1a | p1a | BODY | non |
| `imbrique.p1` | true | true | true | oui |
| `imbrique.p1n` | true | true | true | oui |
| `imbrique.p2` | false | false | false | oui |
| `imbrique.h1` | false | false | false | oui |
| `imbrique.h2` | false | false | false | oui |
| `imbrique.pm` | false | false | false | oui |
| `imbrique.pi` | false | false | false | oui |
| `echap1.p1` | true | true | true | oui |
| `echap1.p1n` | false | false | false | oui |
| `echap1.p2` | false | false | false | oui |
| `echap1.h1` | false | false | false | oui |
| `echap1.h2` | false | false | false | oui |
| `echap1.pm` | false | false | false | oui |
| `echap1.pi` | false | false | false | oui |
| `echap1.focus` | BODY | BODY | BODY | oui |
| `echap2.p1` | false | false | false | oui |
| `echap2.p1n` | false | false | false | oui |
| `echap2.p2` | false | false | false | oui |
| `echap2.h1` | false | false | false | oui |
| `echap2.h2` | false | false | false | oui |
| `echap2.pm` | false | false | false | oui |
| `echap2.pi` | false | false | false | oui |
| `echap2.focus` | BODY | BODY | BODY | oui |
| `axFerme.b1.role` | button | non relevé | non relevé | non |
| `axFerme.b1.name` | Menu 1 | non relevé | non relevé | non |
| `axFerme.b1.ignored` | false | non relevé | non relevé | non |
| `axFerme.b1.props.invalid` | false | non relevé | non relevé | non |
| `axFerme.b1.props.focusable` | true | non relevé | non relevé | non |
| `axFerme.b1.props.expanded` | false | non relevé | non relevé | non |
| `axFerme.p1.role` | none | non relevé | non relevé | non |
| `axFerme.p1.ignored` | true | non relevé | non relevé | non |
| `axFerme.b2.role` | button | non relevé | non relevé | non |
| `axFerme.b2.name` | Menu 2 | non relevé | non relevé | non |
| `axFerme.b2.ignored` | false | non relevé | non relevé | non |
| `axFerme.b2.props.invalid` | false | non relevé | non relevé | non |
| `axFerme.b2.props.focusable` | true | non relevé | non relevé | non |
| `axFerme.b2.props.expanded` | false | non relevé | non relevé | non |
| `axFerme.p2.role` | none | non relevé | non relevé | non |
| `axFerme.p2.ignored` | true | non relevé | non relevé | non |
| `lightDismiss` | true | true | true | oui |
| `exclusivite.p1` | false | false | false | oui |
| `exclusivite.p2` | true | true | true | oui |
| `hint.p2` | true | true | true | oui |
| `hint.h1` | true | true | true | oui |
| `hint.apresH2.p2` | true | true | true | oui |
| `hint.apresH2.h1` | false | false | false | oui |
| `hint.apresH2.h2` | true | true | true | oui |
| `hint.valeur` | hint | hint | hint | oui |
| `manual.apresClicExterieur` | true | true | true | oui |
| `manual.apresEchap` | true | true | true | oui |
| `tabPopover.suite` | ["p1a", "p1b", "b1n", "avant", "b2", "apres"] | ["p1a", "p1b", "b1n", "avant", "b2", "apres"] | ["BODY", "BODY", "BODY", "BODY", "BODY", "BODY"] | non |
| `tabPopover.p1Ouvert` | true | true | true | oui |
| `dialogModal.suite` | ["d1a", "d1b", "BODY", "d1a", "d1b"] | ["d1a", "d1b", "BODY", "d1", "d1a"] | ["d1a", "BODY", "d1", "BODY", "d1"] | non |
| `dialogModal.clicsAvant` | 0 | 0 | 0 | oui |
| `dialogModal.ouvertApresClicFond` | true | true | true | oui |
| `dialogEchap.ouvert` | false | false | false | oui |
| `dialogEchap.focus` | bd | bd | BODY | non |
| `closedbyAny.fermeApresClicExterieur` | true | true | true | oui |
| `interestSurvol` | true | false | false | non |
| `axInterest.bi.role` | button | non relevé | non relevé | non |
| `axInterest.bi.name` | Survol (interestfor) | non relevé | non relevé | non |
| `axInterest.bi.ignored` | false | non relevé | non relevé | non |
| `axInterest.bi.props.invalid` | false | non relevé | non relevé | non |
| `axInterest.bi.props.focusable` | true | non relevé | non relevé | non |
| `axInterest.pi.role` | group | non relevé | non relevé | non |
| `axInterest.pi.name` |  | non relevé | non relevé | non |
| `axInterest.pi.ignored` | false | non relevé | non relevé | non |
| `interestApresSortie` | false | false | false | oui |
| `interestFocusClavier.focus` | bi | bi | BODY | non |
| `interestFocusClavier.ouvert` | true | false | false | non |

## Test `imbrique` (`tests-imbrique.mjs`, page `www/imbrique.html`)

| Relevé | chrome | firefox | webkit | Identique |
|---|---|---|---|---|
| `ouvertsApresSousMenu` | pm,ps | pm,ps | pm,ps | oui |
| `echap1.focus` | BODY | BODY | BODY | oui |
| `echap1.ouverts` | pm | pm | pm | oui |
| `echap2.focus` | BODY | BODY | BODY | oui |
| `echap2.ouverts` |  |  |  | oui |
| `tabDepuisBs` | s1 | s1 | BODY | non |
| `echapApresTab.focus` | BODY | BODY | BODY | oui |
| `echapApresTab.ouverts` | pm | pm | pm | oui |
| `suiteTab` | ["a1", "bs", "fin", "BODY"] | ["a1", "bs", "fin", "BODY"] | ["BODY", "BODY", "BODY", "BODY"] | non |

## Test `ancrage` (`tests-ancrage.mjs`, page `www/ancrage.html`)

| Relevé | chrome | firefox | webkit | Identique |
|---|---|---|---|---|
| `vh` | 800 | 800 | 800 | oui |
| `explicite.ancre.top` | 20 | 20 | 20 | oui |
| `explicite.ancre.bottom` | 41 | 42 | 38 | non |
| `explicite.ancre.left` | 30 | 30 | 30 | oui |
| `explicite.ancre.right` | 133 | 133 | 123 | non |
| `explicite.positionne.top` | 41 | 42 | 38 | non |
| `explicite.positionne.bottom` | 59 | 59 | 56 | non |
| `explicite.positionne.left` | 30 | 30 | 30 | oui |
| `explicite.positionne.right` | 196 | 196 | 196 | oui |
| `avecRepli.ancre.top` | 760 | 760 | 760 | oui |
| `avecRepli.ancre.bottom` | 781 | 782 | 778 | non |
| `avecRepli.ancre.left` | 30 | 30 | 30 | oui |
| `avecRepli.ancre.right` | 130 | 128 | 119 | non |
| `avecRepli.bulle.top` | 658 | 658 | 658 | oui |
| `avecRepli.bulle.bottom` | 760 | 760 | 760 | oui |
| `avecRepli.bulle.left` | 0 | 0 | 0 | oui |
| `avecRepli.bulle.right` | 162 | 162 | 162 | oui |
| `sansRepli.ancre.top` | 760 | 760 | 760 | oui |
| `sansRepli.ancre.bottom` | 781 | 782 | 778 | non |
| `sansRepli.ancre.left` | 300 | 300 | 300 | oui |
| `sansRepli.ancre.right` | 400 | 398 | 389 | non |
| `sansRepli.bulle.top` | 698 | 698 | 698 | oui |
| `sansRepli.bulle.bottom` | 800 | 800 | 800 | oui |
| `sansRepli.bulle.left` | 269 | 268 | 263 | non |
| `sansRepli.bulle.right` | 431 | 430 | 425 | non |
| `defilement.avant.ancre.top` | 181 | 181 | 183 | non |
| `defilement.avant.ancre.bottom` | 202 | 203 | 201 | non |
| `defilement.avant.ancre.left` | 31 | 31 | 31 | oui |
| `defilement.avant.ancre.right` | 136 | 137 | 127 | non |
| `defilement.avant.bulle.top` | 171 | 171 | 171 | oui |
| `defilement.avant.bulle.bottom` | 213 | 213 | 213 | oui |
| `defilement.avant.bulle.left` | 136 | 137 | 127 | non |
| `defilement.avant.bulle.right` | 298 | 299 | 289 | non |
| `defilement.apres40.ancre.top` | 141 | 141 | 143 | non |
| `defilement.apres40.ancre.bottom` | 162 | 163 | 161 | non |
| `defilement.apres40.ancre.left` | 31 | 31 | 31 | oui |
| `defilement.apres40.ancre.right` | 136 | 137 | 127 | non |
| `defilement.apres40.bulle.top` | 131 | 131 | 131 | oui |
| `defilement.apres40.bulle.bottom` | 173 | 173 | 173 | oui |
| `defilement.apres40.bulle.left` | 136 | 137 | 127 | non |
| `defilement.apres40.bulle.right` | 298 | 299 | 289 | non |
| `defilement.ancreSortie` | visible / elementFromPoint=undefined | visible / elementFromPoint=undefined | visible / elementFromPoint=undefined | oui |

## Test `repli` (`tests-repli.mjs`, page `www/repli.html`)

| Relevé | chrome | firefox | webkit | Identique |
|---|---|---|---|---|
| `vue` | [1000, 800] | [1000, 800] | [1000, 800] | oui |
| `ancre.bouton` | [20, 20, 72, 41] | [20, 20, 70, 42] | [20, 20, 68, 38] | non |
| `ancre.popover` | [20, 41, 144, 73] | [20, 42, 144, 75] | [20, 38, 144, 70] | non |
| `simulationSansAncrage.popover` | [415, 384, 585, 416] | [415, 383, 585, 417] | [415, 384, 585, 416] | non |
| `delaiInteret` | [[100, false], [200, false], [300, true], [400, true], [500, true], [600, true], [800, tru | non relevé | non relevé | non |
| `interestDelayCalcule` | normal | non relevé | non relevé | non |
| `delaiPerte` | [[100, true], [300, false], [500, false], [700, false], [900, false]] | non relevé | non relevé | non |
