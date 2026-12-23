// client.mjs <hôte> <étiquette> <passages> : arrivée des octets de la réponse après l'envoi de la requête, connexion neuve à chaque mesure
import tls from 'node:tls';
const [hote, nom, n, mode] = process.argv.slice(2); const tailles = [5, 10, 12, 14, 20, 30, 45, 60, 100, 150, 300];
async function une(ko) { return new Promise((ok, ko2) => {
  const s = tls.connect({ host: hote, port: 443, rejectUnauthorized: false, ALPNProtocols: ['http/1.1'] }, () => { t0 = performance.now(); s.write(`GET /${ko}.bin HTTP/1.1\r\nHost: b\r\nConnection: close\r\n\r\n`); });
  s.setNoDelay(true); let t0, total = 0; const pas = []; s.on('data', (d) => { total += d.length; pas.push([Math.round((performance.now() - t0) * 10) / 10, total]); }); s.on('end', () => ok({ pas, total })); s.on('error', ko2); }); }
if (mode === 'seuil') { for (let o = 9500; o <= 14500; o += 250) { const f = []; for (let p = 0; p < 3; p++) f.push((await une(`s${o}`)).pas.at(-1)[0]); f.sort((a, b) => a - b); console.log(JSON.stringify({ nom, octets: o, fin: f[1] })); } process.exit(0); }
if (mode === 'inactif') { const lire = (s, ch, but) => new Promise((ok) => { let tot = 0; const t0 = performance.now(); const f = (d) => { tot += d.length; if (tot >= but) { s.off('data', f); ok(performance.now() - t0); } }; s.on('data', f); s.write(`GET /${ch}.bin HTTP/1.1\r\nHost: b\r\n\r\n`); });
  for (let p = 0; p < +n; p++) for (const pause of [0, 1000]) { const s = tls.connect({ host: hote, port: 443, rejectUnauthorized: false }); await new Promise((r) => s.on('secureConnect', r)); await lire(s, 300, 300 * 1024 + 200); await new Promise((r) => setTimeout(r, pause)); console.log(JSON.stringify({ nom, pause, fin: Math.round(await lire(s, 60, 60 * 1024 + 200)) })); s.destroy(); } process.exit(0); }
for (let p = 0; p <= +n; p++) for (const ko of tailles) { const r = await une(ko); if (!p) continue;
  const complet = r.total >= ko * 1024; console.log(JSON.stringify({ nom, ko, passage: p, complet, premier: r.pas[0][0], fin: r.pas.at(-1)[0], pas: ko === 300 ? r.pas : undefined })); }
