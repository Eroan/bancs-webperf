// Élément actif du document quand le focus clavier entre dans un widget Turnstile. Clés de test publiées par Cloudflare, aucun clic, aucun défi résolu.
import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http';
import { writeFileSync } from 'node:fs';
const PASSAGES = +(process.env.PASSAGES || 3);
const CLES = { 'passe toujours, visible': '1x00000000000000000000AA', 'défi interactif forcé': '3x00000000000000000000FF' };
const srv = http.createServer((q, r) => { const u = new URL(q.url, 'http://x'); if (u.pathname === '/favicon.ico') { r.writeHead(204); return r.end(); }
  const temoin = u.searchParams.get('c') === 'temoin'; r.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
  r.end(`<!doctype html><title>banc-turnstile</title><form><input id="avant">${temoin ? '<iframe id="cadre" srcdoc="<button>dans le cadre</button>"></iframe>' : `<div id="hote" class="cf-turnstile" data-sitekey="${u.searchParams.get('c')}"></div><script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>`}<button id="apres" type="button">après</button></form>
<script>window.J=[];const d=()=>{const a=document.activeElement;return a?a.tagName+(a.id?'#'+a.id:'')+(a.parentElement&&a.parentElement.id?' dans #'+a.parentElement.id:''):'null'};addEventListener('blur',()=>{J.push(['blur immédiat',d()]);setTimeout(()=>J.push(['blur + 0 ms',d()]),0)});addEventListener('focusin',(e)=>J.push(['focusin',e.target.tagName+(e.target.id?'#'+e.target.id:'')]),true)</script>`); });
await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const O = `http://localhost:${srv.address().port}`;
const res = { date: new Date().toISOString(), passages: PASSAGES, moteurs: {}, mesures: [] };
for (const [m, l] of [['chrome', () => chromium.launch({ channel: 'chrome' })], ['firefox', () => firefox.launch()], ['webkit', () => webkit.launch()]].filter(([m]) => m === (process.env.MOTEUR || 'chrome'))) {
  const nav = await l(); res.moteurs[m] = nav.version();
  for (let p = 1; p <= PASSAGES; p++) for (const [nom, c] of [['témoin : cadre ordinaire', 'temoin'], ...Object.entries(CLES)]) {
    const ctx = await nav.newContext(), page = await ctx.newPage(); await page.goto(`${O}/?c=${c}`);
    const pret = c === 'temoin' ? true : await page.waitForFunction(() => document.querySelector('[name=cf-turnstile-response]'), null, { timeout: 15000 }).then(() => true, () => false); await page.waitForTimeout(c === 'temoin' ? 300 : 4000);
    await page.focus('#avant'); const suite = [];
    for (let i = 0; i < 4; i++) { await page.keyboard.press('Tab'); await page.waitForTimeout(150); suite.push(await page.evaluate(() => { const a = document.activeElement; return a ? a.tagName + (a.id ? '#' + a.id : '') + (a.parentElement && a.parentElement.closest('#hote') ? ' dans #hote' : '') : 'null'; })); }
    const l2 = await page.evaluate(() => ({ journal: J, cadres: document.querySelectorAll('iframe').length, enfants: [...(document.getElementById('hote')?.querySelectorAll('*') || [])].map((e) => e.tagName + (e.shadowRoot ? ' (racine ouverte)' : '')).join(', ') }));
    res.mesures.push({ moteur: m, passage: p, cas: nom, pret, cadresCDP: page.frames().length - 1, ...l2, suite }); await ctx.close(); }
  await nav.close(); }
srv.close(); writeFileSync(new URL(`./brut/${process.env.MOTEUR || 'chrome'}.json`, import.meta.url), JSON.stringify(res, null, 1)); console.log(`écrit : ${res.mesures.length} mesures`, res.moteurs); process.exit(0);
