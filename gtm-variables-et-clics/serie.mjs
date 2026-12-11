// Partie B : coût de démarrage et coût du clic, processeur bridé, Chrome en fenêtre.
// Usage : node serie.mjs <taux> [passages=10] [variantes séparées par des virgules] → <SORTIE>/serie.json
import fs from 'node:fs';
import { chromium } from 'playwright';
import { VARIANTES, ATTENDU_PAR_CLIC, gtmJs, page } from './conteneurs.mjs';

const TAUX = Number(process.argv[2]);
const PASSAGES = Number(process.argv[3] || 10);
const NOMS = process.argv[4] ? process.argv[4].split(',') : Object.keys(VARIANTES);
const SORTIE = process.env.SORTIE || 'brut';
if (!TAUX) throw new Error('taux de bridage manquant');

const SONDE = () => {   // posée avant tout script de la page
  window.__et = []; window.__loaf = [];
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (e.interactionId) window.__et.push({ name: e.name, id: e.interactionId,
    start: e.startTime, ps: e.processingStart, pe: e.processingEnd, duration: e.duration }); })
    .observe({ type: 'event', durationThreshold: 16, buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__loaf.push({ start: e.startTime, duration: e.duration,
    blocking: e.blockingDuration, scripts: e.scripts.map(s => ({ src: s.sourceURL, inv: s.invoker, duration: s.duration })) }); })
    .observe({ type: 'long-animation-frame', buffered: true });
};

const browser = await chromium.launch({ channel: 'chrome', headless: process.env.FENETRE !== '1' });   // sans fenêtre par défaut : une fenêtre prend le premier plan sur le poste (FENETRE=1 pour la rétablir)
const version = browser.version();
console.log('Chrome', version, '×' + TAUX);
const corps = Object.fromEntries(NOMS.map(n => [n, VARIANTES[n] === null ? null : gtmJs(VARIANTES[n])]));
const res = [];
for (let n = 0; n < PASSAGES; n++) {
  const ordre = NOMS.map((_, i) => NOMS[(i + n) % NOMS.length]);   // départ décalé à chaque passage
  for (const v of ordre) {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } });
    const p = await ctx.newPage();
    try {
    await p.addInitScript(SONDE);
    const bloque = [];
    await p.route('**/*', r => {
      const u = new URL(r.request().url());
      if (u.host !== 'banc.test') { bloque.push(u.host); return r.abort(); }
      if (u.pathname === '/gtm.js') return r.fulfill({ contentType: 'text/javascript', body: corps[v] });
      return r.fulfill({ contentType: 'text/html', body: page({ gtm: corps[v] !== null }) });
    });
    const cdp = await ctx.newCDPSession(p);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: TAUX });
    await cdp.send('Performance.enable');
    await p.goto('http://banc.test/', { waitUntil: 'load' });
    await p.waitForTimeout(3000);
    const m = Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(x => [x.name, x.value]));
    const charge = await p.evaluate(() => ({
      gtm: !!window.google_tag_manager, evts: window.dataLayer.map(e => e.event).filter(Boolean),
      loafGtm: window.__loaf.flatMap(f => f.scripts).filter(s => /\/gtm\.js/.test(s.src)).reduce((a, s) => a + s.duration, 0),
      loafMaxBlocking: Math.max(0, ...window.__loaf.map(f => f.blocking)), n0: { ...(window.__n || {}) } }));
    const boite = async sel => { const b = await p.locator(sel).boundingBox(); return [b.x + b.width / 2, b.y + b.height / 2]; };
    const [ax, ay] = await boite('#action'); const [tx, ty] = await boite('#temoin');
    const gestes = [];
    for (let k = 0; k < 3; k++) { const avant = await p.evaluate(() => window.__et.length); await p.mouse.click(ax, ay); await p.waitForTimeout(700); gestes.push({ cible: 'action', avant }); }
    { const avant = await p.evaluate(() => window.__et.length); await p.mouse.click(tx, ty); await p.waitForTimeout(700); gestes.push({ cible: 'temoin', avant }); }
    const fin = await p.evaluate(() => ({ et: window.__et, n1: { ...(window.__n || {}) }, etat: document.getElementById('etat').textContent }));
    // Pour chaque geste : entrée `click` de la première interaction reçue après lui.
    const clics = gestes.map((g, i) => {
      const fenetre = fin.et.slice(g.avant, i + 1 < gestes.length ? gestes[i + 1].avant : undefined);
      const id = fenetre.find(e => e.id)?.id;
      const e = fenetre.find(x => x.id === id && x.name === 'click');
      if (!e) return { cible: g.cible, absent: true };
      return { cible: g.cible, duree: e.duration, delai: e.ps - e.start, traitement: e.pe - e.ps, presentation: e.start + e.duration - e.pe,
        dureeMaxInteraction: Math.max(...fenetre.filter(x => x.id === id).map(x => x.duration)) };
    });
    const rejets = [];
    const tem = clics[3];
    // Témoin : son traitement = 50 ms (horloge murale) + les écouteurs de clic de la page et de GTM, mesurés sur les clics « action ».
    // Encadrement : au moins les 50 ms de la boucle, au plus 50 ms + le plus long traitement des clics « action » + 6 ms.
    const maxAction = Math.max(0, ...clics.slice(0, 3).filter(c => !c.absent).map(c => c.traitement));
    const ecartTemoin = tem && !tem.absent ? tem.traitement - maxAction : NaN;
    if (!(tem && !tem.absent && tem.traitement >= 50 && tem.traitement <= 50 + maxAction + 6)) rejets.push(`témoin hors plage (traitement ${tem && tem.traitement}, plus long clic action ${maxAction})`);
    if (clics.slice(0, 3).some(c => c.absent)) rejets.push('clic sans entrée Event Timing');
    if (fin.etat !== 't') rejets.push(`état ${fin.etat}`);
    if (corps[v] !== null && !charge.gtm) rejets.push('gtm.js non exécuté');
    const att = ATTENDU_PAR_CLIC[v];
    if (att) { const d = (fin.n1[att[0]] || 0) - (charge.n0[att[0]] || 0); if (d !== 4 * att[1]) rejets.push(`variable ${att[0]} exécutée ${d} fois pour 4 clics (attendu ${4 * att[1]})`); }
    const ligne = { passage: n + 1, variante: v, ScriptDuration: m.ScriptDuration * 1000, TaskDuration: m.TaskDuration * 1000,
      loafGtm: charge.loafGtm, loafMaxBlocking: charge.loafMaxBlocking, evenements: charge.evts, clics,
      executionsVariable: fin.n1, hotes_bloques: [...new Set(bloque)], rejets, ecartTemoin };
    res.push(ligne);
    console.log(`${n + 1} ${v.padEnd(17)} script ${ligne.ScriptDuration.toFixed(0)} ms  gtm(LoAF) ${charge.loafGtm.toFixed(0)}  clics ${clics.slice(0, 3).map(c => c.absent ? '–' : `${c.duree}/${c.traitement.toFixed(0)}`).join(' ')}  témoin ${tem && tem.traitement?.toFixed(0)}${rejets.length ? '  REJET : ' + rejets.join(' ; ') : ''}`);
    } catch (err) {   // passage consigné comme rejeté, jamais remplacé en silence
      const url = p.url();
      res.push({ passage: n + 1, variante: v, rejets: [`exception : ${String(err.message).split('\n')[0]} (url ${url})`], clics: [], hotes_bloques: [] });
      console.log(`${n + 1} ${v.padEnd(17)} REJET : exception (url ${url}) ${String(err.message).split('\n')[0]}`);
    }
    await ctx.close();
  }
}
await browser.close();
fs.writeFileSync(`${SORTIE}/serie.json`, JSON.stringify({ chrome: version, taux: TAUX, passages: PASSAGES, date: new Date().toISOString(), res }, null, 1));
