import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http'; import fs from 'node:fs';
let recus = [];
const s = http.createServer((q, r) => {
  if (q.method === 'POST') { let b = ''; q.on('data', (d) => b += d); q.on('end', () => { recus.push(Object.fromEntries(new URLSearchParams(b))); r.setHeader('content-type', 'text/html;charset=utf-8'); r.end('<!doctype html><title>ok</title>reçu'); }); return; }
  const f = '.' + new URL(q.url, 'http://x').pathname; if (!fs.existsSync(f) || f === './') { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', f.endsWith('.js') ? 'text/javascript' : 'text/html;charset=utf-8'); r.end(fs.readFileSync(f));
}).listen(0);
const U = `http://127.0.0.1:${s.address().port}`, R = {};
const actif = (p) => p.evaluate(() => document.activeElement.id || document.activeElement.textContent.trim());
const visibles = (p) => p.locator('fieldset:visible').count();
await Promise.all([chromium, firefox, webkit].map(async (m) => {
  const b = await m.launch((m === firefox && process.env.BANC_FIREFOX ? { executablePath: process.env.BANC_FIREFOX } : {})), o = R[m.name()] = { version: b.version() }, mine = () => recus;
  let c = await b.newContext({ javaScriptEnabled: false }), p = await c.newPage();
  await p.goto(U + '/page.html'); o.sansJs_etapes = await visibles(p);
  c = await b.newContext(); p = await c.newPage(); await p.goto(U + '/page.html'); o.depart = [await visibles(p), await p.title()];
  const axe = async () => { await p.addScriptTag({ path: 'node_modules/axe-core/axe.min.js' }); return p.evaluate(async () => (await axe.run()).violations.map((v) => v.id)); };
  o.axe = [await axe()];
  await p.getByRole('button', { name: 'Suivant' }).click(); o.vide = [await p.locator('fieldset:visible h2').textContent(), await actif(p)];
  await p.fill('#sujet', 'Refonte'); await p.check('#urgent'); await p.press('#sujet', 'Enter'); await p.waitForTimeout(100);
  o.entree = [await p.title(), await actif(p), new URL(p.url()).pathname]; o.axe.push(await axe());
  await p.fill('#nom', 'A'); await p.fill('#mail', 'a@exemple.test'); await p.fill('#siret', 'D-1');
  await p.goBack(); await p.waitForTimeout(100); o.retour = [await p.title(), await p.inputValue('#sujet'), new URL(p.url()).pathname];
  await p.getByRole('button', { name: 'Suivant' }).click(); await p.reload(); o.recharge = [await p.title(), await p.inputValue('#nom'), await p.isChecked('#urgent'), await p.inputValue('#siret')];
  await p.getByRole('button', { name: 'Suivant' }).click(); await p.reload(); o.recharge3 = await p.title(); o.axe.push(await axe());
  await p.fill('#message', m.name()); await p.getByRole('button', { name: 'Envoyer la demande' }).click(); await p.waitForURL('**/envoi');
  o.envoi = mine().find((x) => x.message === m.name()); o.memoire = await p.evaluate(() => sessionStorage.length);
  await p.goto(U + '/naif.html'); await p.fill('[name=sujet]', 'x'); await p.click('button'); await p.waitForTimeout(300); o.naif = [new URL(p.url()).pathname, await p.evaluate(() => document.activeElement.name || document.activeElement.tagName)];
  await b.close();
}));
// envoi sans JavaScript, à part
const b = await chromium.launch(), c = await b.newContext({ javaScriptEnabled: false }), p = await c.newPage(); await p.goto(U + '/page.html');
for (const [k, v] of [['#sujet', 's'], ['#nom', 'n'], ['#mail', 'm@exemple.test'], ['#message', 'sans-js']]) await p.fill(k, v);
await p.click('[type=submit]'); await p.waitForURL('**/envoi'); R.chromium.sansJs_envoi = recus.find((x) => x.message === 'sans-js'); await b.close(); s.close();
fs.writeFileSync('brut/serie.json', JSON.stringify(R, null, 1));
