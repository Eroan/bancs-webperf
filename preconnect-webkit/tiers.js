// tiers.js : réponses retardées, derrière nginx
require('http').createServer((q, r) => setTimeout(() => { r.writeHead(200, { 'content-type': 'text/javascript', 'cache-control': 'no-store' }); r.end('window.__b=1;'); }, +new URL(q.url, 'http://x').searchParams.get('ms') || 0)).listen(9000, '127.0.0.1');
