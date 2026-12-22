// Poids et insertion des CMP sur des pages d'accueil .fr réelles, première visite, aucun clic.
// Usage : PUPPETEER=<dossier node_modules> node releve.mjs <top-1m.csv> <relevé .jsonl> <sites par CMP>
import { createRequire } from 'node:module'; import fs from 'node:fs';
const puppeteer = createRequire(process.env.PUPPETEER + '/')('puppeteer-core');
const [,, csv, releve, N] = process.argv;
const CMP = {
  'tarteaucitron': [/tarteaucitron/i, '#tarteaucitronRoot'], 'Didomi': [/privacy-center\.org|didomi/i, '#didomi-host'],
  'OneTrust': [/cookielaw\.org|onetrust|otSDKStub|otBannerSdk/i, '#onetrust-consent-sdk'], 'Axeptio': [/axept\.io/i, '#axeptio_overlay'],
  'Complianz': [/complianz|cmplz/i, '#cmplz-cookiebanner-container'], 'CookieYes': [/cookieyes|cookie-law-info/i, '.cky-consent-container, #cookie-law-info-bar'],
  'Cookiebot': [/cookiebot\.(com|eu)/i, '#CybotCookiebotDialog'], 'Usercentrics': [/usercentrics\.eu/i, '#usercentrics-root, #usercentrics-cmp-ui'],
  'Sirdata': [/sddan\.com|consentframework\.com/i, '#sd-cmp'], 'FastCMP': [/fastcmp\.com/i, '#fast-cmp-root, #fast-cmp-container'],
  'Orejime ou Klaro': [/orejime|klaro/i, '.orejime-Env, #orejime, #klaro'] };
const MARKETING = {
  'HubSpot (script de suivi)': [/hs-scripts|hs-analytics|hs-banner|hsforms|hubspot|hscollectedforms|hsleadflows|usemessages|hsadspixel/i, '#hs-eu-cookie-confirmation'],
  'Klaviyo': [/klaviyo/i, '.klaviyo-form'], 'Brevo (traceur)': [/sibautomation|cdn\.brevo\.com|sendinblue|brevo\.com/i, '#brevo-conversations'],
  'Meta': [/connect\.facebook\.net|facebook\.com\/tr/i, '#fb-root'], 'TikTok': [/analytics\.tiktok\.com/i, '#tt'], 'LinkedIn Insight': [/snap\.licdn\.com|px\.ads\.linkedin/i, '#li'],
  'Hotjar': [/hotjar|contentsquare/i, '#hj'], 'Clarity': [/clarity\.ms/i, '#cl'], 'Contentsquare': [/contentsquare/i, '#cs'], 'Matomo': [/matomo|piwik/i, '#ma'] };
const TIERS = process.env.TIERS === 'marketing' ? MARKETING : CMP, prefixe = process.env.TIERS === 'marketing' ? 'marketing' : 'cmp';
const dom = new Map(fs.readFileSync(csv, 'utf8').trim().split(/\r?\n/).map(l => l.split(',')));
const l = fs.readFileSync(releve, 'utf8').trim().split('\n').slice(1).map(JSON.parse).filter(x => x.etat === 'lue');
const nav = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const s = fs.createWriteStream(`brut/${prefixe}-${new Date().toISOString().slice(0, 16).replace(':', '')}.jsonl`);
s.write(JSON.stringify({ chrome: await nav.version(), date: new Date().toISOString().slice(0, 10), parCmp: +N }) + '\n');
async function un(nom, d, i) {
  const [re, sel] = TIERS[nom], ctx = await nav.createBrowserContext(), p = await ctx.newPage(), r = { cmp: nom, site: i };
  try {
    await p.setViewport({ width: 412, height: 823, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    const q = new Map(); let nS = 0;
    const ecoute = async (c) => { const pre = `${nS++}:`;
      c.on('sessionattached', async e => { await ecoute(e).catch(() => {}); await e.send('Runtime.runIfWaitingForDebugger').catch(() => {}); });
      c.on('Network.requestWillBeSent', e => q.set(pre + e.requestId, { u: e.request.url, t: e.type, o: 0, d: 0 }));
      c.on('Network.responseReceived', e => { const x = q.get(pre + e.requestId); if (x) x.cc = e.response.headers['cache-control'] || e.response.headers['Cache-Control'] || ''; });
      c.on('Network.dataReceived', e => { const x = q.get(pre + e.requestId); if (x) x.d += e.dataLength; });
      c.on('Network.loadingFinished', e => { const x = q.get(pre + e.requestId); if (x) x.o = e.encodedDataLength; });
      await c.send('Network.enable'); await c.send('Target.setAutoAttach', { autoAttach: true, waitForDebuggerOnStart: true, flatten: true }); };
    await ecoute(await p.createCDPSession());
    await p.goto(`https://${d}/`, { waitUntil: 'load', timeout: 40000 }); await new Promise(f => setTimeout(f, 6000));
    const m = [...q.values()].filter(x => re.test(x.u) && x.o > 0), js = m.filter(x => x.t === 'Script');
    Object.assign(r, { requetes: m.length, octets: m.reduce((a, x) => a + x.o, 0), js: js.reduce((a, x) => a + x.o, 0), jsDecode: js.reduce((a, x) => a + x.d, 0),
      hotes: new Set(m.map(x => new URL(x.u).hostname)).size, cache: js[0]?.cc || null },
      await p.evaluate((src, f, sel) => {
        const re = new RegExp(src, f), b = [...document.scripts].find(x => re.test(x.src));
        const n = e => { let k = 1; for (const x of e.children) k += n(x); if (e.shadowRoot) for (const x of e.shadowRoot.children) k += n(x); return k; };
        const e = document.querySelector(sel);
        const o = [...document.scripts].map(x => x.textContent).join('\n');
        return { mode: !b ? 'aucune balise externe' : b.async ? 'async' : b.defer ? 'defer' : b.type === 'module' ? 'module' : 'synchrone',
          noeuds: e ? n(e) : null, tcf: typeof window.__tcfapi === 'function', consentMode: /['"]consent['"]\s*,\s*['"]default['"]/.test(o) || !!(window.dataLayer || []).find?.(x => x && x[0] === 'consent') };
      }, re.source, re.flags, sel));
  } catch (e) { r.erreur = String(e.message).split(' at http')[0].slice(0, 60);  /* sans nom de domaine */ }
  await ctx.close(); return r;
}
const taches = Object.keys(TIERS).flatMap(n => l.filter(x => Object.values(x.outils).some(o => o.includes(n))).slice(0, +N).map((x, i) => [n, dom.get(String(x.rang)), i + 1]));
let k = 0; await Promise.all(Array.from({ length: 4 }, async () => { while (k < taches.length) s.write(JSON.stringify(await un(...taches[k++])) + '\n'); }));
s.end(); await nav.close();
