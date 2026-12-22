// Amont de banc : envoie un 103 Early Hints, attend 400 ms, puis répond 200.
import http from 'node:http';
http.createServer((req, res) => {
  res.writeEarlyHints({ link: '</app.css>; rel=preload; as=style' });
  setTimeout(() => { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); res.end('<!doctype html><title>Lent</title><p>fin</p>'); }, 400);
}).listen(8080);
