// node banc.mjs : écrit brut/releve.json
import {createRequire} from 'module'; import http from 'http'; import fs from 'fs';
const {chromium} = createRequire(process.env.PW || process.cwd() + '/')('playwright');
const L = {
  'YouTube': 'https://www.youtube.com/embed/M7lc1UVf-VE',
  'YouTube (youtube-nocookie.com)': 'https://www.youtube-nocookie.com/embed/M7lc1UVf-VE',
  'Vimeo': 'https://player.vimeo.com/video/76979871',
  'Vimeo (dnt=1)': 'https://player.vimeo.com/video/76979871?dnt=1',
  'Dailymotion': 'https://geo.dailymotion.com/player.html?video=x84sh87',
  'Cloudflare Stream': 'https://customer-f33zs165nr7gyfy4.cloudflarestream.com/6b9e68b07dfee8cc2d116e4c51d6a957/iframe',
  'Bunny Stream': 'https://iframe.mediadelivery.net/embed/759/eb1c4f77-0cda-46be-b47d-1118ad7c2ffe?autoplay=false',
  'Bunny Stream (preload=false)': 'https://iframe.mediadelivery.net/embed/759/eb1c4f77-0cda-46be-b47d-1118ad7c2ffe?autoplay=false&preload=false',
  'Mux Player (preload=none)': 'https://player.mux.com/DS00Spx1CV902MCtPj5WknGlR102V5HFkDe?preload=none',
  'Mux Player': 'https://player.mux.com/DS00Spx1CV902MCtPj5WknGlR102V5HFkDe',
  'Wistia': 'https://fast.wistia.net/embed/iframe/oifkgmxnkb',
};
const s = http.createServer((q, a) => { const u = new URL(q.url, 'http://x').searchParams.get('u'); a.setHeader('content-type', 'text/html'); a.end(u ? `<!doctype html><title>banc</title><iframe width=640 height=360 src="${u.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>` : ''); }).listen(8791);
const sortie = [];
for (let n = 1; n <= 3; n++) for (const [nom, url] of Object.entries(L)) {
  const b = await chromium.launch({channel: 'chrome'}); const c = await b.newContext({viewport: {width: 1280, height: 800}, locale: 'fr-FR'}); const p = await c.newPage();
  const codes = {}; p.on('response', r => { if (r.request().resourceType() === 'document') codes[new URL(r.url()).host] = r.status(); });
  // tailles compressées rendues par Playwright, iframes d'une autre origine comprises
  let pwOctets = 0, pwReq = 0, pwJs = 0, pwVideo = 0; const gros = []; const attente = [];
  p.on('requestfinished', r => attente.push((async () => { if (r.url().startsWith('http://localhost')) return; try { const z = await r.sizes(); const o = z.responseBodySize + z.responseHeadersSize; pwOctets += o; pwReq++; if (r.resourceType() === 'script') pwJs += o; else if (/\.(ts|m4s|mp4|m3u8|webm)(\?|$)|videoplayback|\/seg|chunk/.test(r.url())) pwVideo += o; gros.push([o, r.resourceType(), r.url().slice(0, 140)]); } catch {} })()));
  try { await p.goto('http://localhost:8791/?u=' + encodeURIComponent(url), {waitUntil: 'load', timeout: 45000}); } catch (e) { codes.erreur = String(e).slice(0, 120); }
  await p.waitForTimeout(8000); await Promise.all(attente);
  await p.screenshot({path: `brut/${nom.replace(/[^a-z]+/gi, '-').toLowerCase()}.png`, clip: {x: 0, y: 0, width: 660, height: 380}});
  const cookies = (await c.cookies()).map(k => `${k.name} (${k.domain})`).sort();
  sortie.push({n, nom, chrome: b.version(), pw: {octets: pwOctets, req: pwReq, js: pwJs, video: pwVideo}, gros: gros.sort((a, b) => b[0] - a[0]).slice(0, 8), cookies, codes});
  console.log(n, nom, Math.round(pwOctets / 1000), 'ko', pwReq, 'req, js', Math.round(pwJs / 1000), 'flux', Math.round(pwVideo / 1000), 'cookies', cookies.length, JSON.stringify(codes)); await b.close();
}
fs.writeFileSync('brut/releve.json', JSON.stringify(sortie, null, 1)); s.close();
