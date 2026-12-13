// Deux origines locales : A (127.0.0.1) sert les pages et les feuilles, B (localhost) sert une icône avec ou sans CORS.
import { createServer } from 'node:http';

export const SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M0 0h24v24z"/></svg>`; // triangle : moitié du carré
const DATA = (svg) => `url("data:image/svg+xml,${svg.replace(/</g, '%3C').replace(/>/g, '%3E').replace(/"/g, "'")}")`;
const ICONE = DATA(SVG.replace('<path', '<path fill="%23000"'));
const DIESE_BRUT = DATA(SVG.replace('<path', '<path fill="#000"'));
const SANS_XMLNS = DATA(SVG.replace(' xmlns="http://www.w3.org/2000/svg"', ''));
const CARRE = 'content:"";display:block;width:40px;height:40px;background-color:#000;';

// Résolution d'URL : la valeur est déclarée dans /css/jetons/, employée dans /css/composants/, la page est sous /p/.
export const URLS = {
  'non-enregistree': { regle: '', valeur: true },
  'image': { regle: 'syntax:"<image>";inherits:true;initial-value:linear-gradient(#0000,#0000)', valeur: true },
  'image-url': { regle: 'syntax:"<image> | <url>";inherits:true;initial-value:linear-gradient(#0000,#0000)', valeur: true },
  'url': { regle: 'syntax:"<url>";inherits:true;initial-value:url("data:,")', valeur: true },
  'url-image': { regle: 'syntax:"<url> | <image>";inherits:true;initial-value:url("data:,")', valeur: true },
  'url-image-none': { regle: 'syntax:"<url> | <image> | none";inherits:true;initial-value:none', valeur: true },
  'initiale-url': { regle: 'syntax:"<url>";inherits:true;initial-value:url("i-initiale-url.svg")', valeur: false },
  'initiale-image': { regle: 'syntax:"<image>";inherits:true;initial-value:url("i-initiale-image.svg")', valeur: false },
  'initiale-hors-syntaxe': { regle: 'syntax:"<image>";inherits:true;initial-value:none', valeur: true },
};

const pages = (B) => ({
  'flex': `<style>button{display:flex;width:120px;padding:0;border:0;font:13.3333px sans-serif}
.ar::before{content:"";width:1em;aspect-ratio:1;background:currentColor}
.wh::before{content:"";width:1em;height:1em;background:currentColor}
.fn::before{content:"";flex:none;width:1em;height:1em;background:currentColor}
#grille{display:grid;grid-template-columns:auto 1fr;width:120px;font:13.3333px sans-serif}
#bloc{font:13.3333px sans-serif}#bloc::before{display:block}</style>
<button id=ar-court class=ar>Ok</button><button id=ar-long class=ar>Supprimer définitivement ce document</button>
<button id=wh-long class=wh>Supprimer définitivement ce document</button><button id=fn-long class=fn>Supprimer définitivement ce document</button>
<div id=grille class=ar>Supprimer définitivement ce document</div><div id=bloc class=ar>Ok</div>`,
  'peinture': `<style>body{margin:8px;background:#fff}i{display:block;width:40px;height:40px;margin:4px}i::before{${CARRE}}
#temoin-carre::before{}
#temoin-vide::before{background-color:transparent}
#icone::before{mask:${ICONE} no-repeat center / contain}
#sans-repli::before{mask:var(--absente) no-repeat center / contain}
#avec-repli::before{mask:var(--absente, linear-gradient(#0000,#0000)) no-repeat center / contain}
#diese-brut::before{mask:${DIESE_BRUT} no-repeat center / contain}
#sans-xmlns::before{mask:${SANS_XMLNS} no-repeat center / contain}
#fichier::before{mask:url("/i-fichier.svg") no-repeat center / contain}
#introuvable::before{mask:url("/absente/i-404.svg") no-repeat center / contain}
#cors-sans::before{mask:url("${B}/sans/i-cors.svg") no-repeat center / contain}
#cors-avec::before{mask:url("${B}/avec/i-cors.svg") no-repeat center / contain}</style>
<i id=temoin-carre></i><i id=temoin-vide></i><i id=icone></i><i id=sans-repli></i><i id=avec-repli></i><i id=diese-brut></i><i id=sans-xmlns></i><i id=fichier></i><i id=introuvable></i><i id=cors-sans></i><i id=cors-avec></i>`,
  'marker': `<style>body{margin:8px;background:#fff;font:40px sans-serif;color:#000}summary{width:60px;overflow:hidden;white-space:nowrap;color:#000}
summary span{color:#fff}
#masque summary::marker{width:1em;height:1em;background-color:#000;mask:${ICONE} no-repeat center / contain}
#vide summary::marker{content:"";width:1em;height:1em;background-color:#000;mask:${ICONE} no-repeat center / contain}
#avant summary{list-style:none}#avant summary::-webkit-details-marker{display:none}
#avant summary::before{content:"";display:inline-block;width:1em;height:1em;background-color:#000;mask:${ICONE} no-repeat center / contain}</style>
<details id=temoin><summary><span>x</span></summary></details><details id=masque><summary><span>x</span></summary></details>
<details id=vide><summary><span>x</span></summary></details><details id=avant><summary><span>x</span></summary></details>`,
  'couleurs': `<style>body{background:#fff;color:#000;font:40px sans-serif}button{color:#c00;background:#fff;border:0}
button::before{content:"";display:inline-block;width:1em;height:1em;background-color:currentColor;mask:${ICONE} no-repeat center / contain}
#none::before{forced-color-adjust:none}#ppc::before{forced-color-adjust:preserve-parent-color}
#ppc-couleur::before{forced-color-adjust:preserve-parent-color;color:#c00}</style>
<button id=aucun>a</button><button id=none>a</button><button id=ppc>a</button><button id=ppc-couleur>a</button>`,
});

export async function demarrer() {
  const journal = [];
  const ecouter = (hote, traiter) => new Promise((ok) => { const s = createServer(traiter); s.listen(0, hote, () => ok({ serveur: s, origine: `http://${hote}:${s.address().port}` })); });
  const b = await ecouter('localhost', (req, res) => {
    journal.push({ origine: 'B', chemin: req.url, mode: req.headers['sec-fetch-mode'] || null, origin: req.headers.origin || null });
    const tete = { 'Content-Type': 'image/svg+xml', 'Cache-Control': 'no-store' };
    if (req.url.startsWith('/avec/')) tete['Access-Control-Allow-Origin'] = '*';
    res.writeHead(200, tete); res.end(SVG);
  });
  let P;
  const a = await ecouter('127.0.0.1', (req, res) => {
    const u = req.url.split('?')[0];
    journal.push({ origine: 'A', chemin: u });
    const envoyer = (type, corps) => { res.writeHead(200, { 'Content-Type': type, 'Cache-Control': 'no-store' }); res.end(corps); };
    let m;
    if (u === '/__banc') return envoyer('text/plain', 'banc-icone-masque');
    if ((m = u.match(/^\/p\/url-([a-z-]+)\.html$/)) && URLS[m[1]]) return envoyer('text/html; charset=utf-8', `<!doctype html><meta charset=utf-8><link rel=stylesheet href="/css/jetons/j-${m[1]}.css"><link rel=stylesheet href="/css/composants/c-${m[1]}.css"><i id=cible></i>`);
    if ((m = u.match(/^\/css\/jetons\/j-([a-z-]+)\.css$/)) && URLS[m[1]]) { const c = URLS[m[1]]; return envoyer('text/css', `${c.regle ? `@property --i{${c.regle}}` : ''}${c.valeur ? `:root{--i:url("i-${m[1]}.svg")}` : ''}`); }
    if ((m = u.match(/^\/css\/composants\/c-([a-z-]+)\.css$/))) return envoyer('text/css', `i{display:block;width:40px;height:40px}i::before{${CARRE}mask:var(--i) no-repeat center / contain}`);
    if ((m = u.match(/^\/p\/([a-z]+)\.html$/)) && P[m[1]]) return envoyer('text/html; charset=utf-8', `<!doctype html><meta charset=utf-8>${P[m[1]]}`);
    if (u.startsWith('/absente/')) { res.writeHead(404, { 'Content-Type': 'text/plain' }); return res.end('absent'); }
    if (/\.svg$/.test(u)) return envoyer('image/svg+xml', SVG);
    res.writeHead(404); res.end('absent');
  });
  P = pages(b.origine);
  return { a, b, journal };
}
