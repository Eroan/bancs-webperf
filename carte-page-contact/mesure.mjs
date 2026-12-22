// Page contact : iframe Google Maps, iframe en lazy loading hors écran, façade au clic, Leaflet et tuiles OpenStreetMap.
// Usage : PUPPETEER=<dossier node_modules> node mesure.mjs [passages]
import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs';
const puppeteer = createRequire(process.env.PUPPETEER + '/')('puppeteer-core'), N = +(process.argv[2] || 3);
const src = 'https://www.google.com/maps?q=Tour+Eiffel,+Paris&z=15&output=embed';
const ifr = (x = '') => `<iframe title="Plan d'accès" src="${src}" width="600" height="400" style="border:0" ${x}></iframe>`;
const V = {
  'iframe, à l\'écran': ifr(),
  'iframe loading="lazy", 4 000 px plus bas': `<div style="height:4000px"></div>${ifr('loading="lazy"')}`,
  'façade : bouton, iframe au clic': fs.readFileSync(new URL('facade.html', import.meta.url), 'utf8'),
  'Leaflet 1.9.4 et tuiles OpenStreetMap': `<link rel="stylesheet" href="/leaflet.css"><div id="m" style="width:600px;height:400px"></div><script src="/leaflet.js"></script>
    <script>const m = L.map('m').setView([48.8584, 2.2945], 15); L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { attribution: '&copy; OpenStreetMap' }).addTo(m);</script>` };
const noms = Object.keys(V), srv = http.createServer((q, r) => {
  const u = q.url.slice(1); if (/^leaflet\.(js|css)$/.test(u)) { r.setHeader('content-type', u.endsWith('js') ? 'text/javascript' : 'text/css'); return r.end(fs.readFileSync(new URL('site/' + u, import.meta.url))); }
  if (!/^\d$/.test(u)) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', 'text/html; charset=utf-8'); r.end(`<!doctype html><html lang="fr"><title>Contact</title><h1>Contact</h1>${V[noms[+u]]}`); }).listen(0);
const port = srv.address().port, nav = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const out = []; const att = ms => new Promise(f => setTimeout(f, ms));
for (let k = 1; k <= N; k++) for (let i = 0; i < noms.length; i++) {
  const ctx = await nav.createBrowserContext(), p = await ctx.newPage(), q = new Map(); let nS = 0;
  const ecoute = async c => { const pre = `${nS++}:`;
    c.on('sessionattached', async e => { await ecoute(e).catch(() => {}); await e.send('Runtime.runIfWaitingForDebugger').catch(() => {}); });
    c.on('Network.requestWillBeSent', e => q.set(pre + e.requestId, { u: e.request.url, t: e.type, o: 0 }));
    c.on('Network.loadingFinished', e => { const x = q.get(pre + e.requestId); if (x) x.o = e.encodedDataLength; });
    await c.send('Network.enable'); await c.send('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: true, flatten: true }); };
  await ecoute(await p.createCDPSession()); await p.setViewport({ width: 1280, height: 800 });
  const bilan = () => { const a = [...q.values()].filter(x => /^https?:/.test(x.u) && !/\/(\d|favicon\.ico)$/.test(new URL(x.u).pathname) || /maps\?q/.test(x.u)); return { requetes: a.length, octets: a.reduce((s, x) => s + x.o, 0), js: a.filter(x => x.t === 'Script').reduce((s, x) => s + x.o, 0), cookies: 0 }; };
  await p.goto(`http://localhost:${port}/${i}`, { waitUntil: 'load' }); await att(5000);
  const r = { variante: noms[i], passage: k, charge: bilan() };
  r.charge.cookies = (await ctx.cookies()).length;
  if (i === 2) { await p.click('.carte-facade button'); await att(5000); r.clic = bilan(); r.clic.cookies = (await ctx.cookies()).length;
    r.clic.etat = await p.evaluate(() => ({ iframe: !!document.querySelector('.carte-facade iframe'), focus: document.activeElement.tagName, adresse: !!document.querySelector('address')?.checkVisibility(), hauteur: document.querySelector('.carte-facade').offsetHeight })); }
  out.push(r); await ctx.close(); }
fs.writeFileSync(new URL(`brut/carte-${new Date().toISOString().slice(0, 10)}.json`, import.meta.url), JSON.stringify({ chrome: await nav.version(), mesures: out }, null, 1));
await nav.close(); srv.close();
