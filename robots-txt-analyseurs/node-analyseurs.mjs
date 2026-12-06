// Verdicts de robots-parser (npm) sur cas.tsv ; une ligne JSON par verdict.
import { readFileSync } from 'node:fs';
import robotsParser from 'robots-parser';
const version = JSON.parse(readFileSync('node_modules/robots-parser/package.json', 'utf8')).version;
for (const l of readFileSync('cas.tsv', 'utf8').split('\n')) {
  if (!l || l.startsWith('#')) continue;
  const [f, jeton, chemin] = l.split('\t');
  const r = robotsParser('https://exemple.com/robots.txt', readFileSync(`temoins/${f}`, 'utf8'));
  console.log(JSON.stringify({ analyseur: `robots-parser ${version}`, fichier: f, jeton, chemin, verdict: r.isAllowed('https://exemple.com' + chemin, jeton) ? 'ALLOWED' : 'DISALLOWED' }));
}
