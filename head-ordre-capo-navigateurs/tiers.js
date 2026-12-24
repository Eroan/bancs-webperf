// tiers.js : second serveur (HTTPS 8444, second origine) et réponses retardées pour nginx (HTTP 9000)
const fs = require('fs'), https = require('https'), http = require('http');
const rep = (q, r) => { const u = new URL(q.url, 'http://x'); setTimeout(() => { r.writeHead(200, { 'content-type': u.pathname.endsWith('.css') ? 'text/css' : u.pathname.endsWith('.gif') ? 'image/gif' : 'text/javascript', 'cache-control': 'no-store' }); r.end(u.pathname.endsWith('.css') ? 'h1{letter-spacing:0}' : u.pathname.endsWith('.gif') ? Buffer.from('R0lGODlhAQABAAAAACwAAAAAAQABAAA=', 'base64') : 'window.__b=performance.now();'); }, +u.searchParams.get('ms') || 0); };
https.createServer({ cert: fs.readFileSync('/b/c.pem'), key: fs.readFileSync('/b/k.pem') }, rep).listen(8444);
http.createServer(rep).listen(9000, '127.0.0.1');
