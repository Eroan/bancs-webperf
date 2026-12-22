import { chromium, firefox, webkit } from 'playwright';
import http from 'node:http'; import fs from 'node:fs';
let erreur = false, appels = 0;
const items = (n, infini) => Array.from({ length: 12 }, (_, i) => (n - 1) * 12 + i + 1).map((i) => `<li style="height:120px"><a href="/fiche?i=${i}">Article ${i}</a></li>`).join('');
const s = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x'), n = Number(u.searchParams.get('page') || 1);
  if (u.pathname.endsWith('.js')) { r.setHeader('content-type', 'text/javascript'); return r.end(fs.readFileSync('charger-plus.js')); }
  r.setHeader('content-type', 'text/html;charset=utf-8');
  if (u.pathname === '/fiche') return r.end('<!doctype html><title>Fiche</title><h1>Fiche</h1>');
  if (u.searchParams.has('page') && q.headers['sec-fetch-dest'] !== 'document') { appels++; if (erreur) { r.statusCode = 500; return r.end('erreur'); } }
  const tete = `<!doctype html><html lang="fr"><title>Liste page ${n}</title><main>`;
  if (u.pathname === '/infini') return r.end(`${tete}<ul data-liste>${items(n)}</ul><div id="s"></div></main><footer>Mentions légales</footer><script>let n=1;new IntersectionObserver(async(e)=>{if(!e[0].isIntersecting)return;const t=await(await fetch('/infini?page='+(++n))).text();document.querySelector('ul').append(...new DOMParser().parseFromString(t,'text/html').querySelectorAll('li'));},{rootMargin:'600px'}).observe(document.querySelector('#s'))</script>`);
  setTimeout(() => r.end(`${tete}${n > 1 ? `<a href="?page=${n - 1}">Page précédente</a>` : ''}<ul data-liste>${items(n)}</ul>${n < 5 ? `<a href="?page=${n + 1}" data-suite>Charger plus</a>` : ''}<p role="status" data-etat></p></main><footer>Mentions légales</footer><script src="/charger-plus.js" defer></script>`), u.searchParams.has('page') ? 60 : 0);
}).listen(0);
const U = `http://127.0.0.1:${s.address().port}`, R = {};
const nb = (p) => p.locator('li').count(), foyer = (p) => p.evaluate(() => document.activeElement.textContent.slice(0, 30)), chemin = (p) => p.url().replace(U, '');
const pied = (p) => p.evaluate(() => { const f = document.querySelector('footer').getBoundingClientRect(); return f.top < innerHeight; });
for (const m of [chromium, firefox, webkit]) {
  const b = await m.launch(m === chromium ? { ignoreDefaultArgs: ['--disable-back-forward-cache'] } : (m === firefox && process.env.BANC_FIREFOX ? { executablePath: process.env.BANC_FIREFOX } : {})), o = R[m.name()] = { version: b.version() };
  let c = await b.newContext({ javaScriptEnabled: false }), p = await c.newPage(); await p.goto(U + '/'); await p.click('[data-suite]'); await p.waitForURL('**page=2'); o.sansJs = [chemin(p), await nb(p)];
  c = await b.newContext(); p = await c.newPage(); await p.goto(U + '/');
  await p.keyboard.press('End'); await p.waitForTimeout(400); o.pied_charger_plus = await pied(p);
  appels = 0; await p.locator('[data-suite]').dblclick(); await p.waitForFunction(() => document.querySelectorAll('li').length > 12); await p.waitForTimeout(200);
  o.clic = [await nb(p), await foyer(p), chemin(p), await p.textContent('[data-etat]')]; o.double_clic_appels = appels;
  await p.click('[data-suite]'); await p.waitForFunction(() => document.querySelectorAll('li').length === 36); const y = await p.evaluate(() => { scrollTo(0, 2500); return scrollY; });
  await p.waitForTimeout(200); await p.evaluate(() => { addEventListener('pageshow', (e) => { window.__bf = e.persisted; }); });
  await p.evaluate(() => document.querySelectorAll('li a')[25].click()); await p.waitForURL('**/fiche*'); await p.goBack(); await p.waitForTimeout(400);
  o.retour = { cache_arriere: await p.evaluate(() => window.__bf === true), elements: await nb(p), position_retrouvee: Math.abs(await p.evaluate(() => scrollY) - y) < 5, premier: await p.locator('li').first().textContent() };
  await p.goto(U + '/?page=3'); o.recharge = [await nb(p), await p.locator('main > a').first().textContent()];
  await p.goto(U + '/?page=4'); await p.click('[data-suite]'); await p.waitForFunction(() => document.querySelectorAll('li').length === 24); o.derniere = [await p.locator('[data-suite]').count(), await foyer(p)];
  await p.goto(U + '/'); erreur = true; await p.click('[data-suite]'); await p.waitForURL('**page=2'); await p.waitForTimeout(200); o.erreur500 = [chemin(p), await nb(p)]; erreur = false;
  await p.goto(U + '/infini'); for (let i = 0; i < 10; i++) { await p.keyboard.press('End'); await p.waitForTimeout(150); } o.infini = { pied_atteint: await pied(p), elements: await nb(p) };
  await b.close();
}
// retour arrière avec le cache arrière, dans le Chromium complet
{ const b = await chromium.launch({ channel: 'chromium', ignoreDefaultArgs: ['--disable-back-forward-cache'] }), p = await b.newPage(); await p.goto(U + '/');
  for (const n of [24, 36]) { await p.click('[data-suite]'); await p.waitForFunction((k) => document.querySelectorAll('li').length === k, n); }
  await p.evaluate(() => { scrollTo(0, 2500); addEventListener('pageshow', (e) => { window.__bf = e.persisted; }); }); await p.waitForTimeout(300);
  await p.evaluate(() => document.querySelectorAll('li a')[5].click()); await p.waitForURL('**/fiche*'); await p.waitForTimeout(300);
  await p.evaluate(() => history.back()).catch(() => {}); await p.waitForTimeout(1500);
  R.chromium.retour_cache_arriere = await Promise.race([p.evaluate(() => ({ cache_arriere: window.__bf === true, elements: document.querySelectorAll('li').length, position: scrollY })), new Promise((r) => setTimeout(() => r('page injoignable par le pilote'), 5000))]); await b.close(); }
s.close(); fs.writeFileSync('brut/serie.json', JSON.stringify(R, null, 1));
