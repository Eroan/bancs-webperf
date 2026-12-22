// Contrôle de deux extraits publiés : la liste des arrêts hors écran, et le lien d'évitement sorti de l'écran par le haut.
import fs from 'node:fs';
import { chromium } from 'playwright';
const LISTE = `[...document.querySelectorAll('a[href], button, input, select, textarea, [tabindex]')].filter((e) => {
  const b = e.getBoundingClientRect();
  return e.tabIndex >= 0 && !e.disabled && e.checkVisibility({ visibilityProperty: true }) && !e.closest('[inert]')
    && (b.right <= 0 || b.left >= innerWidth || b.width === 0);
}).map((e) => e.id)`;
const nav = await chromium.launch({ channel: 'chrome', headless: true }); const p = await nav.newPage(); const r = {};
await p.route('http://banc.test/**', (x) => x.fulfill({ contentType: 'text/html', body: fs.readFileSync(new URL(`./pages/tiroir.html`, import.meta.url), 'utf8') }));
for (const v of ['transform', 'aria-hidden', 'visibility', 'inert']) { await p.goto(`http://banc.test/tiroir?v=${v}`); r[v] = await p.evaluate(LISTE); }
await p.setContent(`<style>.evitement { position: absolute; left: 8px; top: -100px; padding: 12px 16px; background: #fff; color: #06438a; z-index: 1000; }
.evitement:focus { top: 8px; }</style><a class="evitement" id="ev" href="#contenu">Aller au contenu</a><header><a href="/1" id="n1">Un</a></header><main id="contenu" tabindex="-1"><a href="/2" id="m1">Deux</a></main>`);
r.evitement_liste = await p.evaluate(LISTE); await p.keyboard.press('Tab');
r.evitement = await p.evaluate(() => [document.activeElement.id, document.activeElement.getBoundingClientRect().top]);
console.log(JSON.stringify(r, null, 1)); await nav.close();
