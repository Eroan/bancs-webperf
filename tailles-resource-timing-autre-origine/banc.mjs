import http from 'node:http';
import { gzipSync } from 'node:zlib';
import { writeFileSync } from 'node:fs';
import { chromium, firefox, webkit } from 'playwright';

const PASSAGES = Number(process.env.PASSAGES ?? 3);
const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"><rect width="10" height="10"/></svg>'.padEnd(3109, '\n');
const corps = gzipSync(svg);
const CAS = [
  { id: 'meme-origine', origine: 'A' },
  { id: 'sans-en-tete' },
  { id: 'tao', tao: true },
  { id: 'cors-sans-attribut', cors: true },
  { id: 'cors-attribut', cors: true, attribut: true },
  { id: 'tao-cors-sans-attribut', tao: true, cors: true },
  { id: 'tao-cors-attribut', tao: true, cors: true, attribut: true },
  { id: 'fetch-cors', cors: true, fetch: true },
];
const url = (c) => `${c.origine ? '' : 'http://127.0.0.1:8802'}/r/${c.id}.svg?${c.tao ? 'tao&' : ''}${c.cors ? 'cors' : ''}`;
const page = `<!doctype html><title>banc</title>${CAS.filter((c) => !c.fetch).map((c) => `<img ${c.attribut ? 'crossorigin' : ''} src="${url(c)}">`).join('')}`;

const servir = (req, res) => {
  const u = new URL(req.url, 'http://x');
  if (!u.pathname.startsWith('/r/')) { res.writeHead(u.pathname === '/' ? 200 : 404, { 'content-type': 'text/html; charset=utf-8' }); return res.end(page); }
  const h = { 'content-type': 'image/svg+xml', 'content-encoding': 'gzip', 'cache-control': 'no-store', 'content-length': corps.length };
  if (u.searchParams.has('tao')) h['timing-allow-origin'] = '*';
  if (u.searchParams.has('cors')) h['access-control-allow-origin'] = '*';
  res.writeHead(200, h); res.end(corps);
};
const serveurs = [8801, 8802].map((p) => http.createServer(servir).listen(p));

const releves = []; const versions = {};
for (const [nom, type, options] of [['chrome', chromium, { channel: 'chrome' }], ['firefox', firefox, {}], ['webkit', webkit, {}]]) {
  const nav = await type.launch(options);
  versions[nom] = nav.version();
  for (let passage = 1; passage <= PASSAGES; passage++) {
    const ctx = await nav.newContext(); const p = await ctx.newPage();
    await p.goto('http://localhost:8801/', { waitUntil: 'load' });
    await p.evaluate(async (u) => { await (await fetch(u)).text(); }, url(CAS.at(-1)));
    await p.waitForTimeout(500);
    const lus = await p.evaluate(() => performance.getEntriesByType('resource').filter((e) => e.name.includes('/r/')).map((e) => ({ url: e.name, encode: e.encodedBodySize, decode: e.decodedBodySize, transfert: e.transferSize })));
    for (const c of CAS) releves.push({ moteur: nom, passage, cas: c.id, ...lus.find((l) => l.url.includes(`/r/${c.id}.svg`)) });
    await ctx.close();
  }
  await nav.close();
}
writeFileSync('brut/serie.json', JSON.stringify({ date: new Date().toISOString().slice(0, 10), versions, octets: { decode: svg.length, encode: corps.length }, releves }, null, 1));
serveurs.forEach((s) => s.close());
