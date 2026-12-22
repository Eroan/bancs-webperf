import http from 'node:http';
let debut = 0, bloque = 0;                       // premier appel sur /go : départ de l'essai
http.createServer((q, r) => {
  if (q.url === '/go') { debut = Date.now(); bloque = debut + 7500; return r.end('ok'); }
  const t = Date.now(), fin = bloque + 5000;
  const attente = t >= bloque && t < fin ? fin - t : 10;
  setTimeout(() => r.end('page'), attente);
}).listen(3000);
