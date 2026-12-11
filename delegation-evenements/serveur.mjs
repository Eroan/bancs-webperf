// Serveur du banc : page, script des cas, page cible de navigation, 404 pour l'image absente.
import http from 'node:http';
import { readFileSync } from 'node:fs';

export function demarrer() {
  const journal = [];
  const serveur = http.createServer((req, res) => {
    const chemin = req.url.split('?')[0];
    journal.push({ t: Date.now(), url: req.url });
    const envoyer = (code, type, corps) => { res.writeHead(code, { 'content-type': type, 'cache-control': 'no-store' }); res.end(corps); };
    if (chemin === '/__banc') return envoyer(200, 'text/plain', 'banc-delegation-evenements');
    if (chemin === '/page.html') return envoyer(200, 'text/html; charset=utf-8', readFileSync(new URL('./www/page.html', import.meta.url)));
    if (chemin === '/cas.js') return envoyer(200, 'text/javascript; charset=utf-8', readFileSync(new URL('./www/cas.js', import.meta.url)));
    if (['/autre', '/svg', '/tardif'].includes(chemin)) return envoyer(200, 'text/html; charset=utf-8', `<!DOCTYPE html><title>${chemin}</title><p>page ${chemin}`);
    return envoyer(404, 'text/plain', 'absent');
  });
  return new Promise((ok) => serveur.listen(0, '127.0.0.1', () => ok({ serveur, port: serveur.address().port, journal })));
}
