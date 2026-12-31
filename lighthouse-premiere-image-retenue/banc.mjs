// Série : lance un.mjs par cas et par passage, écrit chaque mesure aussitôt. SORTIE dans l'environnement.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import readline from 'node:readline';
const SORTIE = process.env.SORTIE; if (!SORTIE) throw new Error('SORTIE requis');
const N = +(process.env.PASSAGES || 10), NL = Math.ceil(N / 2);
const BIN = v => path.join(os.homedir(), `.cache/bancs-chrome/chrome/mac_arm-${v}/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing`);
const V = { 157: '157.0.8103.78', 158: '158.0.8127.107', 159: '159.0.8154.112' };
const CAS = [[157, 122], [157, 123], [158, 122], [158, 123], [159, 123]];
for (const v of Object.values(V)) if (!fs.existsSync(BIN(v))) throw new Error(`Chrome ${v} absent`);
const srv = spawn(process.execPath, ['serveur.mjs'], { stdio: ['ignore', 'pipe', 'inherit'] });
const port = await new Promise(ok => readline.createInterface(srv.stdout).once('line', ok));
if (await (await fetch(`http://127.0.0.1:${port}/__banc`)).text() !== 'banc-lighthouse-premiere-image-retenue') throw new Error('serveur du banc absent');
const PAGES = { 'wordpress.org': ['https://wordpress.org/', N], horizon: ['https://theme-horizon-demo.myshopify.com/', N], 'developer.chrome.com': ['https://developer.chrome.com/', N],
  'css-200': [`http://127.0.0.1:${port}/css-200`, NL], 'voile-1500': [`http://127.0.0.1:${port}/voile-1500`, NL] };
const un = (url, v, l) => new Promise((ok, ko) => {
  const p = spawn(process.execPath, ['un.mjs', url, BIN(V[v]), String(l)], { stdio: ['ignore', 'pipe', 'pipe'] });
  let o = '', e = ''; p.stdout.on('data', d => o += d); p.stderr.on('data', d => e += d);
  p.on('close', c => { try { if (c) throw 0; ok(JSON.parse(o)); } catch { ko(new Error(`${url} ${v}/${l} sortie ${c} ${e.slice(-300)}`)); } });
});
const mesures = [], echecs = [];
await un(PAGES['css-200'][0], 159, 123); console.log('échauffement non enregistré');
for (let i = 0; i < N; i++) for (const [page, [url, n]] of Object.entries(PAGES)) { if (i >= n) continue;
  for (let k = 0; k < CAS.length; k++) { const [v, l] = CAS[(k + i) % CAS.length];
    let d; for (let t = 0; t < 2 && !d; t++) try { d = await un(url, v, l); } catch (x) { echecs.push({ page, v, l, i, erreur: x.message.replace(os.homedir(), '~') }); }
    if (d) mesures.push({ page, v, l, i, demande: V[v], ...d });
    fs.writeFileSync(path.join(SORTIE, 'mesures.json'), JSON.stringify({ passages: N, locaux: NL, mesures, echecs }, null, 0));
    console.log(page, v, l, i, d ? `${d.ofcp} (dcl ${d.odcl}) lcp simulé ${d.lcp} score ${d.score}` : 'ÉCHEC'); } }
srv.kill(); console.log('FIN');
