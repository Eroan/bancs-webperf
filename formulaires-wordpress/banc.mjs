// node banc.mjs <origine> <extension> poids|envoi <cas> : une ligne JSON sur la sortie
import { chromium } from 'playwright';
const [O, EXT, MODE, CAS = 'normal'] = process.argv.slice(2);
const pause = ms => new Promise(r => setTimeout(r, ms));
const nav = await chromium.launch({ executablePath: process.env.CHROME || undefined });
const ctx = async (js = true) => nav.newContext({ viewport: { width: 412, height: 823 }, isMobile: true, hasTouch: true, javaScriptEnabled: js, locale: 'fr-FR' });
const ESPION = () => {
  const vus = window.__ev = []; const noter = (via, nom) => { if (!vus.some(e => e[0] === via && e[1] === nom)) vus.push([via, nom]); };
  const d = EventTarget.prototype.dispatchEvent;
  EventTarget.prototype.dispatchEvent = function (e) { if (e instanceof CustomEvent || !/^(input|change|click|submit|focus|blur|key|mouse|load|resize|scroll)/.test(e.type)) noter('DOM', e.type); return d.call(this, e); };
  const t = setInterval(() => { const q = window.jQuery; if (!q || q.__espion) return; q.__espion = 1; const f = q.event.trigger;
    q.event.trigger = function (e, ...r) { const n = (e && e.type) || e; if (!/^(input|change|click|submit|focus|blur|key|mouse|load|resize|scroll|ready|ajax)/.test(n)) noter('jQuery', String(n) + (e && e.namespace ? '.' + e.namespace : '')); return f.call(this, e, ...r); }; }, 5);
  setTimeout(() => clearInterval(t), 20000);
};
async function poids(chemin) {
  const c = await ctx(); const p = await c.newPage(); const tiers = [];
  p.on('request', r => { if (!r.url().startsWith(O) && r.url().startsWith('http')) tiers.push(new URL(r.url()).host); });
  const rep = await p.goto(O + chemin, { waitUntil: 'load' }); await pause(1500);
  const r = await p.evaluate(() => { const l = performance.getEntriesByType('resource').map(e => ({ u: new URL(e.name).pathname, i: e.initiatorType, o: e.encodedBodySize }));
    const css = l.filter(e => e.u.endsWith('.css')), js = l.filter(e => e.u.endsWith('.js')), s = a => a.reduce((x, e) => x + e.o, 0);
    return { html: performance.getEntriesByType('navigation')[0].encodedBodySize, css: css.length, css_o: s(css), js: js.length, js_o: s(js), jquery: js.some(e => /\/jquery(\.min)?\.js$/.test(e.u)), dom: document.querySelectorAll('*').length, formulaires: document.querySelectorAll('form').length, fichiers: [...css, ...js].map(e => e.u + ' ' + e.o) }; });
  const cookies = (await rep.headersArray()).filter(h => h.name.toLowerCase() === 'set-cookie').map(h => h.value.split('=')[0]);
  await c.close(); return { statut: rep.status(), cookies, tiers: [...new Set(tiers)], ...r };
}
async function envoi() {
  const c = await ctx(CAS !== 'sans-js'); const p = await c.newPage(); if (CAS !== 'sans-js') await p.addInitScript(ESPION);
  let rate = false; const reqs = []; p.on('response', async r => { const q = r.request(); if (q.method() !== 'POST') return; const l = { u: q.url().replace(O, '').replace(/[?].*/, '?…'), s: r.status() }; reqs.push(l); l.rep = (await r.text().catch(() => '')).replace(/<[^>]+>|\\[nt]/g, ' ').replace(/\s+/g, ' ').slice(0, 400); });
  await p.goto(O + '/contact/', { waitUntil: 'load' }); await pause(1500);
  const f = p.locator('form:not([role=search])').filter({ has: p.locator('textarea') }).first();
  if (!(await f.count())) { await c.close(); return { formulaire: false }; }
  for (const i of await f.locator('input:visible, textarea:visible').all()) {
    // champ piège hors écran, transparent ou écrêté : « visible » pour Playwright, pas pour un visiteur
    if (await i.evaluate(e => { if (/leave this field blank/i.test([...(e.labels || [])].map(l => l.textContent).join(' '))) return true; for (let n = e; n && n.tagName !== 'FORM'; n = n.parentElement) { const r = n.getBoundingClientRect(), s = getComputedStyle(n); if (r.right < 1 || r.bottom + scrollY < 1 || +s.opacity === 0 || n.getAttribute('aria-hidden') === 'true' || (s.overflow === 'hidden' && (r.width < 2 || r.height < 2))) return true; } return false; })) continue;
    const t = await i.evaluate(e => e.tagName === 'TEXTAREA' ? 'textarea' : e.type);
    if (t === 'email') await i.fill('essai@example.com'); else if (t === 'textarea') await i.fill('Message du banc ' + CAS + ' ' + Date.now()); else if (t === 'text') await i.fill('Essai Banc'); else if (t === 'tel') await i.fill('0123456789'); else if (t === 'checkbox') await i.check().catch(() => {});
  }
  await pause(CAS === 'jeton-perime' ? 10000 : 4000);
  if (CAS !== 'sans-js') await p.evaluate(() => { window.__ev.length = 0; }), await p.addScriptTag({ path: new URL('ecouteurs.js', import.meta.url).pathname });
  await f.locator('button[type=submit]:visible, input[type=submit]:visible, input.submit-wrap:visible, input[type=button]:visible, button:visible').last().click({ timeout: 5000 }).catch(() => { rate = true; });
  await pause(rate ? 0 : 6000);
  const texte = await p.evaluate(() => { const m = document.querySelector('main') || document.body; return m.innerText.replace(/\s+/g, ' ').slice(0, 700); }).catch(() => '');
  const ev = CAS === 'sans-js' ? [] : await p.evaluate(() => window.__ev).catch(() => []);
  const couche = CAS === 'sans-js' ? [] : await p.evaluate(() => window.dataLayer || []).catch(() => []);
  const url = p.url().replace(O, ''); await c.close();
  return { formulaire: true, ...(rate && { bouton: 'absent' }), requetes: reqs, evenements: ev, dataLayer: couche, texte, url };
}
const r = MODE === 'poids' ? { contact: await poids('/contact/'), temoin: await poids('/temoin/') } : await envoi();
console.log(JSON.stringify({ ext: EXT, mode: MODE, cas: CAS, chrome: nav.version(), ...r }).replaceAll(O, 'http://banc'));
await nav.close();
