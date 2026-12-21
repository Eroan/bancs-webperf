# Protocole : InteractionContentfulPaint, ce que l'entrée attribue à une interaction

Écrit le 2026-12-21, avant la série. Point de départ : le billet « InteractionContentfulPaint – the powerful new
performance API that may have escaped your notice this year » (Barry Pollard, Chrome, Web Performance Calendar,
2026-12-20), qui présente l'entrée `interaction-contentful-paint` comme un moyen de mesurer ce qu'affiche n'importe
quelle interaction, avec ou sans navigation douce, sans aucune mesure.

## Questions

1. L'entrée sort-elle pour une interaction qui ne change pas l'URL (« charger plus ») ?
2. Le navigateur rattache-t-il au clic un contenu inséré après un `fetch`, et une image arrivée ensuite ?
3. Écarte-t-il un contenu peint par une minuterie posée avant le clic, et une peinture sans contenu (couleur) ?
4. N'émet-il que pour un contenu plus grand que le précédent de la même interaction ?
5. Un geste suivant (clic, défilement) arrête-t-il l'enregistrement d'une interaction qui a déjà peint ?
6. Un contenu déjà présent et révélé par le clic est-il rattaché, selon la façon de le révéler (`class`, `hidden`) ?
7. Avec changement d'URL : l'entrée `soft-navigation` porte-t-elle le même `interactionId` ?
8. L'extrait publié au wiki (`blocs/mesure-zone.js`) rend-il la bonne valeur, et rien pour le cas négatif ?

## Ce que disent les textes, lus avant la série

- Spécification WICG « Soft Navigations and Interaction Contentful Paint », Draft Community Group Report du
  2026-12-18 :
  - § 4.1 : `startTime` = `startTime` de l'interaction (entrée Event Timing qui a créé le contexte), `duration` =
    instant de peinture par défaut − `startTime`, `name` vide, `interactionId` = identifiant de l'interaction ;
  - § 4.2 : un nouveau candidat n'est émis que s'il dépasse le candidat courant de la même interaction (calcul du
    LCP) ; une peinture postérieure au premier geste ou au premier défilement de l'utilisateur suivant la première
    peinture rattachée de l'interaction est ignorée ;
  - § 3.4 et note du § 3.3 : un geste ou un défilement avant la première peinture rattachée n'arrête rien ;
  - § 4.3 et § 6.1.1 : seul est rattaché un nœud modifié pendant que le contexte de l'interaction est actif (y compris
    dans ses suites asynchrones : `fetch`, `setTimeout`, `await`) ; modifications retenues : insertion, attribut
    `class` ou `style`, attribut de ressource (`src`), texte, valeur d'un champ. L'attribut `hidden` n'y figure pas ;
  - § 6.1.2 : seuls les défilements de l'utilisateur arrêtent l'enregistrement, pas `scrollTo()`.
- MDN (`InteractionContentfulPaint`, page `experimental`) : mêmes propriétés ; « seulement les tailles croissantes
  pour l'instant ». BCD 8.1.14 : Chrome 151, Edge en miroir, Firefox et Safari non.
- Doc Chrome « Soft navigations » (mise à jour le 2026-09-20) : actif par défaut depuis Chrome 151 ; associer les
  entrées à une navigation douce par `interactionId`, pas par `navigationId`.

## Montage

`serveur.mjs` (Node, port libre lu à l'exécution, marqueur `/__banc`, tout en `no-store`) sert une page par cas,
`/donnees.json?d=300` (JSON après 300 ms) et `/img/bruit-LxH.png?d=300` (image de bruit à graine fixe, après le
délai). Viewport 800 × 600, densité 1. En tête de chaque page, `sonde.js` observe `interaction-contentful-paint`,
`event` (`durationThreshold: 16`), `soft-navigation` et `largest-contentful-paint`, `buffered: true`. Chaque
gestionnaire de clic tient le thread 40 ms (boucle), pour que l'entrée Event Timing `click` sorte toujours. En fin de
corps, `blocs/mesure-zone.js`, le bloc publié au wiki, lu tel quel (zone `#resultats`).

Chrome installé (`channel: 'chrome'`), sans fenêtre, Playwright 1.65.0. Un contexte neuf par passage et par cas ;
clic sur `#bouton` 800 ms après `load`, relevé 2 000 ms après le clic. Témoin de support avant tout :
`PerformanceObserver.supportedEntryTypes` contient `interaction-contentful-paint` et `soft-navigation`.

Les entrées ICP comptées sont celles dont `interactionId` est celui du clic sur `#bouton` (entrée `click` de
l'Event Timing dont la cible est `#bouton`).

## Cas et attendus, écrits avant la série

| Cas | Ce que fait le clic | Attendu |
|---|---|---|
| `synchrone` | insère un grand paragraphe aussitôt | ≥ 1 entrée ; `startTime` = `startTime` du `click` (± 1 ms) ; `duration` = (`presentationTime` ou `paintTime`) − `startTime` (± 0,1 ms) ; `name` vide ; aucune `soft-navigation` |
| `charger-plus` | `fetch` (300 ms), puis insère trois paragraphes et une image 600 × 400 servie après 300 ms | ≥ 2 entrées ; la dernière a pour élément l'image ; `duration` de la dernière ≥ 600 ms ; aucune `soft-navigation` ; extrait publié : une valeur, égale à l'arrondi de cette `duration` |
| `minuterie-anterieure` | rien dans le DOM ; une minuterie posée au chargement insère un grand paragraphe 300 ms après le clic | 0 entrée ; le paragraphe est bien peint (LCP déjà figé : rien ; on lit son rectangle) ; extrait publié : rien |
| `couleur` | change la couleur de fond d'un bloc vide (`class`) | 0 entrée ; entrée `click` présente |
| `decroissante` | grand paragraphe aussitôt, petit paragraphe après `fetch` | exactement 1 entrée, élément = grand paragraphe |
| `croissante` | petit paragraphe aussitôt, grand après `fetch` | 2 entrées, `size` croissante, la seconde = grand paragraphe |
| `geste-apres-peinture` | comme `croissante`, puis 150 ms après le clic un second clic sur une zone inerte | 1 entrée pour le premier clic (petit paragraphe) ; le grand n'est pas rattaché |
| `defilement-apres-peinture` | comme `croissante`, puis 150 ms après le clic un défilement à la molette (100 px) | 1 entrée (petit paragraphe) ; défilement reçu (`scroll`, `scrollY` > 0) |
| `defilement-programme` | comme `croissante`, puis 150 ms après le clic `scrollTo(0, 100)` exécuté dans la page par le banc (`page.evaluate`) | 2 entrées (le défilement programmé n'arrête rien) |
| `geste-avant-peinture` | `fetch` puis grand paragraphe (rien aussitôt) ; second clic inerte 150 ms après | 1 entrée (grand paragraphe) : le geste précède la première peinture |
| `revele-classe` | retire la classe qui masque (`display: none`) un grand paragraphe présent | 1 entrée |
| `revele-hidden` | retire l'attribut `hidden` d'un grand paragraphe présent | 0 entrée (attribut absent de la liste du § 6.1.1) |
| `navigation-douce` | `history.pushState('/vue-2')` puis insère un grand paragraphe | ≥ 1 entrée ; 1 `soft-navigation` ; son `interactionId` = celui des entrées ; `getLargestInteractionContentfulPaint().interactionId` égal |

Dix passages par cas ; résultat binaire, décompte écrit par cas. Un cas n'est conforme que si les dix passages le
sont. La synthèse sort en erreur si le témoin de support échoue, si l'entrée `click` manque dans un passage, ou si
un passage échoue (exception, délai).

Limites connues avant la série : un seul moteur (seul Chromium implémente l'entrée) ; Chrome 159 installé, 160
publié le jour même (versionhistory) ; sans fenêtre ; gestes synthétisés par Playwright (CDP).

## Correction après la série

Série `serie-p10` du 2026-12-21 : `charger-plus` sorti à 9/10. Passage 2 : `duration` = 700,5 ms, extrait publié à
701 (`Math.round` de JavaScript, demi vers le haut), comparé par `round()` de Python, qui arrondit au pair (700).
Écart du comparateur, pas de l'extrait ni du navigateur : la synthèse compare désormais par `floor(x + 0,5)`, et
imprime les deux décomptes. Aucun passage retiré, aucune autre règle changée.
