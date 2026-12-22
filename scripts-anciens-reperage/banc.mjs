// Repérage des scripts anciens : adresses à trouver, adresses voisines à laisser, variables globales ; puis comportement du vrai analytics.js.
import fs from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';
const lu = fs.readFileSync(new URL('./reperer.js', import.meta.url), 'utf8');
const code = lu.replace('return lignes.length', 'return lignes').replace(/^\/\/.*\n/, '').trim().replace(/;$/, '');
const A = 'https://site.test/a/';
const oui = ['https://cdn.polyfill.io/v3/polyfill.min.js', 'https://polyfill.io/v3/polyfill.js?features=x', 'https://cdn.bootcdn.net/ajax/libs/jquery/3.7/jquery.min.js', 'https://cdn.staticfile.org/a.js', 'https://s7.addthis.com/js/300/addthis_widget.js#pubid=x', 'https://www.googleoptimize.com/optimize.js?id=x', 'https://www.google-analytics.com/analytics.js', 'https://ssl.google-analytics.com/ga.js', 'https://apis.google.com/js/plusone.js', 'https://connect.facebook.net/fr_FR/sdk/xfbml.customerchat.js', 'https://ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js',
  ...['html5.js', 'html5.min.js', 'html5shiv.min.js?ver=3.7.3', 'html5shiv-printshiv.js', 'respond.min.js', 'picturefill.min.js', 'fastclick.js', 'webfontloader.js', 'focus-visible.min.js', 'intersection-observer.js', 'ofi.min.js', 'smoothscroll.min.js', 'modernizr-custom.js', 'modernizr.custom.123.js', 'lazysizes.min.js', 'es6-promise.auto.min.js'].map((f) => A + f)];
const non = ['https://www.googletagmanager.com/gtag/js?id=G-1', 'https://cdnjs.cloudflare.com/polyfill/v3/polyfill.min.js', 'https://notpolyfill.io/x.js', 'https://apis.google.com/js/platform.js', ...['analytics.js', 'responder.js', 'html5-player.js', 'webfonts-page.js', 'profil.js', 'modernize.js', 'responsive.js'].map((f) => A + f)];
const page = async (nav, scripts, inline = '') => {
  const c = await nav.newContext();
  await c.route('**/*', (r) => (r.request().resourceType() === 'document' ? r.fulfill({ contentType: 'text/html', body: `<title>x</title>${inline}${scripts.map((s) => `<script src="${s}"></script>`).join('')}` }) : r.fulfill({ contentType: 'text/javascript', body: '' })));
  const p = await c.newPage(); await p.goto('https://site.test/');
  return (await p.evaluate(code)).map((l) => l.trouvé);
};
const moteurs = await Promise.all([['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]].map(async ([moteur, type, o]) => {
  const nav = await type.launch(o); const vus = new Set(await page(nav, oui));
  const r = { moteur, version: nav.version(), a_trouver: oui.length, manques: oui.filter((u) => !vus.has(u)), voisins: non.length, faux_positifs: await page(nav, non),
    globales: await page(nav, [], '<script>window.Modernizr={};window.FastClick=function(){};window.ga=function(){};ga.loaded=true;window.html5={elements:"a"}</script>'), ga_sans_script: await page(nav, [], '<script>window.ga=function(){}</script><p id="html5">') };
  if (moteur === 'chrome') { // vrai fichier servi par Google, identifiant fictif, requêtes de mesure relevées puis coupées
    const c = await nav.newContext(); const demandes = [];
    await c.route('**/*', (q) => { const u = q.request().url();
      if (u.startsWith('https://site.test/')) return q.fulfill({ contentType: 'text/html', body: `<title>x</title><script>window.ga=window.ga||function(){(ga.q=ga.q||[]).push(arguments)};ga('create','UA-00000-0','auto');ga('send','pageview')</script><script async src="https://www.google-analytics.com/analytics.js"></script>` });
      demandes.push(`${q.request().method()} ${u.split('?')[0]}`); return u.endsWith('/analytics.js') ? q.continue() : q.abort(); });
    const p = await c.newPage(); await p.goto('https://site.test/'); await p.waitForTimeout(2500);
    r.analytics_js = { demandes, cookies: (await c.cookies()).map((k) => k.name).sort() };
  }
  await nav.close(); return r;
}));
fs.writeFileSync(new URL(`./brut/${process.argv[2]}.json`, import.meta.url), JSON.stringify({ moteurs }, null, 1));
