// Octets de requête en HTTP/2 selon que le cookie part en un champ ou en morceaux (un champ par cookie, comme un navigateur).
import http2 from 'node:http2'; import { randomBytes } from 'node:crypto';
const [hote] = process.argv.slice(2); const alea = (n) => randomBytes(n * 2).toString('base64').replace(/[^a-zA-Z0-9]/g, '').slice(0, n);
for (const [nom, nb, taille] of [['aucun', 0, 0], ['1 cookie de 2 048', 1, 2048], ['4 cookies de 512', 4, 512], ['1 cookie de 4 096', 1, 4096], ['8 cookies de 512', 8, 512], ['2 cookies de 4 096', 2, 4096], ['16 cookies de 512', 16, 512]]) for (const mode of nb ? ['un champ', 'un champ par cookie'] : ['un champ']) {
  const paires = Array.from({ length: nb }, (_, i) => `c${i}=${alea(taille)}`);
  const c = http2.connect(`https://${hote}`, { rejectUnauthorized: false }); await new Promise((r) => c.on('connect', r)); let codes = new Set(); const pas = [];
  for (let i = 0; i < 10; i++) { const a = c.socket.bytesWritten; await new Promise((ok, ko) => { const h = { ':path': `/i.txt?${i}` }; if (nb) h.cookie = mode === 'un champ' ? paires.join('; ') : paires; const q = c.request(h); q.on('response', (e) => codes.add(e[':status'])); q.on('data', () => {}); q.on('end', ok); q.on('error', ko); q.end(); }); pas.push(c.socket.bytesWritten - a); }
  console.log([nom, mode, pas[0], pas[1], pas.reduce((x, y) => x + y), [...codes].join()].join('\t')); c.close(); }
