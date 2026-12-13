// Relève, dans un worker dédié de Chrome, la présence d'une liste d'objets globaux (typeof !== 'undefined').
import http from 'node:http';
import fs from 'node:fs';
import { chromium } from 'playwright';
const NOMS = ['document', 'window', 'localStorage', 'sessionStorage', 'DOMParser', 'alert', 'fetch', 'XMLHttpRequest', 'WebSocket', 'indexedDB', 'OffscreenCanvas', 'requestAnimationFrame', 'structuredClone', 'self'];
const srv = http.createServer((req, res) => {
  if (req.url === '/w.js') { res.writeHead(200, { 'Content-Type': 'application/javascript' }); return res.end(`postMessage(Object.fromEntries(${JSON.stringify(NOMS)}.map((n) => [n, typeof self[n] !== 'undefined'])));`); }
  res.writeHead(200, { 'Content-Type': 'text/html' }); res.end('<!doctype html><title>banc</title><script>window.__g = new Promise((ok) => { new Worker("/w.js").onmessage = (e) => ok(e.data); });</script>');
});
await new Promise((r) => srv.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const p = await browser.newPage();
await p.goto(`http://127.0.0.1:${srv.address().port}/`);
const g = await p.evaluate(() => window.__g);
fs.mkdirSync('brut', { recursive: true });
fs.writeFileSync('brut/globaux-worker.json', JSON.stringify({ chrome: browser.version(), date: new Date().toISOString(), globaux: g }, null, 1));
console.log(browser.version(), JSON.stringify(g));
await browser.close(); srv.close();
