// Rejoue l'extrait de console publié : doit signaler le décalage du cas async, rester muet sur en-ligne.
import fs from 'node:fs'; import { chromium } from 'playwright'; import { serveur } from './serveur.mjs';
await new Promise(r => serveur.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${serveur.address().port}/`;
const b = await chromium.launch({ channel: 'chrome' }), extrait = fs.readFileSync('publie/console.js', 'utf8'); let ko = 0;
for (const [cas, attendu] of [['async', true], ['en-ligne', false], ['reserve', false]]) {
  const g = await (await b.newContext()).newPage(), s = await g.context().newCDPSession(g), l = []; g.on('console', m => l.push(m.text()));
  await g.goto(base + 'semer'); await g.evaluate(() => localStorage.setItem('recherches', JSON.stringify([{ titre: 'Bath', url: '/b' }, { titre: 'Leeds', url: '/l' }])));
  await g.goto(base + cas); await g.waitForTimeout(700); await s.send('Runtime.evaluate', { expression: extrait, replMode: true, awaitPromise: true, returnByValue: true }); await g.waitForTimeout(200);
  const ok = (l.length > 0) === attendu; if (!ok) ko = 1; console.log(cas, 'attendu', attendu, 'obtenu', JSON.stringify(l), ok ? 'OK' : 'ÉCHEC') }
console.log('Chrome', b.version()); await b.close(); serveur.close(); process.exit(ko);
