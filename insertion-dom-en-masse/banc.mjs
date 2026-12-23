import * as pw from 'playwright'; import http from 'node:http'; import { writeFileSync, mkdirSync } from 'node:fs';
const N = +(process.argv[2] || 5); mkdirSync('brut', { recursive: true });
const page = `<!doctype html><meta charset=utf-8><title>b</title><style>body{font:16px/1.4 sans-serif}#l{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.c{border:1px solid #ccc;padding:12px;border-radius:8px}.c h3{margin:0 0 8px;font-size:18px}.p{color:#555}.b{padding:8px 12px}</style><button id=ex>x</button><div id=l></div>
<template id=t><article class=c><h3><a></a></h3><p class=p></p><ul><li></li><li></li></ul><button class=b>Ajouter</button></article></template>`;
const srv = http.createServer((q, r) => { r.writeHead(200, { 'content-type': 'text/html', 'cross-origin-opener-policy': 'same-origin', 'cross-origin-embedder-policy': 'require-corp' }); r.end(page); }).listen(0, '127.0.0.1'); await new Promise((r) => srv.on('listening', r));
const url = `http://127.0.0.1:${srv.address().port}/`;
/* chaque cas : temps du script, puis style et mise en page forcés une fois à la fin */
const mesure = ([cas, n]) => {
  const D = Array.from({ length: n }, (_, i) => ({ u: '/p/' + i, n: 'Produit ' + i, p: (i * 1.37).toFixed(2) + ' €', a: 'Taille ' + i % 7, b: 'Stock ' + i % 90 })); const l = document.getElementById('l'); const tpl = document.getElementById('t').content.firstElementChild;
  const h = (d) => `<article class=c><h3><a href="${d.u}">${d.n}</a></h3><p class=p>${d.p}</p><ul><li>${d.a}</li><li>${d.b}</li></ul><button class=b>Ajouter</button></article>`;
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  const cree = (d) => { const a = el('article', 'c'), h3 = el('h3'), k = el('a', '', d.n), u = el('ul'); k.href = d.u; h3.append(k); u.append(el('li', '', d.a), el('li', '', d.b)); a.append(h3, el('p', 'p', d.p), u, el('button', 'b', 'Ajouter')); return a; };
  const clone = (d) => { const a = tpl.cloneNode(true), k = a.firstElementChild.firstElementChild, p = a.children[1], u = a.children[2]; k.href = d.u; k.textContent = d.n; p.textContent = d.p; u.children[0].textContent = d.a; u.children[1].textContent = d.b; return a; };
  const C = {
    'innerHTML, une seule chaîne': () => { l.innerHTML = D.map(h).join(''); },
    'insertAdjacentHTML, une seule chaîne': () => { l.insertAdjacentHTML('beforeend', D.map(h).join('')); },
    'insertAdjacentHTML à chaque carte': () => { for (const d of D) l.insertAdjacentHTML('beforeend', h(d)); },
    'innerHTML += à chaque carte': () => { for (const d of D) l.innerHTML += h(d); },
    'createElement, ajout direct à chaque carte': () => { for (const d of D) l.append(cree(d)); },
    'createElement, DocumentFragment': () => { const f = document.createDocumentFragment(); for (const d of D) f.append(cree(d)); l.append(f); },
    'template cloné, ajout direct à chaque carte': () => { for (const d of D) l.append(clone(d)); },
    'template cloné, DocumentFragment': () => { const f = document.createDocumentFragment(); for (const d of D) f.append(clone(d)); l.append(f); },
    'template cloné, replaceChildren(...)': () => { l.replaceChildren(...D.map(clone)); },
    'template cloné, hauteur lue à chaque carte': () => { let s = 0; for (const d of D) { l.append(clone(d)); s += l.offsetHeight; } return s; } };
  document.body.offsetHeight; const a = performance.now(); C[cas](); const b = performance.now(); const ht = l.offsetHeight; const c = performance.now(); return { script: b - a, rendu: c - b, cartes: l.children.length, liens: l.querySelectorAll('a[href]').length, ht, iso: crossOriginIsolated }; };
const CAS = ['innerHTML, une seule chaîne', 'insertAdjacentHTML, une seule chaîne', 'insertAdjacentHTML à chaque carte', 'innerHTML += à chaque carte', 'createElement, ajout direct à chaque carte', 'createElement, DocumentFragment', 'template cloné, ajout direct à chaque carte', 'template cloné, DocumentFragment', 'template cloné, replaceChildren(...)', 'template cloné, hauteur lue à chaque carte'];
const out = [], ver = {}, pertes = {};
for (const [nom, type, opt] of [['chrome', pw.chromium, { channel: 'chrome' }], ['firefox', pw.firefox, {}], ['webkit', pw.webkit, {}]]) {
  const b = await type.launch({ headless: true, ...opt }); ver[nom] = b.version();
  const joue = async (cas, n, taux) => { const g = await b.newPage(); if (taux > 1) { const s = await g.context().newCDPSession(g); await s.send('Emulation.setCPUThrottlingRate', { rate: taux }); } await g.goto(url); const r = await g.evaluate(mesure, [cas, n]); await g.close(); return r; };
  for (let p = 0; p <= N; p++) for (const cas of p % 2 ? CAS : [...CAS].reverse()) { const n = 1000; const lent = cas.startsWith('innerHTML +='); if (lent && (p === 0 || p > 3)) continue; const t0 = Date.now(); const r = await joue(cas, n, 1); if (p) out.push({ nom, cas, n, taux: 1, ...r }); if (nom === 'chrome' && (lent ? p === 1 : p > 0 && p <= 3)) out.push({ nom, cas, n, taux: 4, ...await joue(cas, n, 4) }); if (p && p <= 3) out.push({ nom, cas, n: 24, taux: 1, ...await joue(cas, 24, 1) }); if (process.env.CHRONO) console.error(nom, p, cas, Date.now() - t0); }
  const g = await b.newPage(); await g.goto(url); /* ce que innerHTML += détruit : écouteur, saisie, focus */
  pertes[nom] = await g.evaluate(() => { const l = document.getElementById('l'); const f = (ajoute) => { l.innerHTML = '<input id=s><button id=q>ok</button>'; let n = 0; document.getElementById('q').addEventListener('click', () => n++); const s = document.getElementById('s'); s.value = 'saisi'; s.focus(); ajoute(); document.getElementById('q').click(); return { clics: n, saisie: document.getElementById('s').value, focus: document.activeElement.id || 'aucun' }; };
    return { plus: f(() => { l.innerHTML += '<p>x</p>'; }), adjacent: f(() => { l.insertAdjacentHTML('beforeend', '<p>x</p>'); }) }; }); await b.close(); }
writeFileSync('brut/mesures.json', JSON.stringify({ ver, out, pertes })); srv.close(); console.log(out.length);
