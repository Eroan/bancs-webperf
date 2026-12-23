# Insérer mille cartes dans la page : dix écritures

Question : `innerHTML`, `insertAdjacentHTML`, `createElement`, `template` cloné, avec ou sans `DocumentFragment` : laquelle coûte le moins, et lesquelles sont à bannir ?

- Une carte : huit éléments, un lien, un bouton ; liste en grille de quatre colonnes. 1 000 cartes, puis 24 (une page de catalogue).
- Une page neuve par mesure, isolée (`crossOriginIsolated`, horloge fine). Durée du script, puis style et mise en page forcés une fois par `offsetHeight`. Chrome installé, Firefox et WebKit de Playwright, sans fenêtre.
- Cinq passages après un passage de chauffe, ordre inversé une fois sur deux ; trois pour vingt-quatre cartes et pour le processeur ralenti ; `innerHTML +=` à 1 000 cartes : trois passages, un seul ralenti (plusieurs secondes chacun, étendue faible).
- Témoins : nombre de cartes et de liens, même hauteur de liste pour les dix écritures.
- Dernier tableau : écouteur, texte saisi et focus après un ajout dans un bloc déjà rempli.

`npm i && node banc.mjs && python3 synthese.py`.
