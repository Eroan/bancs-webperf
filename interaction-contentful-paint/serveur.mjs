// Serveur du banc ICP : une page par cas, JSON et images servis après un délai, no-store, port libre.
import http from 'node:http';
import zlib from 'node:zlib';
import { readFileSync } from 'node:fs';

const SONDE = readFileSync(new URL('./sonde.js', import.meta.url), 'utf8');
const MESURE = readFileSync(new URL('./blocs/mesure-zone.js', import.meta.url), 'utf8');

// PNG en niveaux de gris 8 bits, bruit à graine fixe (mulberry32) : très au-dessus de tout seuil d'entropie.
function png(largeur, hauteur) {
  let a = (largeur * 73856093) ^ (hauteur * 19349663);
  const alea = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) & 255; };
  const brut = Buffer.alloc((largeur + 1) * hauteur);
  for (let y = 0; y < hauteur; y++) for (let x = 0; x < largeur; x++) brut[y * (largeur + 1) + 1 + x] = alea();
  const bloc = (type, donnees) => {
    const corps = Buffer.concat([Buffer.from(type, 'ascii'), donnees]);
    const taille = Buffer.alloc(4); taille.writeUInt32BE(donnees.length);
    const crc = Buffer.alloc(4); crc.writeUInt32BE(zlib.crc32(corps) >>> 0);
    return Buffer.concat([taille, corps, crc]);
  };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(largeur, 0); ihdr.writeUInt32BE(hauteur, 4); ihdr[8] = 8; ihdr[9] = 0;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), bloc('IHDR', ihdr), bloc('IDAT', zlib.deflateSync(brut)), bloc('IEND', Buffer.alloc(0))]);
}

const GRAND = 'Le navigateur rattache à une interaction les contenus insérés pendant son traitement et dans ses suites asynchrones, puis les compare comme pour le plus grand élément de contenu.';
const AIDES = `function tenir(){var t=performance.now();while(performance.now()-t<40){}}
function para(c,id,txt){var p=document.createElement('p');p.className=c;p.id=id;p.textContent=txt;document.getElementById('resultats').appendChild(p);return p;}
function apres(f){return fetch('/donnees.json?d=300').then(function(r){return r.json();}).then(f);}
var b=document.getElementById('bouton');`;

export const CAS = {
  'synchrone': { js: `b.addEventListener('click',function(){tenir();para('grand','grand',GRAND);});` },
  'charger-plus': { js: `b.addEventListener('click',function(){tenir();apres(function(d){d.items.forEach(function(x,i){para('petit','item'+i,x);});var im=new Image(600,400);im.id='image';im.src='/img/bruit-600x400.png?d=300';document.getElementById('resultats').appendChild(im);});});` },
  'minuterie-anterieure': { js: `var fait=false;setInterval(function(){if(window.__clic&&!fait&&performance.now()-window.__clic>300){fait=true;para('grand','grand',GRAND);}},20);
b.addEventListener('click',function(){tenir();window.__clic=performance.now();});` },
  'couleur': { js: `b.addEventListener('click',function(){tenir();document.getElementById('bloc').classList.add('rouge');});`, extra: '<div id="bloc"></div>' },
  'decroissante': { js: `b.addEventListener('click',function(){tenir();para('grand','grand',GRAND);apres(function(){para('petit','petit','petit texte');});});` },
  'croissante': { js: `b.addEventListener('click',function(){tenir();para('petit','petit','petit texte');apres(function(){para('grand','grand',GRAND);});});` },
  'geste-apres-peinture': { js: 'croissante', geste: 'clic-inerte' },
  'defilement-apres-peinture': { js: 'croissante', geste: 'molette' },
  'defilement-programme': { js: 'croissante', geste: 'scrollTo' },
  'geste-avant-peinture': { js: `b.addEventListener('click',function(){tenir();apres(function(){para('grand','grand',GRAND);});});`, geste: 'clic-inerte' },
  'revele-classe': { js: `b.addEventListener('click',function(){tenir();document.getElementById('grand').classList.remove('masque');});`, extra: `<p class="grand masque" id="grand">${GRAND}</p>` },
  'revele-hidden': { js: `b.addEventListener('click',function(){tenir();document.getElementById('grand').removeAttribute('hidden');});`, extra: `<p class="grand" id="grand" hidden>${GRAND}</p>` },
  'navigation-douce': { js: `b.addEventListener('click',function(){tenir();history.pushState({},'','/vue-2');para('grand','grand',GRAND);});` },
};

function page(nom) {
  const cas = CAS[nom]; if (!cas) return null;
  const js = cas.js === 'croissante' ? CAS.croissante.js : cas.js;
  return `<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>banc ICP</title><script>${SONDE}</script>
<style>html,body{margin:0;font:16px/1.3 sans-serif}body{min-height:3000px}#entete{font:20px sans-serif;margin:0 0 8px}
#bouton{font:14px sans-serif;display:block}.grand{font:32px/1.2 sans-serif;margin:0;width:760px}.petit{font:12px/1.2 sans-serif;margin:0}
.masque{display:none}#bloc{width:300px;height:200px;background:#eee}#bloc.rouge{background:#c00}
#inerte{position:absolute;top:400px;left:600px;width:150px;height:100px}</style></head>
<body><h1 id="entete">Banc ICP : page de liste</h1><img id="initiale" src="/img/bruit-200x150.png" width="200" height="150">
<button id="bouton">Charger plus</button><div id="inerte"></div>
<div id="resultats">${cas.extra || ''}</div>
<script>var GRAND=${JSON.stringify(GRAND)};${AIDES}
${js}</script>
<script>${MESURE}</script>
</body></html>`;
}

export function demarrer() {
  const journal = [];
  const serveur = http.createServer((req, res) => {
    const [chemin, requete] = req.url.split('?');
    const q = new URLSearchParams(requete || '');
    journal.push({ t: Date.now(), url: req.url });
    const envoyer = (code, type, corps) => { res.writeHead(code, { 'content-type': type, 'cache-control': 'no-store' }); res.end(corps); };
    const plusTard = (f) => setTimeout(f, +(q.get('d') || 0));
    if (chemin === '/__banc') return envoyer(200, 'text/plain', 'banc-interaction-contentful-paint');
    if (chemin === '/favicon.ico') return envoyer(204, 'text/plain', '');
    if (chemin === '/donnees.json') return plusTard(() => envoyer(200, 'application/json', JSON.stringify({ items: ['Premier résultat chargé', 'Deuxième résultat chargé', 'Troisième résultat chargé'] })));
    const im = chemin.match(/^\/img\/bruit-(\d+)x(\d+)\.png$/);
    if (im) return plusTard(() => envoyer(200, 'image/png', png(+im[1], +im[2])));
    const pg = chemin.match(/^\/cas\/([a-z-]+)\.html$/);
    if (pg && page(pg[1])) return envoyer(200, 'text/html; charset=utf-8', page(pg[1]));
    envoyer(404, 'text/plain', 'absent');
  });
  return new Promise((ok) => serveur.listen(0, '127.0.0.1', () => ok({ serveur, journal, origine: `http://127.0.0.1:${serveur.address().port}` })));
}
