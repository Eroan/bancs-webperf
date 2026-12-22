import { chromium } from 'playwright';
import { gzipSync } from 'node:zlib';
import { writeFileSync } from 'node:fs';
const [,, base, theme, sortie] = process.argv;
const gz = b => gzipSync(b, { level: 6 }).length;
const res = [];
for (const chemin of ['page-du-banc', 'article-du-banc']) for (let passage = 1; passage <= 2; passage++) {
  const nav = await chromium.launch({ channel: 'chrome' }); const ctx = await nav.newContext({ viewport: { width: 412, height: 823 } });
  const page = await ctx.newPage(); const attente = [];
  page.on('response', r => attente.push((async () => {
    let corps = Buffer.alloc(0); try { corps = await r.body(); } catch {}
    const u = new URL(r.url());
    return { type: r.request().resourceType(), chemin: u.pathname, hote: u.host === new URL(base).host ? 'site' : u.host, code: r.status(), brut: corps.length, gz: gz(corps) };
  })()));
  const rep = await page.goto(`${base}/${chemin}/`, { waitUntil: 'load' }); await page.waitForTimeout(2000);
  const dom = await page.evaluate(() => {
    const prof = e => 1 + Math.max(0, ...[...e.children].map(prof));
    const o = s => [...document.querySelectorAll(s)].reduce((n, e) => n + new Blob([e.textContent]).size, 0);
    return { elements: document.querySelectorAll('*').length, corps: document.body.querySelectorAll('*').length, profondeur: prof(document.documentElement),
      styleEnLigne: o('style'), scriptEnLigne: o('script:not([src])'), jquery: !!window.jQuery, temoin: document.body.innerText.includes('Contenu du banc'),
      menu: document.querySelectorAll('header nav a, header .menu a, .site-header a').length };
  });
  const requetes = await Promise.all(attente);
  res.push({ theme, chemin, passage, code: rep.status(), ...dom, requetes }); await nav.close();
}
writeFileSync(sortie, JSON.stringify(res, null, 1));
