import * as pw from 'playwright'; import http from 'node:http'; import { mkdtempSync, rmSync, writeFileSync, mkdirSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path';
const N = +(process.argv[2] || 5); mkdirSync('brut', { recursive: true });
const srv = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html', 'cross-origin-opener-policy': 'same-origin', 'cross-origin-embedder-policy': 'require-corp' }); r.end('<!doctype html><title>b</title>'); }).listen(0, '127.0.0.1'); await new Promise((r) => srv.on('listening', r));
const url = `http://127.0.0.1:${srv.address().port}/`; const out = [];
const mesure = () => { const t = (f) => { const a = performance.now(); const v = f(); return [performance.now() - a, v]; };
  const [premier] = t(() => localStorage.getItem('sonde')); const nb = localStorage.length; const [lect] = t(() => { for (let i = 0; i < 200; i++) localStorage.getItem('sonde'); }); const [ecr] = t(() => { for (let i = 0; i < 200; i++) localStorage.setItem('sonde', 'valeur-de-20-octets' + (i % 10)); });
  const gros = 'x'.repeat(1e5); const [ecr100] = t(() => { try { localStorage.setItem('gros', gros); } catch { return 0; } }); localStorage.removeItem('gros'); return { iso: crossOriginIsolated, nb, premier, lect: lect / 200, ecr: ecr / 200, ecr100 }; };
for (const [nom, type, opt] of [['chrome', pw.chromium, { channel: 'chrome' }], ['firefox', pw.firefox, {}], ['webkit', pw.webkit, {}]]) for (let p = 0; p <= N; p++) for (const ko of [0, 100, 1000, 4500]) {
  const dir = mkdtempSync(join(tmpdir(), 'lsbanc-')); const ouvre = () => type.launchPersistentContext(dir, { headless: true, ...opt });
  let c = await ouvre(); const version = c.browser()?.version(); let g = await c.newPage(); await g.goto(url);
  await g.evaluate((k) => { localStorage.setItem('sonde', 'valeur-de-20-octets0'); for (let i = 0; i < k / 10; i++) localStorage.setItem('c' + i, String.fromCharCode(97 + i % 26).repeat(9990)); }, ko); await g.waitForTimeout(ko > 100 ? 1200 : 700); await c.close();
  c = await ouvre(); g = await c.newPage(); await g.goto(url); const froid = await g.evaluate(mesure); const h = await c.newPage(); await h.goto(url); const chaud = await h.evaluate(mesure);
  let bride; if (nom === 'chrome') { const b = await c.newPage(); const s = await c.newCDPSession(b); await s.send('Emulation.setCPUThrottlingRate', { rate: 9 }); await b.goto(url); bride = await b.evaluate(mesure); }
  let json; if (ko === 0) json = await h.evaluate(() => { const o = JSON.stringify(Array.from({ length: 9000 }, (_, i) => ({ id: i, nom: 'produit ' + i, prix: i * 1.5, tags: ['a', 'b' + i], actif: i % 2 === 0, note: 'x'.repeat(20) }))); localStorage.setItem('etat', o); const a = performance.now(); const s = localStorage.getItem('etat'); const b = performance.now(); JSON.parse(s); return { taille: o.length, lecture: b - a, analyse: performance.now() - b }; });
  await c.close(); rmSync(dir, { recursive: true, force: true }); if (p) out.push({ nom, version, ko, froid, chaud, bride, json }); }
writeFileSync('brut/mesures.json', JSON.stringify(out)); srv.close(); console.log(out.length);
