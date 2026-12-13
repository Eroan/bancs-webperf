// Banc : lit navigator.webdriver, l'agent utilisateur et la taille de fenêtre dans un Chrome sans fenêtre, selon
// l'outil qui le lance. Aucune page distante : about:blank, puis une évaluation.
import { launch } from 'chrome-launcher';
import { chromium } from 'playwright';
import { writeFileSync, readFileSync } from 'node:fs';
const EXPR = 'JSON.stringify({ webdriver: navigator.webdriver, agent: navigator.userAgent, fenetre: [outerWidth, outerHeight], visibilite: document.visibilityState })';
const mesures = [];
for (const [cas, drapeaux] of [['chrome-launcher, --headless=new', ['--headless=new']], ['chrome-launcher, --headless=new --disable-blink-features=AutomationControlled', ['--headless=new', '--disable-blink-features=AutomationControlled']]]) {
  const chrome = await launch({ chromeFlags: drapeaux });
  const cible = await (await fetch(`http://127.0.0.1:${chrome.port}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(cible.webSocketDebuggerUrl);
  await new Promise((ok) => { ws.onopen = ok; });
  const r = await new Promise((ok) => { ws.onmessage = (e) => { const d = JSON.parse(e.data); if (d.id === 1) ok(d.result); }; ws.send(JSON.stringify({ id: 1, method: 'Runtime.evaluate', params: { expression: EXPR, returnByValue: true } })); });
  mesures.push({ cas, ...JSON.parse(r.result.value) });
  ws.close(); await chrome.kill();
}
for (const [cas, options] of [['Playwright, Chrome installé, sans fenêtre', { channel: 'chrome', headless: true }]]) {
  const navigateur = await chromium.launch(options);
  const page = await navigateur.newPage();
  mesures.push({ cas, ...JSON.parse(await page.evaluate(EXPR)) });
  await navigateur.close();
}
const v = (p) => JSON.parse(readFileSync(new URL(`./node_modules/${p}/package.json`, import.meta.url))).version;
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify({ date: new Date().toISOString(), chromeLauncher: v('chrome-launcher'), playwright: v('playwright'), mesures }, null, 1));
for (const m of mesures) console.log(m.cas, '|', m.webdriver, '|', m.agent.match(/(Headless)?Chrome\/[\d.]+/)[0], '|', m.fenetre.join('x'));
