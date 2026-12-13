// Serveur du banc : deux origines (page sur 127.0.0.1, autre site sur localhost), images produites à la volée, no-store.
import http from 'node:http';
import zlib from 'node:zlib';
import { readFileSync } from 'node:fs';

const SONDE = readFileSync(new URL('./sonde.js', import.meta.url), 'utf8');
const WEB_VITALS = readFileSync(new URL('./node_modules/web-vitals/dist/web-vitals.iife.js', import.meta.url), 'utf8');

// PNG en niveaux de gris 8 bits : bruit à graine fixe (mulberry32) ou gris uni.
function png(largeur, hauteur, bruit) {
  let a = (largeur * 73856093) ^ (hauteur * 19349663);
  const alea = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) & 255; };
  // bruit : 8 bits par pixel ; uni : 1 bit par pixel, tout à 0 (noir), pour rester sous 0,004 octet par pixel
  const ligne = bruit ? largeur : Math.ceil(largeur / 8);
  const brut = Buffer.alloc((ligne + 1) * hauteur);
  if (bruit) for (let y = 0; y < hauteur; y++) for (let x = 0; x < largeur; x++) brut[y * (ligne + 1) + 1 + x] = alea();
  const bloc = (type, donnees) => {
    const corps = Buffer.concat([Buffer.from(type, 'ascii'), donnees]);
    const taille = Buffer.alloc(4); taille.writeUInt32BE(donnees.length);
    const crc = Buffer.alloc(4); crc.writeUInt32BE(zlib.crc32(corps) >>> 0);
    return Buffer.concat([taille, corps, crc]);
  };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(largeur, 0); ihdr.writeUInt32BE(hauteur, 4); ihdr[8] = bruit ? 8 : 1; ihdr[9] = 0;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), bloc('IHDR', ihdr), bloc('IDAT', zlib.deflateSync(brut, { level: 9 })), bloc('IEND', Buffer.alloc(0))]);
}

function formes() {
  let s = '';
  for (let i = 0; i < 60; i++) s += `<rect x="${(i * 37) % 460}" y="${(i * 53) % 360}" width="${40 + (i % 5) * 9}" height="${30 + (i % 7) * 6}" fill="hsl(${i * 6} 70% ${35 + (i % 4) * 10}%)"/>`;
  return s + '<circle cx="250" cy="200" r="90" fill="#123"/><path d="M40 360 L250 60 L460 360 Z" fill="none" stroke="#c30" stroke-width="12"/>';
}
const VECTEUR = `<svg xmlns="http://www.w3.org/2000/svg" width="500" height="400" viewBox="0 0 500 400">${formes()}</svg>`;

const TETE = `<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><script>${SONDE}</script><style>html,body{margin:0}.petit{font:12px/12px sans-serif;margin:0}</style></head><body>`;
const PETIT = '<p class="petit" id="texte">mot</p>';
const WV = `<script>${WEB_VITALS}</script><script>window.__wv=[];webVitals.onLCP(function(m){var e=m.entries[m.entries.length-1];window.__wv.push({value:m.value,el:e&&e.element?e.element.tagName+'#'+e.element.id:null});},{reportAllChanges:true});</script>`;
const LONG = 'Le navigateur retient comme plus grand élément de contenu le bloc de texte ou l’image qui occupe la plus grande surface visible du premier écran, au moment où il est peint pour la première fois, sans tenir compte de ce qui déborde.';

export const CAS = ['instant-image', 'instant-texte', 'texte-contre-image', 'iframe-temoin', 'iframe-meme-site', 'iframe-autre-site', 'iframe-autre-site-retard', 'plein-viewport',
  'presque-plein', 'fond-body', 'fond-div', 'svg-en-ligne', 'svg-img', 'svg-image', 'partiel-seule', 'partiel', 'agrandie-seule',
  'agrandie', 'agrandie-coupee', 'uni-meme-origine', 'uni-autre-origine', 'uni-autre-origine-cors'];

function page(cas, autre) {
  const abs = (id, src, l, h, haut, gauche, plus = '') => `<img id="${id}" src="${src}" width="${l}" height="${h}" style="position:absolute;top:${haut}px;left:${gauche}px" ${plus}>`;
  const corps = {
    'instant-image': `<img id="hero" src="/img/bruit-400x300.png" width="400" height="300">${PETIT}`,
    'instant-texte': `<p id="grand" style="font:40px/1.2 sans-serif;margin:0;width:780px">${LONG}</p>`,
    'texte-contre-image': `<p id="grand" style="font:40px/1.2 sans-serif;margin:0;width:780px">${LONG}</p><img id="image" src="/img/bruit-400x300.png" width="400" height="300" style="display:block">`,
    'iframe-temoin': `<p class="petit" id="petit">mot</p><img id="grande" src="/img/bruit-500x350.png" width="500" height="350">${WV}`,
    'iframe-meme-site': `<p class="petit" id="petit">mot</p><iframe id="cadre" src="/p/cadre.html" width="600" height="400" style="border:0"></iframe>${WV}`,
    'iframe-autre-site': `<p class="petit" id="petit">mot</p><iframe id="cadre" src="${autre}/p/cadre.html" width="600" height="400" style="border:0"></iframe>${WV}`,
    'iframe-autre-site-retard': `<p class="petit" id="petit">mot</p><iframe id="cadre" src="${autre}/p/cadre-retard.html" width="600" height="400" style="border:0"></iframe>${WV}`,
    'plein-viewport': `<img id="plein" src="/img/bruit-800x600.png" width="800" height="600" style="position:fixed;top:0;left:0;display:block"><p id="texte" style="position:relative;z-index:1;font:20px/1.2 sans-serif;margin:0;background:#fff;width:300px">Texte posé sur l’image</p>`,
    'presque-plein': `<img id="presque" src="/img/bruit-800x590.png" width="800" height="590" style="position:fixed;top:0;left:0;display:block"><p id="texte" style="position:relative;z-index:1;font:20px/1.2 sans-serif;margin:0;background:#fff;width:300px">Texte posé sur l’image</p>`,
    'fond-body': `<style>body{background:url(/img/bruit-400x300.png) no-repeat;min-height:600px}</style>${PETIT}`,
    'fond-div': `<div id="fond" style="width:400px;height:300px;background:url(/img/bruit-400x300.png) no-repeat"></div>${PETIT}`,
    'svg-en-ligne': `<svg id="dessin" width="500" height="400" viewBox="0 0 500 400">${formes()}</svg>${PETIT}`,
    'svg-img': `<img id="vec" src="/img/vecteur.svg" width="500" height="400">${PETIT}`,
    'svg-image': `<svg id="dessin" width="500" height="400" viewBox="0 0 500 400"><image id="im" href="/img/bruit-400x300.png" width="400" height="300"/></svg>${PETIT}`,
    'partiel-seule': `${PETIT}${abs('coupee', '/img/bruit-700x500.png', 700, 500, 500, 0)}`,
    'partiel': `${PETIT}${abs('coupee', '/img/bruit-700x500.png', 700, 500, 500, 0)}${abs('entiere', '/img/bruit-400x300.png', 400, 300, 20, 0)}`,
    'agrandie-seule': `${PETIT}${abs('agrandie', '/img/bruit-100x100.png', 400, 400, 20, 0)}`,
    'agrandie': `${PETIT}${abs('agrandie', '/img/bruit-100x100.png', 400, 400, 20, 0)}${abs('native', '/img/bruit-300x200.png', 300, 200, 20, 420)}`,
    'agrandie-coupee': `${PETIT}${abs('agrandie', '/img/bruit-100x100.png', 400, 400, 400, 0)}`,
    'uni-meme-origine': `<img id="uni" src="/img/uni-400x300.png" width="400" height="300">${PETIT}`,
    'uni-autre-origine': `<img id="uni" src="${autre}/img/uni-400x300.png" width="400" height="300">${PETIT}`,
    'uni-autre-origine-cors': `<img id="uni" src="${autre}/img/uni-400x300.png?cors=1" crossorigin="anonymous" width="400" height="300">${PETIT}`,
    'cadre': `<img id="grande" src="/img/bruit-500x350.png" width="500" height="350">`,
    'cadre-retard': `<img id="grande" src="/img/bruit-500x350.png?retard=300" width="500" height="350">`,
  }[cas];
  return corps === undefined ? null : `${TETE}${corps}</body></html>`;
}

function ecouter(hote, autreOrigine) {
  const journal = [];
  const serveur = http.createServer((req, res) => {
    const [chemin, requete] = req.url.split('?');
    journal.push({ t: Date.now(), url: req.url });
    const envoyer = (code, type, corps, plus = {}) => { res.writeHead(code, { 'content-type': type, 'cache-control': 'no-store', ...plus }); res.end(corps); };
    if (chemin === '/__banc') return envoyer(200, 'text/plain', 'banc-lcp-instant-iframe-taille');
    const img = chemin.match(/^\/img\/(bruit|uni)-(\d+)x(\d+)\.png$/);
    if (img) {
      const retard = /^retard=(\d+)$/.exec(requete || '');
      const repondre = () => envoyer(200, 'image/png', png(+img[2], +img[3], img[1] === 'bruit'), requete === 'cors=1' ? { 'access-control-allow-origin': '*' } : {});
      return retard ? setTimeout(repondre, +retard[1]) : repondre();
    }
    if (chemin === '/img/vecteur.svg') return envoyer(200, 'image/svg+xml', VECTEUR);
    const p = chemin.match(/^\/p\/([a-z-]+)\.html$/);
    const html = p ? page(p[1], autreOrigine()) : null;
    if (html) return envoyer(200, 'text/html; charset=utf-8', html);
    return envoyer(404, 'text/plain', 'absent');
  });
  return new Promise((ok) => serveur.listen(0, '127.0.0.1', () => ok({ serveur, port: serveur.address().port, journal, origine: `http://${hote}:${serveur.address().port}` })));
}

export async function demarrer() {
  let b;
  const a = await ecouter('127.0.0.1', () => b.origine);
  b = await ecouter('localhost', () => a.origine);
  return { a, b, poids: { uni: png(400, 300, false).length, bruit: png(400, 300, true).length, vecteur: Buffer.byteLength(VECTEUR) } };
}
