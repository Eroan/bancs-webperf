// navigateur.mjs <port> <passages> : chargement de la fiche, puis choix de la taille et de la couleur, processeur ralenti quatre fois
import { chromium } from 'playwright'; import { appendFileSync, writeFileSync } from 'node:fs';
const [, , port, P] = process.argv; const b = await chromium.launch({ channel: 'chrome', headless: true }); const S = 'brut/navigateur.jsonl'; writeFileSync(S, '');
const un = async (n, mode) => {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, extraHTTPHeaders: { 'X-Mode': mode, 'X-Banc': '1' } }); const p = await c.newPage(); const cdp = await c.newCDPSession(p); await cdp.send('Performance.enable', { timeDomain: 'threadTicks' }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  const M = async () => Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map((m) => [m.name, m.value])); const a = await M(); await p.goto(`http://localhost:${port}/?product=produit-${n}`, { waitUntil: 'load' }); await p.waitForTimeout(800); const z = await M();
  const r = await p.evaluate(async () => { const f = document.querySelector('.variations_form'), s = f.querySelectorAll('.variations select'); let trouve = 0; window.jQuery(f).on('found_variation', () => { trouve = performance.now(); });
    const choisir = (e, v) => { e.value = v; const t = performance.now(); e.dispatchEvent(new Event('change', { bubbles: true })); return [t, performance.now() - t]; };
    const [, taille] = choisir(s[0], 'T36'); await new Promise((o) => setTimeout(o, 700)); trouve = 0; const [t, couleur] = choisir(s[1], 'Couleur 1'); for (let i = 0; i < 100 && !trouve; i++) await new Promise((o) => setTimeout(o, 20)); await new Promise((o) => setTimeout(o, 300));
    return { taille: +taille.toFixed(1), couleur: +couleur.toFixed(1), trouve: trouve ? Math.round(trouve - t) : null, bouton: !document.querySelector('.single_add_to_cart_button').classList.contains('disabled'), options: s[1].options.length }; });
  await c.close(); return { n, mode, taches: +((z.TaskDuration - a.TaskDuration) * 1000).toFixed(1), script: +((z.ScriptDuration - a.ScriptDuration) * 1000).toFixed(1), ...r }; };
const cas = [10, 30, 100, 300].flatMap((n) => ['page', 'appel'].map((m) => [n, m])); await un(10, 'page');
for (let i = 0; i < +P; i++) for (const [n, m] of cas.toSorted(() => Math.random() - .5)) appendFileSync(S, JSON.stringify(await un(n, m)) + '\n');
console.log('chrome ' + b.version()); await b.close();
