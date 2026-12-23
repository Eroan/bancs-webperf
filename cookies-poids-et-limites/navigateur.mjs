// Vrai Chrome : octets de requête comptés par nginx ($request_length) et total de cookies refusé, en HTTP/1.1 et en HTTP/2.
import { chromium } from 'playwright'; import { randomBytes } from 'node:crypto';
const [p1, p2] = process.argv.slice(2); const alea = (n) => randomBytes(n * 2).toString('base64').replace(/[^a-zA-Z0-9]/g, '').slice(0, n);
const nav = await chromium.launch({ channel: 'chrome' }); console.log(`# Chrome ${nav.version()}`);
for (const [proto, base] of [['HTTP/1.1', `http://127.0.0.1:${p1}`], ['HTTP/2', `https://127.0.0.1:${p2}`]]) {
  for (const [nb, taille] of [[0, 0], [4, 512], [8, 512], [1, 2048], [1, 4000], [2, 4000]]) {
    const ctx = await nav.newContext({ ignoreHTTPSErrors: true }); if (nb) await ctx.addCookies(Array.from({ length: nb }, (_, i) => ({ name: `c${i}`, value: alea(taille), url: base })));
    const page = await ctx.newPage(); await page.goto(`${base}/i.txt?c=${nb}x${taille}`); await page.evaluate(async (m) => { for (let i = 0; i < 10; i++) await (await fetch(`/i.txt?m=${m}&i=${i}`)).text(); }, `${nb}x${taille}`); await ctx.close(); }
  for (let nb = 1; nb <= 24; nb++) { const ctx = await nav.newContext({ ignoreHTTPSErrors: true }); await ctx.addCookies(Array.from({ length: nb }, (_, i) => ({ name: `k${String(i).padStart(2, '0')}`, value: alea(2043), url: base })));
    const page = await ctx.newPage(); let r; try { const x = await page.goto(`${base}/i.txt?seuil`); r = String(x.status()); } catch (e) { r = (e.message.match(/net::(\w+)/) || [])[1] || 'erreur'; }
    await ctx.close(); if (r !== '200') { console.log(['seuil', proto, nb - 1, (nb - 1) * 2049 - 2, r].join('\t')); break; } if (nb === 24) console.log(['seuil', proto, 24, 24 * 2049 - 2, 'jamais refusé'].join('\t')); } }
await nav.close();
