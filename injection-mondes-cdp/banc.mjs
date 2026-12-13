// Banc : chaque cas ouvre un contexte neuf, pose (ou non) un script d'initialisation par une session CDP, charge la
// page et relit ce que la page elle-même a vu. La page note à son premier script en ligne ce qu'elle lit sur window.
import { chromium } from 'playwright';
import { createServer } from 'node:http';
import { writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const PAGE = `<!doctype html><html><head><meta charset="utf-8"><title>banc injection</title><script nonce="banc">
  window.__vuParLaPage = { variable: typeof window.__pose, compteur: window.__compteur ?? null };
  document.documentElement.dataset.premierScript = '1';
</script></head><body style="padding-top:0"><p id="p">texte</p><script nonce="banc">
  document.body.style.paddingTop = '50px';
  window.__paddingCalcule = getComputedStyle(document.body).getPropertyValue('padding-top');
</script></body></html>`;
const serveur = createServer((req, res) => {
  const tete = { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' };
  if (req.url.startsWith('/csp')) tete['Content-Security-Policy'] = "script-src 'nonce-banc'; style-src 'self'";
  res.writeHead(200, tete); res.end(PAGE);
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const O = `http://127.0.0.1:${serveur.address().port}`;
const POSE = 'window.__pose = 1;';
const BALISE = `const s = document.createElement('script'); s.textContent = 'window.__compteur = (window.__compteur || 0) + 1;'; document.documentElement.appendChild(s); s.remove();`;
// Attente de <html> par MutationObserver : le rappel passe au point de contrôle des microtâches, avant le premier script.
const INJECTE = `(function () { if (document.documentElement) { ${BALISE} return; }
  new MutationObserver((_, o) => { if (document.documentElement) { o.disconnect(); ${BALISE} } }).observe(document, { childList: true }); })();`;
// Même injection, attente par setTimeout : la tâche suivante arrive après les scripts du <head>.
const INJECTE_TARD = `(function attendre() { if (!document.documentElement) return setTimeout(attendre, 0); ${BALISE} })();`;
const PROTO = `Object.defineProperty(CSSStyleDeclaration.prototype, 'paddingTop', { set() {}, get() { return ''; }, configurable: true });`;
const FEUILLE = `(function attendre() { if (!document.documentElement) return setTimeout(attendre, 0);
  const st = document.createElement('style'); st.textContent = '#p{color:rgb(1,2,3)}'; document.documentElement.appendChild(st);
  const f = new CSSStyleSheet(); f.replaceSync('#p{outline:3px solid rgb(4,5,6)}'); document.adoptedStyleSheets = [f]; })();`;
// cas : [chemin, Page.enable envoyé ?, script d'initialisation, worldName, Page.setBypassCSP]
const CAS = {
  'temoin sans script': ['/', true, null, null, false],
  'variable posée, sans worldName': ['/', true, POSE, null, false],
  'variable posée, worldName': ['/', true, POSE, 'banc', false],
  'variable posée, sans worldName, sans Page.enable': ['/', false, POSE, null, false],
  'variable posée, worldName, sans Page.enable': ['/', false, POSE, 'banc', false],
  'script injecté depuis le monde isolé, attente par MutationObserver': ['/', true, INJECTE, 'banc', false],
  'script injecté depuis le monde isolé, attente par setTimeout': ['/', true, INJECTE_TARD, 'banc', false],
  'prototype redéfini dans le monde isolé': ['/', true, PROTO, 'banc', false],
  'prototype redéfini dans le monde principal': ['/', true, PROTO, null, false],
  'CSP stricte, script injecté': ['/csp', true, INJECTE, 'banc', false],
  'CSP stricte, script injecté, Page.setBypassCSP': ['/csp', true, INJECTE, 'banc', true],
  'CSP stricte, style injecté et feuille construite': ['/csp', true, FEUILLE, 'banc', false],
};
const navigateur = await chromium.launch({ channel: 'chrome', headless: true });
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', chrome: navigateur.version(), mesures: [] };
for (let passage = 1; passage <= PASSAGES; passage++) {
  for (const [cas, [chemin, activer, script, monde, contournerCsp]] of Object.entries(CAS)) {
    const contexte = await navigateur.newContext();
    const page = await contexte.newPage();
    const cdp = await contexte.newCDPSession(page);   // session à part : Page.enable n'y est envoyé que si le cas le demande
    if (activer) await cdp.send('Page.enable');
    if (contournerCsp) await cdp.send('Page.setBypassCSP', { enabled: true });
    if (script) await cdp.send('Page.addScriptToEvaluateOnNewDocument', { source: script, ...(monde ? { worldName: monde } : {}) });
    await page.goto(`${O}${chemin}`, { waitUntil: 'load' });
    await page.waitForTimeout(200);
    const r = await page.evaluate(() => ({
      variableVueParLaPage: window.__vuParLaPage.variable, compteurLuParLePremierScript: window.__vuParLaPage.compteur,
      compteurFinal: window.__compteur ?? null, paddingCalcule: window.__paddingCalcule,
      couleurDuStyleInjecte: getComputedStyle(document.getElementById('p')).color, contourDeLaFeuilleConstruite: getComputedStyle(document.getElementById('p')).outlineColor,
    }));
    resultats.mesures.push({ passage, cas, ...r });
    await contexte.close();
  }
}
await navigateur.close(); serveur.close();
writeFileSync(new URL(`./brut/serie-p${PASSAGES}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/serie-p${PASSAGES}.json ; Chrome ${resultats.chrome}`);
