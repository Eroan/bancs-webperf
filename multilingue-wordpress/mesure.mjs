// node mesure.mjs <origine> <extension> <étiquette=chemin>… : une ligne JSON par page (3 passages, contexte neuf)
import { chromium } from 'playwright';
const [O, EXT, ...PAGES] = process.argv.slice(2);
const nav = await chromium.launch({ executablePath: process.env.CHROME || undefined });
for (const x of PAGES) {
  const [nom, chemin] = x.split('=');
  // premier GET sans navigateur : en-têtes, langue et hreflang du HTML servi, requêtes SQL
  const h = await fetch(O + chemin, { redirect: 'manual', headers: { 'Accept-Language': 'fr-FR,fr;q=0.9' } }); const html = await h.text();
  const b = html.match(/<!-- banc sql=(\d+) ms=([\d.]+) -->/);
  const servi = { statut: h.status, vers: h.headers.get('location'), cookies: h.headers.getSetCookie().map(c => c.split('=')[0]), cache: h.headers.get('cache-control'), lang: (html.match(/<html[^>]*lang="([^"]+)"/) || [])[1],
    hreflang: [...html.matchAll(/<link[^>]*hreflang="([^"]+)"/g)].map(m => m[1]), francais: /Notre agence|Article 1, paragraphe/.test(html), octets_bruts: html.length };
  const sql = [], ms = []; for (let i = 0; i < 5; i++) { const m = (await (await fetch(O + chemin)).text()).match(/<!-- banc sql=(\d+) ms=([\d.]+) -->/); if (m) { sql.push(+m[1]); ms.push(+m[2]); } }
  const med = a => a.sort((p, q) => p - q)[a.length >> 1];
  for (let i = 0; i < 3; i++) {
    const c = await nav.newContext({ viewport: { width: 412, height: 823 }, isMobile: true, hasTouch: true, locale: 'fr-FR' }); const p = await c.newPage(); const tiers = {};
    p.on('requestfinished', async r => { const u = new URL(r.url()); if (r.url().startsWith(O) || !u.protocol.startsWith('http')) return; const s = await r.sizes().catch(() => null); (tiers[u.host] ||= [0, 0]); tiers[u.host][0]++; tiers[u.host][1] += s ? s.responseBodySize : 0; });
    await p.goto(O + chemin, { waitUntil: 'load' }); await p.waitForTimeout(2500);
    const r = await p.evaluate(o => { const l = performance.getEntriesByType('resource').filter(e => e.name.startsWith(o)).map(e => ({ u: new URL(e.name).pathname, o: e.encodedBodySize })); const s = a => a.reduce((x, e) => x + e.o, 0);
      const css = l.filter(e => e.u.endsWith('.css')), js = l.filter(e => e.u.endsWith('.js')), img = l.filter(e => /\.(png|svg|webp|gif)$/.test(e.u));
      return { url: location.href, html: performance.getEntriesByType('navigation')[0].encodedBodySize, css: css.length, css_o: s(css), js: js.length, js_o: s(js), jquery: js.some(e => /\/jquery(\.min)?\.js$/.test(e.u)), img: img.length, img_o: s(img), dom: document.querySelectorAll('*').length, lang_fin: document.documentElement.lang, texte: (document.querySelector('.entry-content')?.innerText || '').slice(0, 80), cookies_js: document.cookie.split('; ').filter(Boolean).map(c => c.split('=')[0]), fichiers: [...css, ...js].map(e => e.u + ' ' + e.o) }; }, O);
    await c.close(); console.log(JSON.stringify({ ext: EXT, page: nom, passage: i + 1, chrome: nav.version(), sql: med(sql), ms: med(ms), servi, tiers, ...r }).replaceAll(O, 'http://banc'));
  }
}
await nav.close();
