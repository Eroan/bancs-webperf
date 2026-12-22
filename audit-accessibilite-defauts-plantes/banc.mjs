// Une même page, quatre lectures. Chaque signalement est rattaché à un défaut planté quand l'élément signalé est le défaut
// lui-même, un de ses descendants, ou (langue) la balise html. Le reste est gardé sous « autres ».
import fs from 'node:fs';
import http from 'node:http';
import { createRequire } from 'node:module';
import { chromium } from 'playwright';
import { AxeBuilder } from '@axe-core/playwright';
import pa11y from 'pa11y';
import lighthouse from 'lighthouse';
import * as chromeLauncher from 'chrome-launcher';
const require = createRequire(import.meta.url);
const version = (n) => { let d = require.resolve(n); while (!fs.existsSync(d + '/package.json') || JSON.parse(fs.readFileSync(d + '/package.json')).name !== n) d = d.slice(0, d.lastIndexOf('/')); return JSON.parse(fs.readFileSync(d + '/package.json')).version; };
const html = fs.readFileSync(new URL('./page.html', import.meta.url), 'utf8');
const defauts = JSON.parse(fs.readFileSync(new URL('./defauts.json', import.meta.url), 'utf8'));
const srv = http.createServer((q, s) => { s.setHeader('Content-Type', 'text/html; charset=utf-8'); s.end(html); }).listen(0, '127.0.0.1');
await new Promise((r) => srv.once('listening', r));
const url = `http://127.0.0.1:${srv.address().port}/`;
const nav = await chromium.launch({ channel: 'chrome', headless: true });
const page = await nav.newPage(); await page.goto(url);
const rattacher = (selecteur) => page.evaluate(([s, d]) => {
  let e; try { e = document.querySelector(s); } catch { return null; }
  if (!e) return null; if (e === document.documentElement) return 'd-lang';
  for (const [id, , sel] of d) if (sel && sel !== 'html' && [...document.querySelectorAll(sel)].some((x) => x === e || x.contains(e))) return id;
  return null;
}, [selecteur, defauts]);
const releve = {};
const ranger = async (outil, liste) => {
  const r = { trouves: {}, autres: [] };
  for (const [regle, selecteur] of liste) { const id = await rattacher(selecteur); if (id) (r.trouves[id] ??= new Set()).add(regle); else r.autres.push(`${regle} @ ${selecteur}`); }
  for (const k in r.trouves) r.trouves[k] = [...r.trouves[k]]; releve[outil] = r;
};
const ctx = await nav.newContext(); const p2 = await ctx.newPage(); await p2.goto(url);
const a = await new AxeBuilder({ page: p2 }).analyze();
const plat = (l) => l.flatMap((v) => v.nodes.map((n) => [v.id, String(n.target[0])]));
await ranger('axe', plat(a.violations)); await ranger('axe_a_verifier', plat(a.incomplete));
const exe = chromium.executablePath && (process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome');
const h = await pa11y(url, { runners: ['htmlcs'], standard: 'WCAG2AA', includeWarnings: true, includeNotices: false, chromeLaunchConfig: { executablePath: exe } });
const court = (i) => i.code.replace('WCAG2AA.Principle', '').replace(/Guideline\d_\d\./, '');
await ranger('htmlcs', h.issues.filter((i) => i.type === 'error').map((i) => [court(i), i.selector]));
await ranger('htmlcs_avertissement', h.issues.filter((i) => i.type === 'warning').map((i) => [court(i), i.selector]));
const c = await chromeLauncher.launch({ chromePath: exe, chromeFlags: ['--headless=new'] });
const l = await lighthouse(url, { port: c.port, onlyCategories: ['accessibility'], output: 'json', logLevel: 'error' }); await c.kill();
const echecs = Object.values(l.lhr.audits).filter((x) => x.score === 0 && x.details?.items);
await ranger('lighthouse', echecs.flatMap((x) => x.details.items.filter((i) => i.node).map((i) => [x.id, i.node.selector])));
const plan = await page.evaluate(fs.readFileSync(new URL('./plan-de-page.js', import.meta.url), 'utf8'));
const sortie = { plan, versions: { chrome: nav.version(), 'axe-core': version('axe-core'), pa11y: version('pa11y'), lighthouse: version('lighthouse'), 'axe-core de Lighthouse': l.lhr.environment?.credits?.['axe-core'] }, score_lighthouse: Math.round(l.lhr.categories.accessibility.score * 100), releve };
fs.writeFileSync(`brut/${process.argv[2]}.json`, JSON.stringify(sortie, null, 1));
await nav.close(); srv.close();
