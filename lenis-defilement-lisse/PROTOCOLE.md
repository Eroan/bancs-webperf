# Protocole : Lenis face au défilement natif

Question : que change Lenis (`new Lenis({ autoRaf: true })` et sa feuille CSS) à une page : écouteurs non passifs,
molette annulée, travail au repos, `position: sticky`, clavier, préférence de mouvement réduit ?

Molette et touche réelles du pilote ; écouteurs relevés en enveloppant `addEventListener` avant Lenis ; appels à
`requestAnimationFrame` comptés pendant une seconde sans geste. Attendus d'après le README du projet : `sticky` gardé,
clavier natif (`smoothKeyboard` à `false`), lissage retiré mais défilement toujours mené par le script sous
`prefers-reduced-motion`. Limite : pas de tactile, pas de mesure de fluidité. Rejouer : `npm i && bash run.sh`.
