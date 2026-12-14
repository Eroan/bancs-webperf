// Client CDP sans dépendance (WebSocket natif de Node 22+) : Chrome stable SANS FENÊTRE (--headless=new),
// profil jetable, port lu dans DevToolsActivePort. Chaque page s'ouvre dans un contexte de navigation neuf.
// Aucun Runtime.enable ni Log.enable : Runtime.evaluate fonctionne sans eux (surcoût du pilote évité).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

export const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
export const dormir = (ms) => new Promise((r) => setTimeout(r, ms));

export async function lancer() {
  const profil = fs.mkdtempSync(path.join(os.tmpdir(), 'banc-rti-'));
  const proc = spawn(CHROME, ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profil}`,
    '--no-first-run', '--no-default-browser-check', '--window-size=1280,900', 'about:blank'], { stdio: 'ignore' });
  let port;
  for (let i = 0; i < 100 && !port; i++) {
    await dormir(100);
    try { port = fs.readFileSync(path.join(profil, 'DevToolsActivePort'), 'utf8').split('\n')[0]; } catch {}
  }
  if (!port) { proc.kill(); throw new Error('Chrome : DevToolsActivePort absent après 10 s'); }
  const version = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json();
  const ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((ok, ko) => { ws.addEventListener('open', ok, { once: true }); ws.addEventListener('error', ko, { once: true }); });
  let id = 0;
  const attente = new Map();
  const ecoute = [];
  ws.addEventListener('message', ({ data }) => {
    const m = JSON.parse(data);
    if (m.id && attente.has(m.id)) {
      const { ok, ko } = attente.get(m.id); attente.delete(m.id);
      m.error ? ko(new Error(`${m.error.message} (${m.error.code})`)) : ok(m.result);
    } else if (m.method) for (const f of ecoute) f(m);
  });
  const envoyer = (method, params = {}, sessionId) => new Promise((ok, ko) => {
    attente.set(++id, { ok, ko });
    ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
  });
  async function nouvellePage() {
    const { browserContextId } = await envoyer('Target.createBrowserContext', { disposeOnDetach: true });
    const { targetId } = await envoyer('Target.createTarget', { url: 'about:blank', browserContextId });
    const { sessionId } = await envoyer('Target.attachToTarget', { targetId, flatten: true });
    const page = {
      envoyer: (method, params) => envoyer(method, params, sessionId),
      sur: (method, f) => ecoute.push((m) => { if (m.sessionId === sessionId && m.method === method) f(m.params); }),
      async evaluer(expression) {
        const r = await envoyer('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, sessionId);
        if (r.exceptionDetails) throw new Error(`évaluation : ${r.exceptionDetails.exception?.description || r.exceptionDetails.text}`);
        return r.result.value;
      },
      async fermer() { await envoyer('Target.closeTarget', { targetId }).catch(() => {}); await envoyer('Target.disposeBrowserContext', { browserContextId }).catch(() => {}); },
    };
    return page;
  }
  async function fermer() {
    try { ws.close(); } catch {}
    proc.kill();
    await dormir(300);
    fs.rmSync(profil, { recursive: true, force: true });
  }
  return { version: version.Browser, userAgent: version['User-Agent'], nouvellePage, fermer };
}

// Attend une condition évaluée dans la page (sondage toutes les 50 ms), délai borné.
export async function attendre(page, expression, delai = 30000) {
  const fin = Date.now() + delai;
  while (Date.now() < fin) {
    if (await page.evaluer(expression).catch(() => false)) return true;
    await dormir(50);
  }
  return false;
}
