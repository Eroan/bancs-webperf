# Résultats : attribution Long Animation Frames, script sans `crossorigin` et composant en iframe

Protocole : `PROTOCOLE.md`. Clic réel sur un bouton dont l'écouteur `traiterClic` occupe 150 ms le thread principal ; entrées `long-animation-frame` de 100 ms ou plus lues après le clic. Origines : A `http://127.0.0.1:<port A>` (pages), B `http://localhost:<port B>` (autre site), C `http://127.0.0.1:<port C>` (même site que A).

## Série `serie-2026-12-06T16-27.json` : --site-per-process

2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 5 passages, navigateur et profil neufs à chaque passage (charge au départ : inactivité médiane 88.8 %).

Témoins :

- clic reçu (compteur à 1) : 5/5 passages
- iframe lue par : /parent : cible séparée (Target.setAutoAttach); /parent-meme-site : contexte de la même page (Runtime.executionContextCreated)

| Page, contexte lu | Attendu | Conforme |
|---|---|---|
| `/sans`, page | frame attribuée à `tiers.js` de B, fonction vide, position -1 | 5/5 |
| `/avec`, page | frame attribuée à `tiers.js` de B, `traiterClic`, position ≥ 0 | 5/5 |
| `/meme-origine` (témoin), page | frame attribuée à `tiers.js` de A, `traiterClic`, position ≥ 0 | 5/5 |
| `/parent` (iframe d'un autre site), page parente | aucune frame | 5/5 |
| `/parent` (iframe d'un autre site), iframe | frame attribuée à `iframe.js` de B, `traiterClic`, position ≥ 0 | 5/5 |
| `/parent-meme-site` (iframe de même site), page parente | frame sans script | 5/5 |
| `/parent-meme-site` (iframe de même site), iframe | aucune frame | 5/5 |

Premier passage, frames de 150 ms ou plus (durée arrondie, scripts) :

```json
{
 "/sans": {
  "page": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://localhost:<port B>/tiers.js",
      "sourceFunctionName": "",
      "sourceCharPosition": -1,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/avec": {
  "page": [
   {
    "duree": 150,
    "scripts": [
     {
      "sourceURL": "http://localhost:<port B>/tiers.js",
      "sourceFunctionName": "traiterClic",
      "sourceCharPosition": 35,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/meme-origine": {
  "page": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://127.0.0.1:<port A>/tiers.js",
      "sourceFunctionName": "traiterClic",
      "sourceCharPosition": 35,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/parent": {
  "page": [],
  "iframe": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://localhost:<port B>/iframe.js",
      "sourceFunctionName": "traiterClic",
      "sourceCharPosition": 35,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/parent-meme-site": {
  "page": [
   {
    "duree": 151,
    "scripts": []
   }
  ],
  "iframe": []
 }
}
```

## Série `serie-2026-12-06T16-30.json` : défaut de chrome-headless-shell

2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 5 passages, navigateur et profil neufs à chaque passage (charge au départ : inactivité médiane 88.8 %).

Témoins :

- clic reçu (compteur à 1) : 5/5 passages
- iframe lue par : /parent : contexte de la même page (Runtime.executionContextCreated); /parent-meme-site : contexte de la même page (Runtime.executionContextCreated)

| Page, contexte lu | Attendu | Conforme |
|---|---|---|
| `/sans`, page | frame attribuée à `tiers.js` de B, fonction vide, position -1 | 5/5 |
| `/avec`, page | frame attribuée à `tiers.js` de B, `traiterClic`, position ≥ 0 | 5/5 |
| `/meme-origine` (témoin), page | frame attribuée à `tiers.js` de A, `traiterClic`, position ≥ 0 | 5/5 |
| `/parent` (iframe d'un autre site), page parente | frame sans script | 5/5 |
| `/parent` (iframe d'un autre site), iframe | aucune frame | 5/5 |
| `/parent-meme-site` (iframe de même site), page parente | frame sans script | 5/5 |
| `/parent-meme-site` (iframe de même site), iframe | aucune frame | 5/5 |

Premier passage, frames de 150 ms ou plus (durée arrondie, scripts) :

```json
{
 "/sans": {
  "page": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://localhost:<port B>/tiers.js",
      "sourceFunctionName": "",
      "sourceCharPosition": -1,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/avec": {
  "page": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://localhost:<port B>/tiers.js",
      "sourceFunctionName": "traiterClic",
      "sourceCharPosition": 35,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/meme-origine": {
  "page": [
   {
    "duree": 151,
    "scripts": [
     {
      "sourceURL": "http://127.0.0.1:<port A>/tiers.js",
      "sourceFunctionName": "traiterClic",
      "sourceCharPosition": 35,
      "invoker": "BUTTON#bouton.onclick"
     }
    ]
   }
  ]
 },
 "/parent": {
  "page": [
   {
    "duree": 151,
    "scripts": []
   }
  ],
  "iframe": []
 },
 "/parent-meme-site": {
  "page": [
   {
    "duree": 151,
    "scripts": []
   }
  ],
  "iframe": []
 }
}
```

