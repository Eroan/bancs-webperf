// Banc fonctionnel : aucune durée mesurée. Un objet par moteur dans brut/<série>.json.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { chromium, firefox, webkit } from 'playwright';
const lire = (n) => fs.readFileSync(new URL(`./pages/${n}`, import.meta.url), 'utf8');
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const page = `<!doctype html><html lang="fr"><meta charset="utf-8"><title>Titre de l'article</title>
<link rel="canonical" href="https://exemple.com/article/"><main><h1>Article</h1>${lire('partage.html')}</main>
<script type="module" src="/partage.js"></script></html>`;
const cadre = (allow) => `<!doctype html><title>hôte</title><iframe id="c" src="https://tiers.test/" ${allow}></iframe>`;
const appel = `const appel = () => !navigator.share ? 'absent' : Promise.race([navigator.share({ url: location.href }).then(() => 'accepté', (e) => e.name), new Promise((f) => setTimeout(f, 3000, 'aucune réponse'))]);`;
const direct = `<!doctype html><title>x</title><h1>x</h1><script>${appel} window.fin = appel();</script>`;
// 8 s d'attente entre le clic et le partage : l'activation transitoire a expiré.
const tardif = `<!doctype html><title>x</title><h1>x</h1><script>${appel} window.fin = new Promise((f) => document.querySelector('h1').addEventListener('click', () => setTimeout(async () => f(await appel()), 8000)));</script>`;
const attendre = (ms) => new Promise((r) => setTimeout(r, ms));
const serie = process.argv[2];

async function moteur([nom, type, options]) {
  const nav = await type.launch({ headless: true, ...options });
  const r = { moteur: nom, version: nav.version() };
  // origine : https par défaut (contexte sécurisé) ; init : doublure posée avant le script de la page.
  const ouvrir = async ({ init, origine = 'https://banc.test', js = true, chemin = '/' } = {}) => {
    const ctx = await nav.newContext({ javaScriptEnabled: js });
    await ctx.route('**/*', (x) => {
      const u = new URL(x.request().url());
      if (u.pathname === '/partage.js') return x.fulfill({ contentType: 'text/javascript', body: lire('partage.js') });
      if (u.pathname === '/cadre') return x.fulfill({ contentType: 'text/html', body: cadre('') });
      if (u.pathname === '/cadre-allow') return x.fulfill({ contentType: 'text/html', body: cadre('allow="web-share"') });
      if (u.pathname === '/sans-geste') return x.fulfill({ contentType: 'text/html', body: direct });
      if (u.pathname === '/geste') return x.fulfill({ contentType: 'text/html', body: tardif });
      if (u.pathname === '/ferme') return x.fulfill({ contentType: 'text/html', headers: { 'Permissions-Policy': 'web-share=()' }, body: page });
      return x.fulfill({ contentType: 'text/html', body: page });
    });
    if (init) await ctx.addInitScript(init);
    const p = await ctx.newPage();
    p.erreurs = []; p.on('pageerror', (e) => p.erreurs.push(e.message));
    await p.goto(origine + chemin);
    return p;
  };
  const etat = (p) => p.evaluate(() => ({
    natif: !document.querySelector('.partage-natif').hidden, copier: !document.querySelector('.partage-copier').hidden,
    champ: !document.querySelector('.partage-champ').hidden, message: document.querySelector('.partage-etat').textContent,
    selection: document.activeElement.tagName === 'INPUT' ? document.activeElement.value.slice(document.activeElement.selectionStart, document.activeElement.selectionEnd) : '',
  }));
  const doublure = (corps) => `navigator.canShare = () => true; window.recu = []; navigator.share = async (d) => { recu.push(d); ${corps} };`;

  let p = await ouvrir();
  r.sans_doublure = { ...(await p.evaluate(() => ({ share: 'share' in navigator, canShare: 'canShare' in navigator, securise: isSecureContext }))), ...(await etat(p)), erreurs: p.erreurs.length };
  // Appels lancés par un script de la page : evaluate() de Playwright accorde lui-même une activation (vu au premier passage).
  const perime = (async () => { const q = await ouvrir({ chemin: '/geste' }); await q.click('h1'); return q.evaluate(() => fin); })();
  const sansGeste = (async () => (await ouvrir({ chemin: '/sans-geste' })).evaluate(() => fin))();
  [r.sans_geste, r.geste_perime] = await Promise.all([sansGeste, perime]);
  await p.addScriptTag({ content: axe });
  r.axe = await p.evaluate(async () => (await axe.run('.partage')).violations.map((v) => v.id));

  for (const [cas, corps] of [['accepte', ''], ['annule', "throw new DOMException('x', 'AbortError')"], ['deja_ouvert', "throw new DOMException('x', 'InvalidStateError')"], ['refuse', "throw new DOMException('x', 'NotAllowedError')"]]) {
    p = await ouvrir({ init: doublure(corps) });
    await p.click('.partage-natif'); await attendre(150);
    r['partage_' + cas] = { ...(await etat(p)), recu: await p.evaluate(() => recu), erreurs: p.erreurs.length };
  }
  for (const [cas, corps] of [['acceptee', 'window.copie = t'], ['refusee', "throw new DOMException('x', 'NotAllowedError')"]]) {
    p = await ouvrir({ init: `Object.defineProperty(navigator, 'clipboard', { value: { writeText: async (t) => { ${corps} } } });` });
    await p.click('.partage-copier'); await attendre(150);
    r['copie_' + cas] = { ...(await etat(p)), copie: await p.evaluate(() => window.copie ?? ''), erreurs: p.erreurs.length };
  }
  p = await ouvrir({ origine: 'http://banc.test' });
  await p.click('.partage-copier'); await attendre(150);
  r.page_http = { ...(await p.evaluate(() => ({ securise: isSecureContext, presse_papiers: 'clipboard' in navigator }))), ...(await etat(p)), erreurs: p.erreurs.length };
  p = await ouvrir({ js: false });
  r.sans_javascript = { liens: await p.locator('.partage a:visible').count(), boutons: await p.locator('.partage button:visible').count() };
  for (const [cas, chemin] of [['iframe_sans_allow', '/cadre'], ['iframe_avec_allow', '/cadre-allow']]) {
    p = await ouvrir({ chemin });
    await attendre(300);
    r[cas] = await p.frames().find((f) => f.url().startsWith('https://tiers.test')).evaluate(() => !navigator.canShare ? 'absent' : navigator.canShare({ url: 'https://exemple.com/' }));
  }
  p = await ouvrir({ chemin: '/ferme' });
  r.en_tete_ferme = await p.evaluate(() => !navigator.canShare ? 'absent' : navigator.canShare({ url: 'https://exemple.com/' }));
  await nav.close();
  return r;
}
const moteurs = await Promise.all([['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]].map(moteur));
fs.writeFileSync(new URL(`./brut/${serie}.json`, import.meta.url), JSON.stringify({ moteurs }, null, 1));
