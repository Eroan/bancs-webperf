// @defer sous « ng serve » : blocs affichés, fichiers séparés demandés et avertissements, avec et sans rechargement à chaud.
import { chromium } from 'playwright';
import { writeFileSync } from 'node:fs';
const [, , port, etat, passages] = process.argv, NOMS = ['timer', 'idle', 'interaction', 'hover'];
const nav = await chromium.launch({ channel: 'chrome' }), out = { etat, chrome: nav.version(), mesures: [] };
for (let p = 1; p <= +(passages || 5); p++) { const ctx = await nav.newContext(), page = await ctx.newPage(), scripts = {}, avert = [];
  page.on('response', async (r) => { if (/\.m?js(\?|$)/.test(r.url())) { try { scripts[new URL(r.url()).pathname] = await r.text(); } catch {} } }); page.on('console', (m) => { const c = m.text().match(/NG0\d+/); if (c) avert.push(c[0]); });
  const vus = () => page.evaluate((n) => n.filter((x) => document.getElementById(x)), NOMS);
  await page.goto(`http://localhost:${port}/`); await page.waitForSelector('h1'); await page.waitForTimeout(300); const debut = await vus(); await page.waitForTimeout(2200); const repos = await vus();
  const ou = () => Object.fromEntries(NOMS.map((n) => [n, Object.entries(scripts).filter(([, t]) => t.includes(`temoin-bloc-${n}`)).map(([u]) => /main/.test(u) ? 'principal' : 'séparé').join('+') || 'non reçu']));
  const avant = ou(); await page.click('#p-interaction', { timeout: 2000 }).catch(() => {}); await page.hover('#p-hover', { timeout: 2000 }).catch(() => {}); await page.waitForTimeout(600);
  out.mesures.push({ passage: p, debut, repos, apresGestes: await vus(), codeAvantGestes: avant, codeApres: ou(), avertissements: [...new Set(avert)] }); await ctx.close(); }
await nav.close(); writeFileSync(new URL(`./brut/${etat}.json`, import.meta.url), JSON.stringify(out, null, 1)); console.log(etat, JSON.stringify(out.mesures[0]));
