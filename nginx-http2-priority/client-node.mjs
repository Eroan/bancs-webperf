// client-node.mjs "<priorité de a>" "<priorité de b>" <passages> <fenêtre en octets> <retard de b en ms>
// Client HTTP/2 de Node : une session, a.bin puis b.bin demandés dans le même tour, fenêtres de réception réglables.
import http2 from 'node:http2';
const [pa, pb, n, f] = [process.argv[2], process.argv[3], +process.argv[4], +process.argv[5]], retard = +(process.argv[6] || 0);
for (let i = 0; i < n; i++) {
  const s = http2.connect('https://srv', { rejectUnauthorized: false, settings: { initialWindowSize: f, enablePush: false } });
  await new Promise((r) => s.once('connect', r)); s.setLocalWindowSize(f * 2); await new Promise((r) => s.settings({ initialWindowSize: f }, r));
  const t0 = performance.now();
  const un = (nom, p) => new Promise((r, x) => { let o = 0, st; const q = s.request({ ':path': `/${nom}.bin`, priority: p }); q.on('response', (h) => { st = h[':status']; }); q.on('data', (d) => { o += d.length; }); q.on('end', () => r(`${nom} 2 ${((performance.now() - t0) / 1000).toFixed(3)} ${o} ${st === 200 ? 0 : st} 1`)); q.on('error', x); });
  console.log((await Promise.all([un('a', pa), (retard ? new Promise((r) => setTimeout(r, retard)) : Promise.resolve()).then(() => un('b', pb))])).join(' ')); s.destroy();
}
