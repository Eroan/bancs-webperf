// Banc Next.js App Router : pour chaque page de app-next (build de production servi par `next start`), octets du
// JavaScript, du HTML et de la charge RSC en ligne ; en-têtes d'une page prérendue ; balisage de next/image et next/font.
import { chromium } from 'playwright';
import { spawn, execSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';

const PASSAGES = +(process.env.PASSAGES || 3);
const NOM = process.env.NOM || `serie-p${PASSAGES}`;
const dir = new URL('./app-next/', import.meta.url).pathname;
const versions = Object.fromEntries(['next', 'react', 'react-dom', 'marked'].map((p) => [p, JSON.parse(readFileSync(`${dir}node_modules/${p}/package.json`)).version]));
const port = execSync(`python3 -c "import socket;s=socket.socket();s.bind(('127.0.0.1',0));print(s.getsockname()[1]);s.close()"`).toString().trim();
const srv = spawn('npx', ['next', 'start', '-p', port, '-H', '127.0.0.1'], { cwd: dir });
let journal = ''; srv.stdout.on('data', (d) => journal += d); srv.stderr.on('data', (d) => journal += d);
const O = `http://127.0.0.1:${port}`;
let pret = false;
for (let i = 0; i < 100 && !pret; i++) { await new Promise((r) => setTimeout(r, 200)); try { const r = await fetch(`${O}/statique`); pret = r.ok && (await r.text()).includes('<h1>statique</h1>'); } catch {} }
if (!pret) { console.error('BANC ABSENT', journal); process.exit(1); }

const PAGES = ['statique', 'ilot', 'serveur', 'client', 'props-serveur', 'props-client', 'image', 'police'];
const resultats = { date: new Date().toISOString(), passages: PASSAGES, playwright: '1.65.0', versions, mesures: [] };
const navigateur = await chromium.launch({ channel: 'chrome', headless: true });
resultats.navigateur = navigateur.version();
for (let passage = 1; passage <= PASSAGES; passage++) {
  for (const nom of PAGES) {
    const contexte = await navigateur.newContext({ viewport: { width: 1280, height: 800 } });
    const page = await contexte.newPage();
    const reponse = await page.goto(`${O}/${nom}`, { waitUntil: 'load' });
    await page.waitForTimeout(1000);
    const m = await page.evaluate(() => {
      const nav = performance.getEntriesByType('navigation')[0];
      const js = performance.getEntriesByType('resource').filter((r) => /\.js(\?|$)/.test(r.name));
      const enLigne = [...document.querySelectorAll('script:not([src])')].map((s) => s.textContent);
      return {
        html: nav.decodedBodySize, htmlTransfert: nav.encodedBodySize,
        jsFichiers: js.length, jsTransfert: js.reduce((a, r) => a + r.encodedBodySize, 0), jsDecode: js.reduce((a, r) => a + r.decodedBodySize, 0),
        rsc: enLigne.filter((t) => t.includes('self.__next_f')).reduce((a, t) => a + new TextEncoder().encode(t).length, 0),
        prechargements: [...document.head.querySelectorAll('link[rel=preload]')].map((l) => `${l.getAttribute('as')}${l.getAttribute('imagesrcset') ? ' imagesrcset' : ''}${l.getAttribute('fetchpriority') ? ' fetchpriority=' + l.getAttribute('fetchpriority') : ''}`),
        images: [...document.images].map((i) => ({ alt: i.alt, loading: i.getAttribute('loading'), fetchpriority: i.getAttribute('fetchpriority'), sizes: i.getAttribute('sizes'), srcset: (i.srcset.match(/\d+(w|x)/g) || []).join(' ') })),
        police: [...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).filter((r) => r.type === 5 && /Fallback/.test(r.cssText)).map((r) => r.cssText.replace(/\s+/g, ' ').replace(/src:[^;]*;/, '')),
      };
    });
    const t = reponse.headers();
    m.enTetes = { 'cache-control': t['cache-control'] || null, 'x-nextjs-cache': t['x-nextjs-cache'] || null, 'content-encoding': t['content-encoding'] || null,
      link: t.link ? t.link.replace(/<[^>]+>/g, '<…>') : null };
    // HTML tel que servi (sans exécution) : le préchargement d'une police y figure-t-il en balise ?
    const brut = await (await fetch(`${O}/${nom}`)).text();
    m.htmlServi = { prechargementPoliceEnBalise: /<link[^>]+rel="preload"[^>]+as="font"/.test(brut), preloadImageEnBalise: /<link[^>]+rel="preload"[^>]+as="image"/.test(brut) };
    resultats.mesures.push({ passage, page: nom, ...m });
    await contexte.close();
  }
}
await navigateur.close();
srv.kill(); try { execSync(`lsof -tiTCP:${port} -sTCP:LISTEN | xargs kill`); } catch {}
writeFileSync(new URL(`./brut/${NOM}.json`, import.meta.url), JSON.stringify(resultats, null, 1));
console.log(`écrit brut/${NOM}.json (${resultats.mesures.length} chargements) ; Next.js ${versions.next}, React ${versions.react}, Chrome ${resultats.navigateur}`);
