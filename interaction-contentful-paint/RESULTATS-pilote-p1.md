# Résultats : pilote-p1

Série du 2026-12-21, Chrome 159.0.8154.108 sans fenêtre, Playwright 1.65.0, 1 passage(s) par cas.
Charge du poste (loadavg 1 min) : 5.31 au début, 6.72 à la fin.
Témoin de support (`supportedEntryTypes`) : conforme.

| Cas | Conformes | Passage type |
|---|---|---|
| `synchrone` | 1/1 | 1 entrée(s), écart startTime 0.00 ms |
| `charger-plus` | 1/1 | 2 entrées, dernière IMG#image à 691 ms, extrait [[3878, 691]] |
| `minuterie-anterieure` | 1/1 | 0 entrée(s), paragraphe peint : True, extrait [] |
| `couleur` | 1/1 | 0 entrée(s) |
| `decroissante` | 1/1 | 1 entrée(s) : ['P#grand'] |
| `croissante` | 1/1 | 2 entrée(s) : [('P#petit', 742), ('P#grand', 115209)] |
| `geste-apres-peinture` | 1/1 | 1 entrée(s) : ['P#petit'] |
| `defilement-apres-peinture` | 1/1 | 1 entrée(s) : ['P#petit'], défilement reçu : True (scrollY 100) |
| `defilement-programme` | 1/1 | 2 entrée(s) : [('P#petit', 742), ('P#grand', 115209)], scrollY 100 |
| `geste-avant-peinture` | 1/1 | 1 entrée(s) : ['P#grand'] |
| `revele-classe` | 1/1 | 1 entrée(s) : ['P#grand'], paragraphe visible : True |
| `revele-hidden` | 1/1 | 0 entrée(s), paragraphe visible : True |
| `navigation-douce` | 1/1 | 1 entrée(s), 1 soft-navigation, chemin /vue-2, plus grande {'interactionId': 9934, 'el': 'P#grand'} |

`charger-plus`, `duration` de la dernière entrée (image servie après 300 ms, JSON après 300 ms) : médiane 691 ms [691, 691], n = 1.

Verdict : tous les cas conformes à l'attendu écrit avant la série.
