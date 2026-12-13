// Banc : la fonction d'évaluation de la règle axe « meta-viewport » (zoom non bloqué), exécutée telle quelle sur une
// série de contenus de balise viewport, aux étiquettes v4.13.0 et v4.14.1. Écrit brut/serie.json.
const fs = require('node:fs');
const VERSIONS = ['v4.13.0', 'v4.14.1'];
const CAS = ['width=device-width, initial-scale=1', 'initial-scale=1', 'user-scalable=no', 'user-scalable=0', 'user-scalable=false', 'user-scalable=yes',
  'user-scalable=1', 'user-scalable=0.5', 'maximum-scale=1', 'maximum-scale = 1', 'maximum-scale=0.5', 'maximum-scale=1.9', 'maximum-scale=2',
  'maximum-scale=3', 'maximum-scale=10', 'maximum-scale=yes', 'maximum-scale=no', 'maximum-scale=device-width', 'maximum-scale=-1', 'MAXIMUM-SCALE=1',
  'maximum-scale=1, maximum-scale=5', 'maximum-scale=5, maximum-scale=1', ''];
const lignes = CAS.map((contenu) => {
  const verdicts = {};
  for (const v of VERSIONS) {
    const regle = require(`./vendor/regle-${v}.cjs`); let donnee = null;
    const passe = regle.call({ data: (x) => { donnee = x; } }, null, {}, { attr: () => contenu });
    verdicts[v] = passe ? 'passe' : `échoue (${donnee})`;
  }
  return { contenu, verdicts };
});
fs.writeFileSync(`${__dirname}/brut/serie.json`, JSON.stringify({ date: new Date().toISOString(), node: process.version, versions: VERSIONS, lignes }, null, 1));
console.log(`écrit brut/serie.json (${lignes.length} contenus)`);
