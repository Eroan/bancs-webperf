// mesure.mjs <moteur> <réseau> <port> <passages> <spki> : première visite, ordre tiré au sort, un moteur par serveur
import https from 'node:https';
import { chromium, firefox, webkit } from 'playwright';
const [, , moteur, reseau, port, P, spki] = process.argv;
const b = await { chrome: () => chromium.launch({ channel: 'chrome', headless: true, args: ['--ignore-certificate-errors-spki-list=' + spki] }), firefox: () => firefox.launch({ headless: true }), webkit: () => webkit.launch({ headless: true }) }[moteur]();
const ouvre = async () => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: moteur !== 'firefox', ignoreHTTPSErrors: true }); const p = await c.newPage();
  await p.addInitScript(() => { window.__titre = -1; const v = () => { if (__titre < 0 && document.title) __titre = Math.round(performance.now()); }; new MutationObserver(v).observe(document, { childList: true, subtree: true, characterData: true }); }); return [c, p]; };
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); if (base > 1e4) throw new Error('serveur injoignable');
const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 60000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
let num = 0;
const t = async (cas) => { const [c, p] = await ouvre(); const id = `${moteur}-${reseau}-${++num}`; await p.goto(`https://127.0.0.1:${port}/v/${id}/${cas}.html`, { waitUntil: 'load', timeout: 120000 });
  await p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 }); await p.waitForTimeout(400);
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), fin = (q) => Math.round(Math.max(-1, ...R.filter((k) => q.test(k.name)).map((k) => k.responseEnd))), deb = (q) => Math.round(R.find((k) => q.test(k.name))?.startTime ?? -1); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), load: Math.round(n.loadEventStart), titre: __titre, photo: fin(/hero/), feuilles: fin(/s\d\.css/), injecte: deb(/injecte/), tiersDebut: deb(/tiers\.js/), tiersFin: fin(/tiers\.js/), scripts: window.__js ?? 0, codage: document.characterSet, accent: document.title.includes('é'), largeur: innerWidth, proto: n.nextHopProtocol }; }); await c.close(); return { id, ...r }; };
const ORDRES = ['capo', 'capo-image-async-apres-css', 'cms', 'inverse', 'capo-gros-json-fin', 'gros-json-devant', 'tiers-capo', 'tiers-cms', 'tiers-inverse'];
const C = process.env.CAS ? process.env.CAS.split(',') : reseau === 'rapide' ? ORDRES : [...ORDRES, 'titre-avant', 'titre-apres', 'injection-avant', 'injection-apres', 'decouverte', 'decouverte-csp', 'decouverte-temoin', 'codage-avant', 'codage-apres', ...(moteur === 'firefox' ? [] : ['viewport-avant', 'viewport-apres'])];
await t('capo'); for (let i = 0; i < +P; i++) for (const cas of C.toSorted(() => Math.random() - .5)) { const attente = await libre(); console.log(JSON.stringify({ moteur, reseau, cas, attente, ...(await t(cas)) })); }
console.error(moteur + ' ' + b.version()); await b.close();
