# Résultats : serie-p10

Série du 2026-12-21, Chrome 159.0.8154.108 sans fenêtre, Playwright 1.65.0, 10 passage(s) par cas.
Charge du poste (loadavg 1 min) : 4.64 au début, 4.25 à la fin.
Témoin de support (`supportedEntryTypes`) : conforme.

| Cas | Conformes | Passage type |
|---|---|---|
| `synchrone` | 10/10 | 1 entrée(s), écart startTime 0.00 ms |
| `charger-plus` | 10/10 | 2 entrées, dernière IMG#image à 692 ms, extrait [[1375, 692]] |
| `minuterie-anterieure` | 10/10 | 0 entrée(s), paragraphe peint : True, extrait [] |
| `couleur` | 10/10 | 0 entrée(s) |
| `decroissante` | 10/10 | 1 entrée(s) : ['P#grand'] |
| `croissante` | 10/10 | 2 entrée(s) : [('P#petit', 742), ('P#grand', 115209)] |
| `geste-apres-peinture` | 10/10 | 1 entrée(s) : ['P#petit'] |
| `defilement-apres-peinture` | 10/10 | 1 entrée(s) : ['P#petit'], défilement reçu : True (scrollY 100) |
| `defilement-programme` | 10/10 | 2 entrée(s) : [('P#petit', 742), ('P#grand', 115209)], scrollY 100 |
| `geste-avant-peinture` | 10/10 | 1 entrée(s) : ['P#grand'] |
| `revele-classe` | 10/10 | 1 entrée(s) : ['P#grand'], paragraphe visible : True |
| `revele-hidden` | 10/10 | 0 entrée(s), paragraphe visible : True |
| `navigation-douce` | 10/10 | 1 entrée(s), 1 soft-navigation, chemin /vue-2, plus grande {'interactionId': 3697, 'el': 'P#grand'} |

Comparateur de l'extrait corrigé après la série (PROTOCOLE.md, « Correction après la série ») : valeur de l'extrait égale à `Math.round(duration)` dans 10/10 passages ; avec `round()` de Python, premier comparateur, 9/10 ; durées à ,5 exact : [700.5].

`charger-plus`, `duration` de la dernière entrée (image servie après 300 ms, JSON après 300 ms) : médiane 694 ms [684, 700], n = 10.

Verdict : tous les cas conformes à l'attendu écrit avant la série.
