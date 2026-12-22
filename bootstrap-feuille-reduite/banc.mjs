import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { pathToFileURL } from 'node:url';
import * as sass from 'sass'; import { transform } from 'lightningcss'; import { PurgeCSS } from 'purgecss';
const ICI = import.meta.dirname; const NM = path.join(ICI, 'node_modules'); const ver = (p) => JSON.parse(fs.readFileSync(path.join(NM, p, 'package.json'), 'utf8')).version;
const min = (css) => transform({ filename: 'x.css', code: Buffer.from(css), minify: true }).code.toString();
const page = fs.readFileSync(path.join(ICI, 'page.html'), 'utf8'); const script = fs.readFileSync(path.join(ICI, 'page.js'), 'utf8');
const entiere = fs.readFileSync(path.join(NM, 'bootstrap/dist/css/bootstrap.min.css'), 'utf8');
const partiel = min(sass.compile(path.join(ICI, 'partiel.scss'), { loadPaths: [NM], quietDeps: true, silenceDeprecations: [], logger: sass.Logger.silent }).css);
const contenu = [{ raw: page, extension: 'html' }, { raw: script, extension: 'js' }];
const purge = async (raw, safelist) => min((await new PurgeCSS().purge({ content: contenu, css: [{ raw }], ...(safelist ? { safelist } : {}) }))[0].css);
const M = { 'bootstrap.min.css entier': entiere, 'Sass partiel (composants de la page)': partiel, 'PurgeCSS sur la feuille entière': await purge(entiere), 'PurgeCSS sur le Sass partiel': await purge(partiel),
  'PurgeCSS sur la feuille entière, liste de sûreté /^alert-/': await purge(entiere, { standard: [/^alert-/] }) };
const classe = (css, c) => new RegExp(`\\.${c}(?![\\w-])`).test(css);
const res = { date: new Date().toISOString().slice(0, 10), versions: Object.fromEntries(['bootstrap', 'sass', 'lightningcss', 'purgecss'].map((p) => [p, ver(p)])), mesures: Object.fromEntries(Object.entries(M).map(([k, css]) => [k, { octets: Buffer.byteLength(css), gzip: zlib.gzipSync(css, { level: 9 }).length, classes: { 'btn-primary (écrite dans le HTML)': classe(css, 'btn-primary'), 'show (posée par script, écrite entière)': classe(css, 'show'), 'alert-success (composée : `alert-${type}`)': classe(css, 'alert-success'), 'carousel (absente de la page)': classe(css, 'carousel') } }])) };
fs.writeFileSync(path.join(ICI, 'brut', 'serie.json'), JSON.stringify(res, null, 1)); console.log('brut/serie.json écrit');
