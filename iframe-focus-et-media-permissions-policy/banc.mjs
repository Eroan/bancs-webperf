import http from 'node:http';
import { readFileSync, writeFileSync } from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';

const lire = f => readFileSync(new URL('./pages/' + f, import.meta.url), 'utf8');
const CONTROLE = lire('controle.js'), AGENCE = lire('en-tete-agence.txt').trim().replace('Permissions-Policy: ', '');
const EN_TETE = lire('en-tete.txt').trim().replace('Permissions-Policy: ', '');
const NONE = lire('widget.html').match(/allow="([^"]+)"/)[1];
const pause = ms => new Promise(r => setTimeout(r, ms));

// WAV de 60 s, 8 kHz, amplitude 4 sur 32768 : inaudible, mais non silencieux.
const n = 8000 * 60, wav = Buffer.alloc(44 + n * 2);
wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16);
wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28);
wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
for (let i = 0; i < n; i++) wav.writeInt16LE(Math.round(4 * Math.sin(i / 3)), 44 + i * 2);

const WIDGET = `<!doctype html><title>widget</title><button id=b>jouer</button><input id=w><input id=w2>
<dialog id=d><input id=dd></dialog><audio id=a src=/son.wav preload=auto></audio><video id=v muted src=/son.wav></video><script>
const q = new URLSearchParams(location.search), mode = q.get('mode') || 'audio'; let ctx, tic = 0, erreur = '';
const media = () => mode === 'video' ? v : a;
const jouer = () => mode === 'webaudio' ? (ctx ||= (() => { const c = new AudioContext(), o = c.createOscillator(), g = c.createGain(); g.gain.value = 0.0001; o.connect(g).connect(c.destination); o.start(); return c; })()).resume().catch(e => erreur = e.name)
  : media().play().then(() => erreur = 'accepté', e => erreur = e.name);
b.onclick = () => { if (q.get('clic') === 'deplacer') setTimeout(() => w2.focus(), 6500); else jouer(); };
setInterval(() => tic++, 50);
onmessage = e => { const m = e.data.type;
  if (m === 'prendre') w.focus(); if (m === 'fenetre') window.focus(); if (m === 'dialogue') d.showModal(); if (m === 'ouvrir') w.focus();
  if (m === 'rejouer') { erreur = 'en attente'; jouer(); }
  if (m === 'etat') parent.postMessage({ etat: { n: e.data.n, w: w.value, w2: w2.value, dd: dd.value, dialogue: d.open, focus: document.hasFocus(), paused: media().paused, t: ctx ? ctx.currentTime : media().currentTime, ctx: ctx ? ctx.state : '', tic, erreur } }, '*'); };
parent.postMessage({ pret: 1 }, '*');
</script>`;

const page = ({ corps }) => `<!doctype html><meta charset=utf-8><title>page</title><style>iframe{width:300px;height:150px}</style><input id=p><div id=c>${corps}</div><script>
let pret = 0, etats = {}, num = 0;
onmessage = e => { if (e.data.pret) pret = 1; if (e.data.etat) etats[e.data.etat.n] = e.data.etat; };
const cadre = () => document.querySelector('iframe');
const etat = async () => { const n = ++num; for (let i = 0; i < 60; i++) { cadre().contentWindow.postMessage({ type: 'etat', n }, '*'); await new Promise(r => setTimeout(r, 50)); if (etats[n]) return etats[n]; } return null; };
</script>`;

const servis = new Map(), base = {};
const serveur = () => new Promise(ok => { const s = http.createServer((req, res) => {
  res.setHeader('cache-control', 'no-store');
  if (req.url.startsWith('/son.wav')) { const m = /bytes=(\d+)-(\d*)/.exec(req.headers.range || ''); res.setHeader('content-type', 'audio/wav'); res.setHeader('accept-ranges', 'bytes');
    if (!m) { res.setHeader('content-length', wav.length); return res.end(wav); }
    const d = +m[1], f = m[2] ? +m[2] : wav.length - 1; res.writeHead(206, { 'content-range': `bytes ${d}-${f}/${wav.length}`, 'content-length': f - d + 1 }); return res.end(wav.subarray(d, f + 1)); }
  res.setHeader('content-type', 'text/html; charset=utf-8');
  if (req.url.startsWith('/widget')) return res.end(WIDGET);
  const cas = servis.get(req.url.slice(1)); if (!cas) { res.statusCode = 404; return res.end(); }
  if (cas.entete) res.setHeader('permissions-policy', cas.entete);
  res.end(page(cas));
}).listen(0, () => ok(s)); });
const s1 = await serveur(), s2 = await serveur();
base.page = `http://127.0.0.1:${s1.address().port}/`; base.tiers = `http://localhost:${s2.address().port}/widget`; base.meme = base.page + 'widget';

const cadre = ({ allow, src = base.tiers, q = '' }) => `<iframe src="${src}${q}" ${allow ? `allow="${allow}"` : ''}></iframe>`;
const publie = f => lire(f).replace('https://widget.exemple.com/', base.tiers);

// Tentative de prise de focus par le widget pendant la frappe.
const frappe = async (p, { message = 'prendre', delai = 500, avant }) => {
  if (avant) await p.evaluate(avant);
  await p.click('#p'); await p.keyboard.type('abc');
  await p.evaluate(([m, d]) => { setTimeout(() => cadre().contentWindow.postMessage({ type: m }, '*'), d); }, [message, delai]);
  await pause(delai + 500); await p.keyboard.type('def'); await pause(150);
  const e = await p.evaluate(() => etat()), v = await p.inputValue('#p');
  return { page: v, widget: e.w + e.dd, boite_ouverte: e.dialogue, focus_dans_le_widget: e.focus };
};
const nu = 'focus-without-user-activation=(self)';
const FOCUS = {
  'sans règle': { corps: () => cadre({}) },
  "allow 'none'": { corps: () => publie('widget.html') },
  'en-tête (self), autre site': { corps: () => cadre({}), entete: EN_TETE },
  'en-tête (self), même origine': { corps: () => cadre({ src: base.meme }), entete: EN_TETE, delai: 6500 },
  "allow 'none', même origine": { corps: () => cadre({ src: base.meme, allow: NONE }), delai: 6500 },
  'en-tête (self + widget)': { corps: () => cadre({}), entete: () => `focus-without-user-activation=(self "${new URL(base.tiers).origin}")` },
  'window.focus(), sans règle': { corps: () => cadre({}), message: 'fenetre' },
  "window.focus(), allow 'none'": { corps: () => publie('widget.html'), message: 'fenetre' },
  'showModal(), sans règle': { corps: () => cadre({}), message: 'dialogue' },
  "showModal(), allow 'none'": { corps: () => publie('widget.html'), message: 'dialogue' },
  'allow posé après le chargement': { corps: () => cadre({}), avant: `cadre().allow = "${NONE}"` },
};
const lancerFocus = (p, c) => frappe(p, c);

const FOCUS_SPECIAL = {
  'extrait qui-prend-le-focus.js, sans règle': { corps: () => cadre({}), jouer: async p => {
    const lignes = []; p.on('console', m => lignes.push(m.text())); await p.evaluate(lire('qui-prend-le-focus.js'));
    const v = await frappe(p, {}); return { ...v, console_nomme_le_widget: lignes.some(l => l.includes(base.tiers)) }; } },
  'clic dans le widget puis déplacement': { corps: () => cadre({ allow: NONE, q: '?clic=deplacer' }), jouer: async p => {
    await p.click('#p'); await p.keyboard.type('abc'); const b = await p.locator('iframe').boundingBox(); await p.mouse.click(b.x + 25, b.y + 18);
    await pause(7000); await p.keyboard.type('def'); await pause(150); const e = await p.evaluate(() => etat()); return { page: await p.inputValue('#p'), widget: e.w2 }; } },
  'tabulation vers le widget': { corps: () => publie('widget.html'), jouer: async p => {
    await p.click('#p'); await p.keyboard.type('abc'); await p.keyboard.press('Tab'); await pause(200); await p.keyboard.press('Tab'); await pause(200); await p.keyboard.type('def'); await pause(150);
    const e = await p.evaluate(() => etat()); return { page: await p.inputValue('#p'), widget: e.w }; } },
  'bouton de la page, sans iframe.focus()': { corps: () => publie('ouvrir-chat.html').replace(/^.*cadre\.focus\(\).*\n/m, ''), jouer: p => bouton(p) },
  'bouton de la page, avec iframe.focus()': { corps: () => publie('ouvrir-chat.html'), jouer: p => bouton(p) },
  'bouton de la page, sans règle ni iframe.focus()': { corps: () => publie('ouvrir-chat.html').replace(/^.*cadre\.focus\(\).*\n/m, '').replace(/\s+allow="[^"]+"/, ''), jouer: p => bouton(p) },
  'widget injecté sans iframe, en-tête (self)': { corps: () => '<input id=w>', sansCadre: 1, entete: nu, jouer: async p => {
    await p.click('#p'); await p.keyboard.type('abc'); await p.evaluate(() => { setTimeout(() => document.querySelector('#w').focus(), 6500); }); await pause(7000); await p.keyboard.type('def'); return { page: await p.inputValue('#p'), widget: await p.inputValue('#w') }; } },
  'iframe sans src écrite par la page, en-tête (self)': { corps: () => '<iframe></iframe>', sansCadre: 1, entete: nu, jouer: async p => {
    await p.evaluate(() => { document.querySelector('iframe').contentDocument.body.innerHTML = '<input id=w>'; }); await p.click('#p'); await p.keyboard.type('abc');
    await p.evaluate(() => { setTimeout(() => document.querySelector('iframe').contentDocument.querySelector('#w').focus(), 6500); }); await pause(7000); await p.keyboard.type('def'); await pause(150);
    return { page: await p.inputValue('#p'), widget: await p.evaluate(() => document.querySelector('iframe').contentDocument.querySelector('#w').value) }; } },
};
const bouton = async p => { await p.click('#ouvrir-chat'); await pause(500); await p.keyboard.type('def'); await pause(150); const e = await p.evaluate(() => etat()); return { widget: e.w }; };

const style = (cible, regle) => ({ cacher: `document.querySelector('${cible}').style.cssText += ';${regle}'`, montrer: `document.querySelector('${cible}').style.cssText = ''` });
const dn = style('iframe', 'display:none');
const MEDIA = {
  'sans règle, display: none': { ...dn },
  'sans règle, visibility: hidden': { ...style('iframe', 'visibility:hidden') },
  "display: none sur l'iframe": { allow: NONE, ...dn },
  'display: none sur le conteneur': { allow: NONE, ...style('#c', 'display:none') },
  'visibility: hidden': { allow: NONE, ...style('iframe', 'visibility:hidden') },
  'largeur 0': { allow: NONE, ...style('iframe', 'width:0;border:0') },
  'hauteur 0': { allow: NONE, ...style('iframe', 'height:0;border:0') },
  'panneau glissé hors écran, visibility: hidden sur le conteneur': { allow: NONE, ...style('#c', 'transform:translateX(200%);visibility:hidden') },
  'panneau glissé hors écran seul': { allow: NONE, ...style('#c', 'transform:translateX(200%)') },
  'opacity: 0': { allow: NONE, ...style('iframe', 'opacity:0') },
  'left: -9999px': { allow: NONE, ...style('iframe', 'position:absolute;left:-9999px') },
  "hors de l'écran par défilement": { allow: NONE, cacher: `document.body.style.height = '9000px'; scrollTo(0, 5000)`, montrer: 'scrollTo(0, 0)' },
  'content-visibility: hidden': { allow: NONE, ...style('#c', 'content-visibility:hidden') },
  'dialog fermé': { allow: NONE, autour: i => `<dialog id=bo open>${i}</dialog>`, cacher: `document.querySelector('#bo').close()`, montrer: `document.querySelector('#bo').show()` },
  'details fermé': { allow: NONE, autour: i => `<details id=de open><summary>s</summary>${i}</details>`, cacher: `document.querySelector('#de').open = false`, montrer: `document.querySelector('#de').open = true` },
  'Web Audio, sans règle': { mode: 'webaudio', ...dn },
  'Web Audio': { allow: NONE, mode: 'webaudio', ...dn },
  'vidéo sans son': { allow: NONE, mode: 'video', ...dn },
  'en-tête (self), autre site': { entete: EN_TETE, ...dn },
  'en-tête (self), même origine': { entete: EN_TETE, src: 'meme', ...dn },
};
const jouerMedia = async (p, c) => {
  const cliquer = async () => { const b = await p.locator('iframe').boundingBox(); await p.mouse.click(b.x + 25, b.y + 18); };
  const lecture = async () => { const x = await p.evaluate(() => etat()); await pause(700); const y = await p.evaluate(() => etat()); return { avance: y.t - x.t > 0.2, script_tourne: y.tic > x.tic, ctx: y.ctx, erreur: y.erreur }; };
  // Le premier clic peut arriver avant que le widget soit prêt : recliquer jusqu'à une lecture constatée, sinon le cas échoue.
  let visible; for (let i = 0; i < 6; i++) { await cliquer(); await pause(400); visible = await lecture(); if (visible.avance) break; }
  if (!visible.avance) throw new Error('lecture jamais démarrée');
  await p.evaluate(c.cacher); await pause(1000); const cache = await lecture();
  await p.evaluate(() => cadre().contentWindow.postMessage({ type: 'rejouer' }, '*')); await pause(500); const rejoue = await lecture();
  await p.evaluate(c.montrer); await pause(1000); const remontre = await lecture();
  await cliquer(); await pause(500); const clic = await lecture();
  return { lit_au_depart: visible.avance, lit_une_fois_cache: cache.avance, script_tourne: cache.script_tourne, play_cache: rejoue.erreur || rejoue.ctx, lit_apres_play_cache: rejoue.avance, lit_une_fois_remontre: remontre.avance, lit_apres_clic: clic.avance, ...(c.mode === 'webaudio' ? { etat_cache: cache.ctx, etat_remontre: remontre.ctx } : {}) };
};

const PASSAGES = +(process.env.PASSAGES || 3), OUVRIERS = +(process.env.OUVRIERS || 4), filtre = process.env.MOTEURS?.split(',');
const moteurs = { chrome: () => chromium.launch({ channel: 'chrome', args: ['--site-per-process'] }), firefox: () => firefox.launch({ firefoxUserPrefs: { 'media.volume_scale': '0.0' } }), webkit: () => webkit.launch() };
const sortie = { date: new Date().toISOString(), versions: {}, passages: PASSAGES, focus: {}, media: {}, controle: {}, console: {} };
let cle = 0;
// Un navigateur par ouvrier : plusieurs onglets d'un même Chrome sans fenêtre se gênent.
await Promise.all(Object.entries(moteurs).filter(([nom]) => !filtre || filtre.includes(nom)).map(async ([nom, lancer]) => {
  const file = [];
  const cas = (type, titre, c, jouer) => { const recus = ((sortie[type][titre] ||= {})[nom] ||= []); for (let i = 0; i < PASSAGES; i++) file.push({ c, jouer, recus }); };
  for (const [t, c] of Object.entries(FOCUS)) cas('focus', t, c, p => lancerFocus(p, c));
  for (const [t, c] of Object.entries(FOCUS_SPECIAL)) cas('focus', t, c, c.jouer);
  for (const [t, c] of Object.entries(MEDIA)) cas('media', t, { ...c, corps: () => (c.autour || (x => x))(cadre({ allow: c.allow, src: c.src ? base[c.src] : base.tiers, q: `?mode=${c.mode || 'audio'}` })) }, p => jouerMedia(p, c));
  const controle = async p => ({ rendu: JSON.stringify(await p.evaluate(CONTROLE).catch(() => 'indisponible')) });
  cas('controle', 'sans règle', { corps: () => cadre({}) }, controle);
  cas('controle', "allow 'none'", { corps: () => publie('widget.html') }, controle);
  cas('controle', 'en-tête (self)', { corps: () => cadre({}), entete: EN_TETE }, controle);
  cas('controle', 'valeur agence et les deux règles', { corps: () => cadre({}), entete: AGENCE + ', ' + EN_TETE }, controle);
  await Promise.all(Array.from({ length: OUVRIERS }, async () => {
    const nav = await lancer(); sortie.versions[nom] = nav.version();
    for (let t; (t = file.shift());) {
      const url = 'cas-' + ++cle; servis.set(url, { corps: t.c.corps(), entete: typeof t.c.entete === 'function' ? t.c.entete() : t.c.entete });
      const ctx = await nav.newContext({ viewport: { width: 900, height: 700 } }), p = await ctx.newPage(); let r;
      p.on('console', m => { if (/polic|feature/i.test(m.text())) (sortie.console[nom] ||= {})[m.text().replace(/\{file.*$/, '')] = 1; });
      try { await p.goto(base.page + url); if (!t.c.sansCadre) await p.waitForFunction(() => pret, null, { timeout: 8000 }); r = await t.jouer(p); } catch (e) { r = { echec: e.message.split('\n')[0] }; }
      t.recus.push(r); await ctx.close();
    }
    await nav.close();
  }));
}));
writeFileSync(process.argv[2], JSON.stringify(sortie, null, 1)); s1.close(); s2.close(); process.exit(0);
