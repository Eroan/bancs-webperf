# Protocole : une redirection venue d'une autre origine entre-t-elle dans `redirectCount` quand elle pose `Timing-Allow-Origin` ?

Écrit le 2026-12-06, avant la série. Un essai de tri du même jour (même binaire, deux passages, ports fixes) a guidé
les attendus ; ses chiffres ne sont pas publiés.

## Question

Navigation Timing ne compte une redirection (`redirectCount`, `redirectStart`, `redirectEnd`) que si elle reste sur
l'origine du document d'arrivée. Chromium a une fonction `NavigationTimingRedirectTimingViaTAO`, de statut `stable`
dans `third_party/blink/renderer/platform/runtime_enabled_features.json5` à l'étiquette 159.0.8154.59, dont la
description pose deux conditions : chaque redirection autorise l'origine de destination par `Timing-Allow-Origin`, et
la navigation n'est pas une navigation sans référent (« no-referrer navigation »). Sous Chrome 159, une redirection
d'une autre origine est-elle comptée, et avec quelle durée, selon l'en-tête posé et la façon dont la navigation part ?

## Montage

- `serveur.py` : deux serveurs HTTP locaux sur `127.0.0.1`, ports choisis par le système et lus dans la sortie.
  L'origine A s'adresse par `localhost:<pA>`, l'origine B par `127.0.0.1:<pB>` : deux origines distinctes.
  - `/hop` : attend 200 ms, puis répond `302` vers `dest` ; `Timing-Allow-Origin` selon `tao` (`*`, l'origine A, une
    origine tierce `http://exemple.test`, ou absent).
  - `/depart` : page de A qui navigue vers `cible` par `location.href` ; avec `ref=none`, elle porte
    `<meta name="referrer" content="no-referrer">`.
  - `/page` : page d'arrivée sur A, qui écrit dans son corps `redirectCount`, `redirectEnd - redirectStart` arrondi
    à la milliseconde et `document.referrer`.
- `run.sh` : garde de repos (inactivité médiane du processeur ≥ 85 %) avant la série ; 10 passages ; à chaque passage
  les neuf cas, ordre inversé un passage sur deux, `chrome-headless-shell` 159.0.8154.59 (Chrome for Testing,
  `vendor/recuperer-chrome.sh`, empreinte contrôlée) avec un profil neuf par cas, `--dump-dom`,
  `--virtual-time-budget=5000`. « URL ouverte » = l'URL donnée en ligne de commande, comme une adresse saisie ou un
  favori (aucun référent).
- `synthese.py` lit `brut/serie-<horodatage>.jsonl` et imprime `RESULTATS.md`.

## Cas et attendus (écrits avant la série)

| Cas | Parcours | `Timing-Allow-Origin` du saut | Attendu |
|---|---|---|---|
| `meme-origine` (témoin positif) | URL ouverte A/hop → A/page | absent | 1 redirection, ≥ 200 ms |
| `ouverte-sans-tao` | URL ouverte B/hop → A/page | absent | 0 |
| `ouverte-tao-etoile` | URL ouverte B/hop → A/page | `*` | 0 (navigation sans référent) |
| `ouverte-tao-origine` | URL ouverte B/hop → A/page | origine A | 0 (navigation sans référent) |
| `page-sans-tao` | A/depart → B/hop → A/page | absent | 0 |
| `page-tao-etoile` | A/depart → B/hop → A/page | `*` | 1, ≥ 200 ms |
| `page-tao-origine` | A/depart → B/hop → A/page | origine A | 1, ≥ 200 ms |
| `page-tao-tierce` (témoin négatif) | A/depart → B/hop → A/page | `http://exemple.test` | 0 (destination non autorisée) |
| `page-no-referrer-tao-etoile` (témoin négatif) | A/depart (`no-referrer`) → B/hop → A/page | `*` | 0 (navigation sans référent) |

## Chiffres publiés

Par cas : `redirectCount` observé (valeurs distinctes et n/10), durée de redirection en médiane [min, max] sur les
passages où elle est non nulle, référent vide ou non à l'arrivée.

## Témoins

- Marqueur `/__banc` relu sur les deux origines avant la série.
- `meme-origine` : 1 redirection d'au moins 200 ms à chaque passage (l'instrument voit une redirection et le délai
  du serveur) ; sinon la série est invalide.
- Chaque cas a rendu sa page d'arrivée (corps JSON lu) à chaque passage ; un cas sans corps invalide la série.
- `page-no-referrer-tao-etoile` arrive avec un référent vide, `page-tao-etoile` avec un référent non vide.

## Limites

- Chrome for Testing en mode sans affichage, macOS arm64, une version ; autres moteurs non mesurés (Firefox et Safari
  n'ont pas de mécanisme équivalent à cette date).
- Une seule redirection par chaîne ; une chaîne mixte (un saut sans en-tête) n'est pas mesurée.
