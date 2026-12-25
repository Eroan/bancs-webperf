// Script d'initialisation (initScript, addInitScript) : la règle est en place avant le premier rendu.
const feuille = new CSSStyleSheet();
feuille.replaceSync('.carte__media { aspect-ratio: 4 / 3; }');
document.adoptedStyleSheets.push(feuille);
