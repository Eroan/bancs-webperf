// Banc fonctionnel : aucune durée mesurée. node banc.mjs brut/<série>.json (PHP en ligne de commande requis)
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { spawn } from 'node:child_process'; import { createRequire } from 'node:module';
import { chromium, firefox, webkit } from 'playwright';
const lire = (n) => fs.readFileSync(new URL(`./pages/${n}`, import.meta.url), 'utf8');
const axe = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const page = `<!doctype html><html lang="fr"><meta charset="utf-8"><title>x</title><style>${lire('envoi.css')}</style><main><h1>Dossier</h1>${lire('envoi.html')}
<div id="masques"><input type="file" id="n1" hidden><label for="n1">Choisir (hidden)</label><input type="file" id="n2" class="lecteur"><label for="n2">Choisir (masqué à l'œil)</label></div>
<input type="file" id="nu" accept=".pdf" aria-label="Champ nu"></main><script type="module">${lire('envoi.js')}</script></html>`;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'envoi-')); fs.mkdirSync(tmp + '/recus');
const png = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
const F = { 'a.pdf': '%PDF-1.4\n%%EOF', 'b.png': png, 'c.txt': 'texte', 'lourd.pdf': '%PDF-1.4\n' + 'x'.repeat(3 * 1048576), 'faux.jpg': '<?php echo 1;', 'grand.pdf': '%PDF-1.4\n' + 'x'.repeat(1.9 * 1048576) };
for (const [n, c] of Object.entries(F)) fs.writeFileSync(path.join(tmp, n), c);
const f = (...n) => n.map((x) => path.join(tmp, x));
fs.writeFileSync(tmp + '/index.php', `<?php require '${new URL('./pages/reception.php', import.meta.url).pathname}'; if (isset($_FILES['pieces'])) { header('Content-Type: application/json'); echo json_encode(recevoir($_FILES['pieces'], '${tmp}/recus'), JSON_UNESCAPED_UNICODE); } else { readfile('${tmp}/page.html'); }`);
fs.writeFileSync(tmp + '/page.html', page);
const php = spawn('php', ['-d', 'upload_max_filesize=2M', '-d', 'post_max_size=20M', '-S', '127.0.0.1:18979', '-t', tmp], { stdio: 'ignore' });
await new Promise((r) => setTimeout(r, 900));
async function moteur([nom, type, options]) {
  const nav = await type.launch({ headless: true, ...options }), r = { moteur: nom, version: nav.version() };
  const p = await (await nav.newContext()).newPage(); p.erreurs = []; p.on('pageerror', (e) => p.erreurs.push(e.message)); await p.goto('http://127.0.0.1:18979/');
  const etat = () => p.evaluate(() => ({ champ: [...pieces.files].map((x) => x.name), liste: [...document.querySelectorAll('.envoi-liste button')].map((b) => b.textContent), erreur: document.getElementById('pieces-erreur').textContent, etat: document.querySelector('.envoi-etat').textContent, invalide: pieces.getAttribute('aria-invalid') }));
  const c = p.locator('#pieces');
  await c.setInputFiles(f('a.pdf')); r.premier_choix = await etat();
  await c.setInputFiles(f('b.png')); r.second_choix_cumule = await etat();
  await c.setInputFiles(f('c.txt', 'lourd.pdf')); r.refuses = await etat();
  await p.click('text=Retirer a.pdf'); r.retrait = { ...(await etat()), focus: await p.evaluate(() => document.activeElement.textContent) };
  await p.click('text=Retirer b.png'); r.retrait_du_dernier = { ...(await etat()), focus: await p.evaluate(() => document.activeElement.id) };
  // champ nu, sans script : le second choix remplace le premier
  await p.evaluate(() => { nu.multiple = true; }); await p.setInputFiles('#nu', f('a.pdf')); await p.setInputFiles('#nu', f('b.png')); r.champ_nu_second_choix = await p.evaluate(() => [...nu.files].map((x) => x.name));
  // atteignable au clavier : focus() refusé sur un champ hidden, accepté sur un champ masqué à l'œil
  r.focus_possible = await p.evaluate(() => ({ hidden: (n1.focus(), document.activeElement === n1), masque_a_l_oeil: (n2.focus(), document.activeElement === n2) }));
  r.hauteur_zone = await c.evaluate((x) => Math.round(x.getBoundingClientRect().height));
  const [choix] = await Promise.all([p.waitForEvent('filechooser', { timeout: 4000 }).catch(() => null), c.click({ position: { x: 300, y: 12 } })]); r.clic_hors_du_bouton_ouvre = !!choix;
  await p.evaluate(() => document.getElementById('masques').remove());
  await p.addScriptTag({ content: axe }); r.axe = await p.evaluate(async () => (await axe.run('.envoi')).violations.map((v) => v.id));
  if (nom === 'Chrome') { // dépôt réel synthétisé par CDP, impossible ailleurs
    const cdp = await p.context().newCDPSession(p);
    const deposer = async (sel, ...n) => { const b = await p.locator(sel).boundingBox(), x = b.x + b.width / 2, y = b.y + b.height / 2, data = { items: [], files: f(...n), dragOperationsMask: 1 }; for (const type of ['dragEnter', 'dragOver', 'drop']) await cdp.send('Input.dispatchDragEvent', { type, x, y, data }); await p.waitForTimeout(150); };
    await deposer('#pieces', 'a.pdf', 'c.txt'); r.depot_sur_le_champ = await etat();
    await p.evaluate(() => { nu.value = ''; nu.multiple = true; }); await deposer('#nu', 'c.txt'); r.depot_hors_accept_sur_champ_nu = await p.evaluate(() => [...nu.files].map((x) => x.name));
  } else await c.setInputFiles(f('a.pdf'));
  await Promise.all([p.waitForNavigation(), p.click('text=Envoyer')]); r.reception = JSON.parse(await p.evaluate(() => document.body.innerText.match(/\[.*\]/s)[0])).map((x) => x.refus ?? x.nom.replace(/^[0-9a-f]{32}/, '<32 hexa>'));
  await p.goto('http://127.0.0.1:18979/'); await Promise.all([p.waitForNavigation(), p.click('text=Envoyer')]); r.envoi_sans_fichier = JSON.parse((await p.evaluate(() => document.body.innerText)).match(/\[.*\]/s)[0]);
  // progression : XMLHttpRequest, seul à donner l'avancement de l'envoi
  await p.goto('http://127.0.0.1:18979/'); await p.setInputFiles('#pieces', f('grand.pdf')); await p.addScriptTag({ content: lire('progression.js') + ';window.envoyer = envoyer;' });
  r.progression = await p.evaluate(async () => { const barre = document.createElement('progress'); const recu = JSON.parse(await envoyer(document.querySelector('.envoi'), barre)); return { complete: barre.value === barre.max && barre.max > 1900000, recus: recu.length }; });
  r.erreurs = p.erreurs.length; await nav.close(); return r;
}
const M = await Promise.all([['Chrome', chromium, { channel: 'chrome' }], ['Firefox', firefox, {}], ['WebKit', webkit, {}]].map(moteur));
// réception seule, sans navigateur : contenus trompeurs
const envoyer = async (...n) => { const d = new FormData(); for (const x of n) d.append('pieces[]', new Blob([F[x]]), x); const t = await (await fetch('http://127.0.0.1:18979/', { method: 'POST', body: d })).text(); return JSON.parse(t.slice(t.indexOf('['))).map((x) => x.refus ?? x.nom.replace(/^[0-9a-f]{32}/, '<32 hexa>')); };
M[0].php_png = await envoyer('b.png'); M[0].php_code_nomme_jpg = await envoyer('faux.jpg'); M[0].php_trop_lourd = await envoyer('lourd.pdf'); 
php.kill(); fs.rmSync(tmp, { recursive: true });
fs.mkdirSync('brut', { recursive: true }); fs.writeFileSync(process.argv[2], JSON.stringify({ date: new Date().toISOString().slice(0, 10), moteurs: M }, null, 1));
