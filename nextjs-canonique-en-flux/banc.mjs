import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { createServer } from 'node:net';
import { chromium } from 'playwright';
const dir = new URL('./app-next/', import.meta.url).pathname;
const PASSAGES = Number(process.env.PASSAGES || 3);
const C = 'AppleWebKit/537.36 (KHTML, like Gecko)';
const UA = {
  chrome: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ${C} Chrome/159.0.0.0 Safari/537.36`,
  googlebot: `Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) ${C} Chrome/159.0.0.0 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)`,
  inspection: `Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) ${C} Chrome/159.0.0.0 Mobile Safari/537.36 (compatible; Google-InspectionTool/1.0;)`,
  bingbot: `Mozilla/5.0 ${C.replace(')', '; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)')} Chrome/159.0.0.0 Safari/537.36`,
  twitterbot: 'Twitterbot/1.0',
};
const MOTIFS = { titre: /<title>TITRE-BANC<\/title>/g, description: /<meta name="description" content="DESC-BANC"\/?>/g, robots: /<meta name="robots" content="noindex[^"]*"\/?>/g, canonique: /<link rel="canonical" href="https:\/\/exemple\.com\/canonique-banc"\/?>/g };
const port = () => new Promise((r) => { const s = createServer(); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => r(p)); }); });
async function lire(url, ua) {
  const t0 = performance.now(); const rep = await fetch(url, { headers: { 'user-agent': ua } });
  let premier = null, html = ''; const dec = new TextDecoder();
  for await (const m of rep.body) { premier ??= performance.now() - t0; html += dec.decode(m, { stream: true }); }
  const fin = html.indexOf('</head>'); const places = {};
  for (const [k, re] of Object.entries(MOTIFS)) places[k] = [...html.matchAll(re)].map((m) => (m.index < fin ? 'head' : 'body'));
  return { statut: rep.status, premierMs: Math.round(premier), totalMs: Math.round(performance.now() - t0), finHead: fin, places, html };
}
const res = [];
const nav = await chromium.launch({ channel: 'chrome' });
const version = nav.version();
for (const cc of ['1', '0']) for (const bots of ['defaut', 'remplace', 'complete']) {
  const p = await port();
  const srv = spawn('npx', ['next', 'start', '-p', String(p)], { cwd: dir, env: { ...process.env, CC: cc, BOTS: bots }, detached: true, stdio: ['ignore', 'pipe', 'inherit'] });
  const base = `http://127.0.0.1:${p}`;
  for (let i = 0; i < 100; i++) { try { await fetch(base + '/statique'); break; } catch { await new Promise((r) => setTimeout(r, 200)); } }
  for (const page of cc === '1' ? ['lente', 'cache', 'statique'] : ['lente', 'statique']) {
    for (const [agent, ua] of Object.entries(UA)) for (let n = 1; n <= PASSAGES; n++) {
      const { html, ...r } = await lire(`${base}/${page}`, ua);
      if (n === 1 && page === 'lente') writeFileSync(new URL(`./brut/${cc}-${bots}-${agent}.html`, import.meta.url), html);
      res.push({ cc, bots, page, agent, n, ...r });
    }
    const ctx = await nav.newContext({ userAgent: UA.googlebot }); const pg = await ctx.newPage();
    await pg.goto(`${base}/${page}`); await pg.waitForTimeout(1000);
    const dom = await pg.evaluate(() => ({ titre: [...document.querySelectorAll('title')].map((e) => (document.head.contains(e) ? 'head' : 'body')), canonique: [...document.querySelectorAll('link[rel=canonical]')].map((e) => (document.head.contains(e) ? 'head' : 'body')) }));
    res.push({ cc, bots, page, agent: 'googlebot', dom }); await ctx.close();
  }
  process.kill(-srv.pid, 'SIGTERM');
}
await nav.close();
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify({ date: new Date().toISOString(), chrome: version, node: process.version, res }, null, 1));
