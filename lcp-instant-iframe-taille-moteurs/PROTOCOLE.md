# Protocole : LCP, instant rapporté, iframes et taille comptée selon le moteur

Écrit le 2026-12-13, avant la série. Point de départ : le billet « Why is mobile LCP so hard to measure? » (Tammy
Everts, Web Performance Calendar, 2026-12-12), qui affirme sans mesure que Chrome date le LCP « légèrement plus tard »
que Safari et Firefox, que l'API ne voit pas un LCP situé dans une iframe, et rappelle les exclusions de la métrique
(élément qui couvre tout le viewport, `<svg>` en ligne, partie visible seule, image agrandie).

## Questions

1. **Instant** : `renderTime` (et `startTime`) d'une entrée `largest-contentful-paint` vaut-il `presentationTime`
   (instant où l'image est présentée) ou `paintTime` (fin de la mise à jour du rendu) ? Quel écart entre les deux ?
2. **Iframe** : la page parente reçoit-elle une entrée pour une grande image située dans une iframe (même site, autre
   site) ? Que rend `web-vitals` dans la page parente ?
3. **Taille et exclusions** : image qui couvre tout le viewport, fond posé sur `body`, `<svg>` en ligne, fichier SVG
   en `<img>`, `<image>` dans un `<svg>`, image en partie hors viewport, image agrandie, image pauvre (entropie)
   de la même origine ou d'une autre origine.

## Ce que disent les textes et le code, lus avant la série

- Paint Timing (w3c.github.io/paint-timing, lu le 2026-12-13) : « default paint timestamp » = l'instant de
  présentation s'il est non nul, sinon la fin de la mise à jour du rendu ; hors isolation cross-origin, l'instant de
  présentation est arrondi au multiple de 4 ms suivant, ou plus grossier. Largest Contentful Paint : `renderTime`
  rend ce « default paint timestamp », `startTime` rend `renderTime`.
- Données de compatibilité de MDN 8.1.13 : `LargestContentfulPaint.presentationTime` depuis Chrome 145 ; exposée mais
  toujours `null` sous Firefox 140+ et Safari 26.2+ ; `paintTime` : Chrome 145, Firefox 140, Safari 26.2.
- Chromium 159.0.8154.58, `largest_contentful_paint_calculator.cc`, `ComputeEffectiveVisualSize` : une image dont la
  surface visible atteint celle du viewport est écartée ; image agrandie : surface visible × surface naturelle ÷
  surface affichée ; entropie minimale 0,05 bit par pixel, contrôlée seulement pour une ressource « CORS-same-origin »
  (`kLcpEntropyGatedOnCors`, activé par défaut). `image_paint_timing_detector.cc`, `RecordImage` : image de fond
  posée sur `body` ou `html` ignorée.
- Spécification LCP, « effective visual size » : taille égale au viewport → nul ; contenu de moins de 0,004 octet par
  pixel → nul ; image agrandie : taille divisée par le facteur d'agrandissement.
- web.dev/articles/lcp : `<svg>` en ligne non candidat, `<img src="….svg">` et `<image>` dans un `<svg>` candidats ;
  l'API ne voit pas les iframes, CrUX les compte, `web-vitals` ne couvre pas ce cas.

## Montage

`serveur.mjs` (Node) écoute sur deux ports : la page sur `127.0.0.1` (origine A), l'autre site sur `localhost`
(origine B). Tout est servi en `no-store`. Les images sont produites par le serveur, sans fichier : `bruit-LxH.png`
(niveaux de gris aléatoires à graine fixe, 8 bits par pixel, donc très au-dessus de tout seuil d'entropie),
`uni-LxH.png` (gris uni, quelques centaines d'octets, sous les deux seuils), `vecteur.svg` (formes, 500 × 400).
Viewport 800 × 600, densité 1, marges nulles. Sonde en ligne en tête de chaque document (`sonde.js`) :
`PerformanceObserver` sur `largest-contentful-paint` et `paint`, `buffered: true`, qui garde pour chaque entrée
`startTime`, `renderTime`, `loadTime`, `paintTime`, `presentationTime` (absente, `null` ou nombre), `size`, élément.
Relevé 700 ms après `load`, sans aucune interaction.

## Cas et attendus, écrits avant la série

« LCP » désigne la dernière entrée reçue par la page. Attendu « relevé » : pas d'attendu ferme, le résultat est noté.

### 1. Instant

| Cas | Page | Attendu Chrome 159 | Attendu Firefox, WebKit |
|---|---|---|---|
| `instant-image` | image 400 × 300 et un mot | `presentationTime` nombre ; `renderTime` = `presentationTime` ; `presentationTime` ≥ `paintTime` | `presentationTime` `null` ; `renderTime` = `paintTime` |
| `instant-texte` | paragraphe large, sans image | idem | idem |

Égalité jugée à 0,05 ms près. Écart `presentationTime − paintTime` relevé sous Chrome (médiane [min, max]). Limite
connue : Chrome tourne sans fenêtre, l'instant de présentation y vient d'un compositeur sans écran ; l'écart mesuré
n'est pas celui d'un téléphone.

### 2. Iframe

| Cas | Page | Attendu, trois moteurs |
|---|---|---|
| `iframe-temoin` | grande image 500 × 350 dans la page, petit paragraphe | LCP de la page = `IMG#grande` (témoin : l'image est éligible) |
| `iframe-meme-site` | petit paragraphe ; iframe de la même origine qui contient la grande image | aucune entrée de la page ne désigne l'image ; LCP de la page = `P#petit` ; LCP lu dans l'iframe = `IMG#grande` ; `web-vitals` dans la page = `P#petit` |
| `iframe-autre-site` | idem, iframe servie par l'origine B | idem |

Chrome lancé avec `--site-per-process` ; l'iframe se lit dans son propre cadre (`frame.evaluate`).

### 3. Taille et exclusions

| Cas | Page | Attendu Chrome 159 (code) | Attendu Firefox, WebKit |
|---|---|---|---|
| `plein-viewport` | `<img>` 800 × 600 fixe sur tout le viewport, paragraphe par-dessus | LCP = `P#texte` | `P#texte` (spécification) |
| `presque-plein` | témoin : même image en 800 × 590 | LCP = `IMG#presque`, taille 472 000 | idem |
| `fond-body` | fond 400 × 300 non répété sur `body`, petit paragraphe | LCP = `P#texte` | relevé |
| `fond-div` | témoin : même fond sur un `div` 400 × 300 | LCP = `DIV#fond`, taille 120 000 | idem |
| `svg-en-ligne` | `<svg>` 500 × 400 de formes, petit paragraphe | LCP = `P#texte` | idem |
| `svg-img` | `<img src="vecteur.svg">` 500 × 400, petit paragraphe | LCP = `IMG#vec`, taille 200 000 | idem |
| `svg-image` | `<svg>` contenant `<image>` 400 × 300, petit paragraphe | LCP = `image#im`, taille 120 000 | relevé |
| `partiel-seule` | image 700 × 500 dont 700 × 100 dans le viewport, petit paragraphe | LCP = `IMG#coupee`, taille 70 000 | idem |
| `partiel` | la même, plus une image 400 × 300 entière | LCP = `IMG#entiere`, taille 120 000 | idem |
| `agrandie-seule` | image de 100 × 100 affichée en 400 × 400, petit paragraphe | LCP = `IMG#agrandie`, taille 10 000 | idem (spécification) |
| `agrandie` | la même, plus une image 300 × 200 à sa taille | LCP = `IMG#native`, taille 60 000 | idem |
| `agrandie-coupee` | image de 100 × 100 affichée en 400 × 400, dont 400 × 200 dans le viewport | LCP = `IMG#agrandie`, taille 5 000 (80 000 × 10 000 ÷ 160 000 ; web.dev dit « la plus petite des deux », soit 10 000) | relevé |
| `uni-meme-origine` | image unie 400 × 300 de l'origine A, petit paragraphe | LCP = `P#texte` (entropie insuffisante) | relevé |
| `uni-autre-origine` | même image servie par l'origine B, sans CORS | LCP = `IMG#uni` (contrôle d'entropie non appliqué) | relevé |
| `uni-autre-origine-cors` | même image de l'origine B, `crossorigin` et `Access-Control-Allow-Origin` | LCP = `P#texte` | relevé |

Le « petit paragraphe » fait 12 px de haut et un mot : sa surface reste très inférieure à 5 000 px².

## Témoins de validité

Marqueur `/__banc` relu sur les deux ports avant la série ; à chaque chargement : `innerWidth` × `innerHeight`
= 800 × 600, chaque image chargée (`naturalWidth` > 0), aucune erreur de page, au moins une entrée LCP (sinon le cas
sort « aucune entrée », qui n'est pas un verdict). Poids des images unies imprimé (attendu : sous 480 octets, seuil
de la spécification pour 120 000 px²).

## Conditions

Playwright 1.65.0, navigateurs sans fenêtre : Chrome stable installé (`channel: 'chrome'`, `--site-per-process`),
Firefox et WebKit de Playwright. Un contexte neuf par chargement, 10 passages par cas, cas alternés. Garde « machine
au repos » de `run.sh` (inactivité médiane ≥ 85 %) : le cas 1 relève une durée. Pas de bridage du processeur : les
verdicts portent sur une identité de champs, un élément et une taille ; l'écart du cas 1 se publie comme relevé du
poste, sans fenêtre.

WebKit de Playwright n'est pas Safari publié : ses résultats se lisent avec les données de compatibilité à côté.

## Révisions après le pilote (2026-12-13, un passage, `brut/pilote-p1.json`), avant la série

Le pilote a tourné dans les trois moteurs, témoins de validité passés. Quatre changements, écrits avant la série :

1. **Image unie** : en 8 bits elle pesait 484 octets, au-dessus du seuil de la spécification (480). Elle passe en
   1 bit par pixel : 95 octets, sous les deux seuils (480 octets pour la spécification, 750 pour Chromium).
2. **Cas `texte-contre-image` ajouté** : au pilote, Firefox comptait 31 465 px² pour le paragraphe de `instant-texte`
   là où Chrome et WebKit en comptaient environ 210 000. Page : le même paragraphe (780 px de large, 40 px, plusieurs
   lignes) suivi d'une image 400 × 300 entière. Attendu Chrome et WebKit : LCP = `P#grand` (plus de 200 000 px²
   contre 120 000). Firefox : relevé ; si le paragraphe y reste compté sous 120 000, LCP = `IMG#image`.
3. **Iframe d'un autre site, côté cadre** : au pilote, le cadre de l'autre site n'avait reçu aucune entrée LCP sous
   Chrome ni sous WebKit (image chargée, `naturalWidth` 500), une entrée sous Firefox. Essai hors série, 10
   chargements : Chrome, entrée dans le cadre 0/10 et 1/10 (sans et avec `--site-per-process`), 10/10 quand l'image
   du cadre est servie après 300 ms ; WebKit 0/10 dans les deux cas, sans entrée `paint` non plus. Hypothèse pour
   Chrome, non lue dans le code au-delà du commentaire de `RecordImage` (« Don't process the image yet if it is
   invisible ») : l'image peinte avant que le cadre connaisse sa position dans la page a une surface visible nulle,
   et rien ne la repeint ensuite. Cas `iframe-autre-site-retard` ajouté (image du cadre servie après 300 ms). Le
   côté cadre devient un **relevé** dans les trois cas d'iframe ; l'attendu ferme reste celui de la page parente
   (aucune entrée pour l'image, LCP = `P#petit`, `web-vitals` = `P#petit`).
4. **Relevés sans attendu notés au pilote**, gardés tels quels dans la série : fond CSS sur un `div` non retenu par
   Firefox (`fond-div`), fond de `body` retenu par WebKit sous `HTML`, image unie retenue par Firefox et WebKit.

Série : 22 cas, 10 passages, 3 moteurs, soit 660 chargements.

## Lecture des résultats (série `serie-p10.json`, 2026-12-13)

Série lancée machine au repos (inactivité médiane 93,7 %, `brut/machine.txt`) ; une première tentative avait été
refusée par la garde (80,8 %), rien n'en est gardé. 660 chargements, 0 échec, témoins de validité passés.

- **Instant** : attendus tenus dans les trois moteurs. Chrome 159 : `presentationTime` nombre, multiple de 4 ms,
  `renderTime` = `presentationTime` 10/10 dans les deux cas ; écart à `paintTime` 19,2 [5,1, 35,8] ms sur 20
  chargements. Firefox 159 et WebKit 27.2 : `presentationTime` `null`, `renderTime` = `paintTime` 10/10. L'entrée
  `first-contentful-paint` suit la même règle sous Chrome et Firefox ; WebKit n'y expose aucun des deux champs.
- **Iframe, page parente** : attendus tenus, trois moteurs (0/10 entrée pour l'image, LCP et `web-vitals` sur
  `P#petit` 10/10).
- **Iframe, côté cadre** (relevé) : même site, `IMG#grande` 10/10 dans les trois moteurs. Autre site : Firefox 10/10 ;
  Chrome « aucune entrée » 10/10 quand l'image est servie aussitôt, `IMG#grande` 10/10 quand elle est servie après
  300 ms ; WebKit « aucune entrée » 10/10 dans les deux cas, et aucune entrée `paint` (0/10). Cause non établie pour
  Chrome (hypothèse du pilote non lue dans le code) ni pour WebKit.
- **Taille et exclusions** : Chrome conforme sur les 17 attendus fermes. Firefox : un écart, `fond-div` (`P#texte`
  9/10, `DIV#fond` 1/10 : un fond CSS n'y est retenu qu'une fois sur dix, cause non lue). Relevés : `fond-body` retenu
  par WebKit sous `HTML#` (120 000), ignoré par Chrome et Firefox ; image unie retenue par Firefox et WebKit dans les
  trois cas, par Chrome seulement quand elle vient de l'autre origine sans CORS ; `agrandie-coupee` 5 000 dans les
  trois moteurs ; `texte-contre-image` : `IMG#image` 10/10 sous Firefox, qui compte 31 465 px² pour le paragraphe là
  où Chrome en compte 210 496 et WebKit 210 492.

Code lu après la série, pour borner ces relevés :

- Chromium : le contrôle d'entropie limité aux ressources « CORS-same-origin » vient du commit `df73937d5c`
  (2026-09-23, « LCP: Bypass entropy check for images that don't pass the CORS check ») ; le drapeau
  `kLcpEntropyGatedOnCors` est absent de `largest_contentful_paint_calculator.cc` à l'étiquette 155.0.8059.85,
  présent et activé par défaut à 156.0.8078.80.
- Firefox : `dom/performance/LargestContentfulPaint.cpp`, étiquettes `FIREFOX_159_0_RELEASE` et
  `FIREFOX_162_0_RELEASE` : aucun contrôle d'entropie ni de poids de la ressource ; la règle du plein viewport
  (« We don't want to report things that take the entire viewport ») et la réduction d'une image agrandie y sont.
  Les deux étiquettes ne diffèrent que par la mise en file de l'entrée. Le Firefox du banc (159.0, build de
  Playwright) est en retard sur la version publiée (162.0).
- Chrome du banc : 159.0.8154.58, la version publiée étant 160.0.8195.19 le jour de la série.
