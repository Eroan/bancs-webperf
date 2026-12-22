// INP d'un tap donné pendant le chargement : un chargement neuf par instant, cache vide, mobile émulé.
// Usage : node tap.mjs <url> <sélecteur> <instants en ms, séparés par des virgules> [passages]
// Variables : CPU (ralentissement, 4 par défaut), RESEAU=1 (4G rapide), BLOQUE (motifs d'URL à bloquer), CHROME (exécutable),
// SUITE (ms observées après le tap, 5000 par défaut).
import puppeteer from 'puppeteer-core';
const [url, selecteur, instants, passages = '3'] = process.argv.slice(2);
const { CPU = '4', RESEAU, BLOQUE, CHROME, SUITE = '5000' } = process.env;
const navigateur = await puppeteer.launch({ headless: true, ...(CHROME ? { executablePath: CHROME } : { channel: 'chrome' }) });
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

const sonde = () => {
  window.__tap = { evts: [], images: [], recu: null, recuA: 0 };
  const voir = (type, f, o = {}) => new PerformanceObserver((l) => l.getEntries().forEach(f)).observe({ type, buffered: true, ...o });
  voir('event', (e) => e.interactionId && __tap.evts.push({ nom: e.name, debut: e.startTime, traite: e.processingStart, fini: e.processingEnd, duree: e.duration }), { durationThreshold: 16 });
  voir('long-animation-frame', (e) => __tap.images.push({ debut: e.startTime, fin: e.startTime + e.duration, scripts: e.scripts.map((s) => [(s.sourceURL || '(en ligne)').replace(/[?#].*$/, '').split('/').slice(-2).join('/'), s.invoker, Math.round(s.duration)]) }));
  addEventListener('pointerdown', (e) => { __tap.recuA ||= performance.now(); __tap.recu ??= e.composedPath(); }, { capture: true, passive: true });
};
async function ouvrir() {
  const page = await navigateur.newPage(), cdp = await page.createCDPSession();
  await page.setViewport({ width: 412, height: 915, deviceScaleFactor: 2.625, isMobile: true, hasTouch: true });
  await page.setCacheEnabled(false);
  await page.evaluateOnNewDocument(sonde);
  await cdp.send('Network.enable');
  if (BLOQUE) await cdp.send('Network.setBlockedURLs', { urls: BLOQUE.split(',') });
  if (RESEAU) await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 165, downloadThroughput: 1061683, uploadThroughput: 176947 });
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: Number(CPU) });
  return page;
}
// Coordonnées de la cible, relevées une fois, page au repos.
const repos = await ouvrir();
await repos.goto(url, { waitUntil: 'load', timeout: 120000 });
await pause(3000);
const cible = await repos.evaluate((s) => { const r = document.querySelector(s)?.getBoundingClientRect(); return r && { x: r.x + Math.min(40, r.width / 2), y: r.y + r.height / 2 }; }, selecteur);
await repos.close();
if (!cible || cible.y > 900 || cible.y < 0) { console.error('cible absente ou hors du premier écran :', cible); await navigateur.close(); process.exit(1); }

for (const T of instants.split(',').map(Number)) for (let i = 1; i <= Number(passages); i++) {
  const page = await ouvrir();
  const depart = Date.now();
  page.goto(url, { waitUntil: 'load', timeout: 120000 }).catch(() => {});
  await pause(T);
  const envoi = Date.now();
  await page.touchscreen.tap(cible.x, cible.y);
  await pause(Number(SUITE));
  const r = await page.evaluate((s, envoi) => {
    const [nav] = performance.getEntriesByType('navigation'), e = [...__tap.evts].sort((a, b) => b.duree - a.duree)[0], a = Math.round;
    const page = { finDuDOM: a(nav.domContentLoadedEventEnd), load: a(nav.loadEventEnd), cibleTouchee: !!__tap.recu?.some((n) => n.matches?.(s)) };
    if (!e) return { ...page, inp: null };
    const pendant = __tap.images.filter((l) => l.debut < e.debut + e.duree && l.fin > e.debut).flatMap((l) => l.scripts).sort((x, y) => y[2] - x[2]).slice(0, 4);
    return { ...page, inp: e.duree, evenement: e.nom, attente: a(e.traite - e.debut), ...(e.nom === 'pointerdown' && { attenteVueParLaPage: a(__tap.recuA - e.debut) }), traitement: a(e.fini - e.traite), rendu: a(e.debut + e.duree - e.fini), recuA: a(e.debut), retardHorodatage: a(performance.timeOrigin + e.debut - envoi), pendant, ...(window.__tache && { tache: __tache }) };
  }, selecteur, envoi);
  console.log(JSON.stringify({ T, passage: i, envoiReel: envoi - depart, ...r }));
  await page.close();
}
await navigateur.close();
