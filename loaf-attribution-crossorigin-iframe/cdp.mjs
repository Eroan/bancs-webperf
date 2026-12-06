// Client CDP minimal (Node 22+, WebSocket natif) : lance chrome-headless-shell sur un profil neuf, ouvre des onglets,
// envoie des commandes, collecte les événements. Aucun paquet npm. Copie de resource-hints-ecarts/cdp.mjs, avec envoyer exposé.
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

export async function lancer(chemin, args = []) {
  const profil = mkdtempSync(join(tmpdir(), 'banc-cdp-'));
  const p = spawn(chemin, ['--headless', `--user-data-dir=${profil}`, '--remote-debugging-port=0', ...args, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  const url = await new Promise((ok, ko) => {
    let tampon = '';
    const t = setTimeout(() => ko(new Error('Chrome muet')), 15000);
    p.stderr.on('data', d => { tampon += d; const m = tampon.match(/DevTools listening on (ws:\/\/\S+)/); if (m) { clearTimeout(t); ok(m[1]); } });
  });
  const ws = new WebSocket(url);
  await new Promise((ok, ko) => { ws.onopen = ok; ws.onerror = ko; });
  let id = 0; const attente = new Map(); const ecouteurs = [];
  ws.onmessage = ev => {
    const m = JSON.parse(ev.data);
    if (m.id && attente.has(m.id)) { const { ok, ko } = attente.get(m.id); attente.delete(m.id); m.error ? ko(new Error(m.error.message)) : ok(m.result); }
    else if (m.method) for (const f of ecouteurs) f(m);
  };
  const envoyer = (method, params = {}, sessionId) => new Promise((ok, ko) => { const i = ++id; attente.set(i, { ok, ko }); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
  const navigateur = {
    version: (await envoyer('Browser.getVersion')).product,
    envoyer, // commande vers une session quelconque (iframe d'un autre site, attachée par Target.setAutoAttach)
    async onglet() {
      const { targetId } = await envoyer('Target.createTarget', { url: 'about:blank' });
      const { sessionId } = await envoyer('Target.attachToTarget', { targetId, flatten: true });
      const evenements = [];
      ecouteurs.push(m => { if (m.sessionId === sessionId) evenements.push(m); });
      const s = (method, params) => envoyer(method, params, sessionId);
      return {
        s, evenements,
        attendre: (methode, ms = 15000) => new Promise((ok, ko) => {
          const debut = evenements.length; const t0 = Date.now();
          const tic = setInterval(() => {
            const e = evenements.slice(debut).find(x => x.method === methode);
            if (e) { clearInterval(tic); ok(e); } else if (Date.now() - t0 > ms) { clearInterval(tic); ko(new Error(`attente ${methode} dépassée`)); }
          }, 20);
        }),
        console: (expression) => s('Runtime.evaluate', { expression, replMode: true, awaitPromise: true, returnByValue: true }),
        fermer: () => envoyer('Target.closeTarget', { targetId }),
      };
    },
    async fermer() {
      const fin = new Promise(ok => p.once('exit', ok));
      await Promise.race([envoyer('Browser.close').catch(() => {}), new Promise(ok => setTimeout(ok, 2000))]);
      ws.close(); p.kill();
      await Promise.race([fin, new Promise(ok => setTimeout(ok, 5000))]);
      try { rmSync(profil, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch {}
    },
  };
  return navigateur;
}
