// Construit les quatre fichiers du banc (Vite, production, un seul app.js chacun, réglages du banc
// composant-interactif-frameworks) et contrôle ce qu'ils doivent contenir.
//   page-prod           page de la liste, React 19.3.1 de production
//   page-profiling      même page, react-dom/client remplacé par react-dom/profiling (Profiler et pistes de React actifs)
//   chargement-react    src/react.jsx du banc composant-interactif-frameworks, tel quel
//   chargement-flushsync  même composant, rendu initial forcé par flushSync dans la tâche du module
// Sortie 1 si un contrôle échoue.
import fs from 'node:fs';
import crypto from 'node:crypto';
import { build } from 'vite';
import react from '@vitejs/plugin-react';

const CIBLES = {
  'page-prod': { entree: 'page/main.jsx', alias: {} },
  'page-profiling': { entree: 'page/main.jsx', alias: { 'react-dom/client': 'react-dom/profiling' } },
  'chargement-react': { entree: 'chargement/react.jsx', alias: {} },
  'chargement-flushsync': { entree: 'chargement/react-flushsync.jsx', alias: {} },
};
for (const [nom, { entree, alias }] of Object.entries(CIBLES)) {
  await build({
    configFile: false, logLevel: 'warn', plugins: [react()], mode: 'production',
    resolve: { alias },
    build: {
      outDir: `dist/${nom}`, emptyOutDir: true, minify: true, target: 'es2022', modulePreload: false,
      rollupOptions: { input: entree, output: { entryFileNames: 'app.js', codeSplitting: false } },
    },
  });
}

const sha = (f) => crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const lire = (n) => fs.readFileSync(`dist/${n}/app.js`, 'utf8');
let echec = 0;
const controle = (libelle, ok) => { console.log(`${ok ? 'OK    ' : 'ÉCHEC '} ${libelle}`); if (!ok) echec = 1; };
for (const n of Object.keys(CIBLES)) console.log(`${sha(`dist/${n}/app.js`)}  dist/${n}/app.js  (${fs.statSync(`dist/${n}/app.js`).size} octets)`);
controle('page-profiling porte les pistes de React (« Interrupted Render »)', lire('page-profiling').includes('Interrupted Render'));
controle('page-prod ne les porte pas', !lire('page-prod').includes('Interrupted Render'));
controle('chargement-flushsync appelle flushSync, chargement-react non', /flushSync/.test(fs.readFileSync('chargement/react-flushsync.jsx', 'utf8')) && !/flushSync/.test(fs.readFileSync('chargement/react.jsx', 'utf8')));
const origine = '../composant-interactif-frameworks/dist/react/app.js';
if (fs.existsSync(origine)) console.log(`chargement-react ${sha('dist/chargement-react/app.js') === sha(origine) ? 'IDENTIQUE' : 'DIFFÉRENT'} au fichier du banc composant-interactif-frameworks (${sha(origine).slice(0, 12)})`);
process.exit(echec);
