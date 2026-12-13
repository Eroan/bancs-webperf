# Résultats : LCP, instant rapporté, iframes et taille comptée selon le moteur

Série `serie-p10.json` du 2026-12-13, 10 passages par cas, Playwright 1.65.0, web-vitals 6.2.3, navigateurs sans fenêtre.

| Moteur | Version lancée | Chargements | Échecs | Viewport 800 × 600 | Images non chargées | Erreurs de page |
|---|---|---|---|---|---|---|
| chrome | 159.0.8154.58 | 220 | 0 | 220/220 | 0 | 0 |
| firefox | 159.0 | 220 | 0 | 220/220 | 0 | 0 |
| webkit | 27.2 | 220 | 0 | 220/220 | 0 | 0 |

Total : 660 chargements, 0 échec. Machine au départ : inactivité médiane 93.7 %.

Poids des images produites par le serveur : image unie 400 × 300, 95 octets ; image de bruit 400 × 300, 120403 octets ; `vecteur.svg`, 4366 octets.

## Cas

Viewport 800 × 600, densité 1. Le « petit paragraphe » est un mot en 12 px.

| Cas | Page |
|---|---|
| `instant-image` | image 400 × 300 et un mot |
| `instant-texte` | paragraphe de 780 px de large, police de 40 px, plusieurs lignes, sans image |
| `texte-contre-image` | le même paragraphe, suivi d'une image 400 × 300 entière dans le viewport |
| `iframe-temoin` | grande image 500 × 350 dans la page, petit paragraphe |
| `iframe-meme-site` | petit paragraphe ; iframe 600 × 400 de la même origine qui contient la grande image 500 × 350 |
| `iframe-autre-site` | idem, iframe servie par un autre site |
| `iframe-autre-site-retard` | idem, image du cadre servie après 300 ms |
| `plein-viewport` | `<img>` 800 × 600 fixe sur tout le viewport, paragraphe par-dessus |
| `presque-plein` | témoin : même image en 800 × 590 |
| `fond-body` | fond 400 × 300 non répété sur `body`, petit paragraphe |
| `fond-div` | même fond sur un `div` 400 × 300, petit paragraphe |
| `svg-en-ligne` | `<svg>` en ligne de 500 × 400 fait de formes, petit paragraphe |
| `svg-img` | fichier SVG chargé par `<img>` en 500 × 400, petit paragraphe |
| `svg-image` | `<svg>` contenant un `<image>` 400 × 300, petit paragraphe |
| `partiel-seule` | image 700 × 500 dont 700 × 100 dans le viewport, petit paragraphe |
| `partiel` | la même, plus une image 400 × 300 entière |
| `agrandie-seule` | image de 100 × 100 affichée en 400 × 400, petit paragraphe |
| `agrandie` | la même, plus une image 300 × 200 à sa taille |
| `agrandie-coupee` | image de 100 × 100 affichée en 400 × 400, dont 400 × 200 dans le viewport |
| `uni-meme-origine` | image unie 400 × 300 de la même origine, petit paragraphe |
| `uni-autre-origine` | même image servie par une autre origine, sans CORS |
| `uni-autre-origine-cors` | même image d'une autre origine, avec `crossorigin` et `Access-Control-Allow-Origin` |

## 1. Instant rapporté

Dernière entrée LCP de la page. Égalités à 0,05 ms près. Durées en ms, médiane [min, max].

| Moteur | Cas | `presentationTime` | `renderTime` = `presentationTime` | `renderTime` = `paintTime` | `startTime` = `renderTime` | `presentationTime` − `paintTime` | `presentationTime` multiple de 4 ms |
|---|---|---|---|---|---|---|---|
| chrome | `instant-image` | nombre 10/10 | 10/10 | 0/10 | 10/10 | 27.2 [8.5, 35.8] | 10/10 |
| chrome | `instant-texte` | nombre 10/10 | 10/10 | 0/10 | 10/10 | 17.2 [5.1, 21.0] | 10/10 |
| firefox | `instant-image` | `null` 10/10 | 0/10 | 10/10 | 10/10 | sans objet | sans objet |
| firefox | `instant-texte` | `null` 10/10 | 0/10 | 10/10 | 10/10 | sans objet | sans objet |
| webkit | `instant-image` | `null` 10/10 | 0/10 | 10/10 | 10/10 | sans objet | sans objet |
| webkit | `instant-texte` | `null` 10/10 | 0/10 | 10/10 | 10/10 | sans objet | sans objet |

Chrome, les deux cas réunis (20 chargements) : `presentationTime` − `paintTime` = 19.2 [5.1, 35.8] ms. Relevé du poste, sans fenêtre et sans bridage : l'instant de présentation y vient d'un compositeur sans écran.

Entrée `first-contentful-paint` de la page, mêmes champs :

| Moteur | `paintTime` | `presentationTime` | `startTime` = `presentationTime` | `startTime` = `paintTime` |
|---|---|---|---|---|
| chrome | nombre 20/20 | nombre 20/20 | 20/20 | 0/20 |
| firefox | nombre 20/20 | `null` 20/20 | 0/20 | 20/20 |
| webkit | absent 20/20 | absent 20/20 | 0/20 | 0/20 |

## 2. LCP dans une iframe

| Moteur | Cas | Entrées de la page qui désignent l'image | LCP de la page | `web-vitals` dans la page | LCP lu dans le cadre | Entrée `paint` dans le cadre |
|---|---|---|---|---|---|---|
| chrome | `iframe-temoin` | 10/10 | IMG#grande 10/10 | IMG#grande 10/10 | sans objet | sans objet |
| chrome | `iframe-meme-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| chrome | `iframe-autre-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | aucune entrée 10/10 | 10/10 |
| chrome | `iframe-autre-site-retard` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| firefox | `iframe-temoin` | 10/10 | IMG#grande 10/10 | IMG#grande 10/10 | sans objet | sans objet |
| firefox | `iframe-meme-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| firefox | `iframe-autre-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| firefox | `iframe-autre-site-retard` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| webkit | `iframe-temoin` | 10/10 | IMG#grande 10/10 | IMG#grande 10/10 | sans objet | sans objet |
| webkit | `iframe-meme-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | IMG#grande 10/10 | 10/10 |
| webkit | `iframe-autre-site` | 0/10 | P#petit 10/10 | P#petit 10/10 | aucune entrée 10/10 | 0/10 |
| webkit | `iframe-autre-site-retard` | 0/10 | P#petit 10/10 | P#petit 10/10 | aucune entrée 10/10 | 0/10 |

## 3. Taille comptée et exclusions

LCP = dernière entrée de la page (élément, et taille en px² pour une image). « Attendu » : celui du protocole ; « relevé » : pas d'attendu ferme.

| Cas | Moteur | LCP obtenu | Attendu | Conforme |
|---|---|---|---|---|
| `iframe-temoin` | chrome | IMG#grande 175000 10/10 | IMG#grande 175000 | 10/10 |
| `iframe-temoin` | firefox | IMG#grande 175000 10/10 | IMG#grande 175000 | 10/10 |
| `iframe-temoin` | webkit | IMG#grande 175000 10/10 | IMG#grande 175000 | 10/10 |
| `texte-contre-image` | chrome | P#grand 10/10 | P#grand | 10/10 |
| `texte-contre-image` | firefox | IMG#image 120000 10/10 | relevé | sans objet |
| `texte-contre-image` | webkit | P#grand 10/10 | P#grand | 10/10 |
| `plein-viewport` | chrome | P#texte 10/10 | P#texte | 10/10 |
| `plein-viewport` | firefox | P#texte 10/10 | P#texte | 10/10 |
| `plein-viewport` | webkit | P#texte 10/10 | P#texte | 10/10 |
| `presque-plein` | chrome | IMG#presque 472000 10/10 | IMG#presque 472000 | 10/10 |
| `presque-plein` | firefox | IMG#presque 472000 10/10 | IMG#presque 472000 | 10/10 |
| `presque-plein` | webkit | IMG#presque 472000 10/10 | IMG#presque 472000 | 10/10 |
| `fond-body` | chrome | P#texte 10/10 | P#texte | 10/10 |
| `fond-body` | firefox | P#texte 10/10 | relevé | sans objet |
| `fond-body` | webkit | HTML# 120000 10/10 | relevé | sans objet |
| `fond-div` | chrome | DIV#fond 120000 10/10 | DIV#fond 120000 | 10/10 |
| `fond-div` | firefox | P#texte 9/10 ; DIV#fond 120000 1/10 | DIV#fond 120000 | 1/10 |
| `fond-div` | webkit | DIV#fond 120000 10/10 | DIV#fond 120000 | 10/10 |
| `svg-en-ligne` | chrome | P#texte 10/10 | P#texte | 10/10 |
| `svg-en-ligne` | firefox | P#texte 10/10 | P#texte | 10/10 |
| `svg-en-ligne` | webkit | P#texte 10/10 | P#texte | 10/10 |
| `svg-img` | chrome | IMG#vec 200000 10/10 | IMG#vec 200000 | 10/10 |
| `svg-img` | firefox | IMG#vec 200000 10/10 | IMG#vec 200000 | 10/10 |
| `svg-img` | webkit | IMG#vec 200000 10/10 | IMG#vec 200000 | 10/10 |
| `svg-image` | chrome | image#im 120000 10/10 | image#im 120000 | 10/10 |
| `svg-image` | firefox | image#im 120000 10/10 | relevé | sans objet |
| `svg-image` | webkit | image#im 120000 10/10 | relevé | sans objet |
| `partiel-seule` | chrome | IMG#coupee 70000 10/10 | IMG#coupee 70000 | 10/10 |
| `partiel-seule` | firefox | IMG#coupee 70000 10/10 | IMG#coupee 70000 | 10/10 |
| `partiel-seule` | webkit | IMG#coupee 70000 10/10 | IMG#coupee 70000 | 10/10 |
| `partiel` | chrome | IMG#entiere 120000 10/10 | IMG#entiere 120000 | 10/10 |
| `partiel` | firefox | IMG#entiere 120000 10/10 | IMG#entiere 120000 | 10/10 |
| `partiel` | webkit | IMG#entiere 120000 10/10 | IMG#entiere 120000 | 10/10 |
| `agrandie-seule` | chrome | IMG#agrandie 10000 10/10 | IMG#agrandie 10000 | 10/10 |
| `agrandie-seule` | firefox | IMG#agrandie 10000 10/10 | IMG#agrandie 10000 | 10/10 |
| `agrandie-seule` | webkit | IMG#agrandie 10000 10/10 | IMG#agrandie 10000 | 10/10 |
| `agrandie` | chrome | IMG#native 60000 10/10 | IMG#native 60000 | 10/10 |
| `agrandie` | firefox | IMG#native 60000 10/10 | IMG#native 60000 | 10/10 |
| `agrandie` | webkit | IMG#native 60000 10/10 | IMG#native 60000 | 10/10 |
| `agrandie-coupee` | chrome | IMG#agrandie 5000 10/10 | IMG#agrandie 5000 | 10/10 |
| `agrandie-coupee` | firefox | IMG#agrandie 5000 10/10 | relevé | sans objet |
| `agrandie-coupee` | webkit | IMG#agrandie 5000 10/10 | relevé | sans objet |
| `uni-meme-origine` | chrome | P#texte 10/10 | P#texte | 10/10 |
| `uni-meme-origine` | firefox | IMG#uni 120000 10/10 | relevé | sans objet |
| `uni-meme-origine` | webkit | IMG#uni 120000 10/10 | relevé | sans objet |
| `uni-autre-origine` | chrome | IMG#uni 120000 10/10 | IMG#uni 120000 | 10/10 |
| `uni-autre-origine` | firefox | IMG#uni 120000 10/10 | relevé | sans objet |
| `uni-autre-origine` | webkit | IMG#uni 120000 10/10 | relevé | sans objet |
| `uni-autre-origine-cors` | chrome | P#texte 10/10 | P#texte | 10/10 |
| `uni-autre-origine-cors` | firefox | IMG#uni 120000 10/10 | relevé | sans objet |
| `uni-autre-origine-cors` | webkit | IMG#uni 120000 10/10 | relevé | sans objet |

Bilan des attendus fermes (cas entièrement conformes sur les passages, cas avec écart, relevés) : chrome 17 conformes, 0 avec écart, 0 relevés ; firefox 9 conformes, 1 avec écart, 7 relevés ; webkit 11 conformes, 0 avec écart, 6 relevés.

Taille comptée pour le paragraphe `P#grand` (780 px de large, police de 40 px, plusieurs lignes), en px², médiane [min, max] :

| Moteur | `instant-texte` | `texte-contre-image` : entrée du paragraphe | Hauteur de la boîte du paragraphe (px) | Bas de l'image (px) |
|---|---|---|---|---|
| chrome | 210496.0 [210496.0, 210496.0] | 210496.0 [210496.0, 210496.0] | 288.0 [288.0, 288.0] | 588.0 [588.0, 588.0] |
| firefox | 31465.0 [31465.0, 31465.0] | aucune entrée | 288.0 [288.0, 288.0] | 588.0 [588.0, 588.0] |
| webkit | 210492.0 [210492.0, 210492.0] | 210492.0 [210492.0, 210492.0] | 288.0 [288.0, 288.0] | 588.0 [588.0, 588.0] |

