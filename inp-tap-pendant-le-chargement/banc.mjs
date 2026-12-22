import { demarrer } from './serveur.mjs';
import { spawn } from 'node:child_process';
import { readFileSync, writeFileSync, rmSync } from 'node:fs';
import os from 'node:os';
import puppeteer from 'puppeteer-core';
const P = process.env.PASSAGES || '3', { s, url } = await demarrer();
// Variante de l'instrument : même script, tap envoyé par Input.synthesizeTapGesture.
const src = readFileSync('tap.mjs', 'utf8'), geste = 'await page.touchscreen.tap(cible.x, cible.y);';
if (!src.includes(geste)) throw new Error('geste introuvable dans tap.mjs');
writeFileSync('.tap-synth.mjs', src.replace(geste, "const c2 = await page.createCDPSession(); await c2.send('Input.synthesizeTapGesture', { x: cible.x, y: cible.y, duration: 60, tapCount: 1, gestureSourceType: 'touch' });"));
const lancer = (script, v, T, n = P) => new Promise((ok, ko) => {
  let sortie = ''; const e = spawn('node', [script, `${url}?v=${v}`, '#cible summary', T, n], { env: { ...process.env, CPU: '8', SUITE: '1500' }, stdio: ['ignore', 'pipe', 'inherit'] });
  e.stdout.on('data', (d) => { sortie += d; }); e.on('exit', (c) => (c ? ko(new Error(`${script} ${v} : code ${c}`)) : ok(sortie.trim().split('\n').map((l) => JSON.parse(l)))));
});
const r = { date: new Date().toISOString(), charge: { debut: os.loadavg()[0] }, mesures: {} };
for (const [nom, ...a] of [['boucle', 'tap.mjs', 'boucle', '1100,3000', '5'], ['boucleGesteSynthetise', '.tap-synth.mjs', 'boucle', '1100'], ['defaut', 'tap.mjs', 'defaut', '1020'], ['observateurCoupe', 'tap.mjs', 'observateurCoupe', '1020'], ['differe', 'tap.mjs', 'differe', '1020']]) r.mesures[nom] = await lancer(...a);
const b = await puppeteer.launch({ channel: 'chrome', headless: true }); r.chrome = await b.version(); r.survol = {};
for (const v of ['defaut', 'differe']) {
  const p = await b.newPage(); await p.goto(`${url}?v=${v}`); await new Promise((o) => setTimeout(o, 1500));
  const n = () => p.evaluate(() => ({ creees: document.querySelectorAll('.protip-container').length, visibles: document.querySelectorAll('.protip-container.protip-show').length }));
  const avant = await n(); await p.hover('.protip'); await new Promise((o) => setTimeout(o, 600)); r.survol[v] = { avant, apres: await n() }; await p.close();
}
await b.close(); s.close(); rmSync('.tap-synth.mjs'); r.charge.fin = os.loadavg()[0];
const nom = `brut/${process.env.NOM || 'essai'}-${r.date.slice(0, 16).replace(/[:T]/g, '-')}.json`; writeFileSync(nom, JSON.stringify(r, null, 1)); console.log(nom);
