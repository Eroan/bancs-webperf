// mesure.mjs : première visite, sept premiers écrans ; quatre secondes de lecture observées après la première image de la vidéo
import https from 'node:https';
import { chromium } from 'playwright';
const [, , reseau, port, portb, P, spki] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--host-resolver-rules=MAP localhost 127.0.0.1', '--ignore-certificate-errors-spki-list=' + spki] });
const MOBILE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true };
const ouvre = async (options) => { const c = await b.newContext(options); const p = await c.newPage();
  await p.addInitScript(() => { window.__l = []; window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => __l.push([Math.round(e.startTime), (e.url || '').split('/').pop(), e.element?.tagName ?? '', e.size]))).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
  return [c, p]; };
const peint = (p) => p.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 30000 });
const hasard = (a) => a.toSorted(() => Math.random() - .5);
const t = async (cas) => { const [c, p] = await ouvre(MOBILE); const cdp = await c.newCDPSession(p); await cdp.send('Performance.enable'); await cdp.send('Network.enable'); const pr = {}; let octets = 0; cdp.on('Network.requestWillBeSent', (e) => { pr[e.request.url.split('/').pop()] ??= e.request.initialPriority; }); cdp.on('Network.dataReceived', (e) => { octets += e.encodedDataLength; });
  await p.addInitScript(() => { window.__v = { image: null, attentes: 0 }; document.addEventListener('loadeddata', (e) => { if (e.target.tagName === 'VIDEO') e.target.requestVideoFrameCallback(() => { __v.image ??= Math.round(performance.now()); }); }, true); document.addEventListener('waiting', () => { __v.attentes++; }, true); });
  await p.goto(`https://localhost:${port}/${cas}.html`, { waitUntil: 'load', timeout: 120000 }); await peint(p); const octetsLoad = octets;
  if (cas !== 'image') await p.waitForFunction(() => __v.image, null, { timeout: 60000 }); else await p.waitForTimeout(500);
  const q = async () => Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map((x) => [x.name, x.value])); const m0 = await q(); await p.waitForTimeout(4000); const m1 = await q();
  const r = await p.evaluate(() => { const n = performance.getEntriesByType('navigation')[0], R = performance.getEntriesByType('resource'), x = (q) => Math.round(R.find((k) => q.test(k.name))?.responseEnd ?? -1); const v = document.querySelector('video'); return { fcp: Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime), lcp: __l.at(-1)[0], el: __l.at(-1)[1], balise: __l.at(-1)[2], taille: __l.at(-1)[3], image: (__l.find((e) => /poster/.test(e[1])) ?? [])[0] ?? null, poster: x(/poster/), script: Math.round(window.pret ?? -1), image1: x(/i1\.jpg/), load: Math.round(n.loadEventStart), video: __v.image, attentes: __v.attentes, lue: v ? +v.currentTime.toFixed(1) : null, cls: +__cls.toFixed(4) }; });
  await c.close(); return { ...r, octetsLoad, octets, travail: +((m1.TaskDuration - m0.TaskDuration) * 1000 / 4).toFixed(1), prioPoster: pr['poster.jpg'] ?? null, prioVideo: pr['v.mp4'] ?? null }; };
// Ligne libre avant chaque visite : la vidéo précédente reste sinon en file dans netem et retarde la page suivante.
const sonde = () => new Promise((ok) => { const d = performance.now(); const q = https.get({ host: '127.0.0.1', port, path: '/vide.html', agent: false, rejectUnauthorized: false }, (r) => { r.resume(); r.on('end', () => ok(performance.now() - d)); }); q.on('error', () => ok(1e6)); });
const base = Math.min(await sonde(), await sonde(), await sonde()); const libre = async () => { const d = Date.now(); let n = 0; for (;;) { n = await sonde() < base * 1.2 ? n + 1 : 0; if (n === 2) return Date.now() - d; if (Date.now() - d > 60000) throw new Error('ligne jamais libre'); await new Promise((r) => setTimeout(r, 200)); } };
const C = ['image', 'video-poster', 'video-poster-precharge', 'video-nue', 'video-apres-load', 'video-apres-load-fondu', 'poster-puis-source']; await t('image'); console.error(`sonde ${reseau} : ${Math.round(base)} ms ligne libre`);
for (let i = 0; i < +P; i++) for (const cas of hasard(C)) { const attente = await libre(); console.log(JSON.stringify({ reseau, cas, attente, ...(await t(cas)) })); }
console.error('chrome ' + b.version()); await b.close();
