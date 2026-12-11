// Écouteurs de chaque cas, posés par un script defer (comme un script de thème ou d'extension en pied de page).
// Témoins d'entrée : mousedown, keydown et focusin en capture sur window, pour tous les cas.
(function () {
  const j = (x) => window.__j.push(x);
  const cas = window.__cas;
  const $ = (s) => document.querySelector(s);
  const html = document.documentElement;
  window.addEventListener('mousedown', () => j('temoin-mousedown'), true);
  window.addEventListener('pointerdown', () => j('temoin-pointerdown'), true);
  window.addEventListener('keydown', () => j('temoin-keydown'), true);
  window.addEventListener('focusin', () => j('temoin-focusin'), true);

  // Racines fantômes (tous les cas, pour une page identique)
  for (const [id, mode] of [['#hote-ouvert', 'open'], ['#hote-ferme', 'closed']]) {
    const racine = $(id).attachShadow({ mode });
    racine.innerHTML = `<button id="interne" style="display:block;width:160px;height:32px">bouton ${mode}</button>`;
    window['__racine_' + mode] = racine;   // gardée pour viser le bouton interne d'une racine fermée
  }

  const nom = (n) => n === window ? 'window' : n === document ? 'document' : n === html ? 'html'
    : n === document.body ? 'body' : n && n.id ? n.id : n && n.nodeName ? n.nodeName.toLowerCase() : String(n);

  if (cas === 'ordre-phases') {
    const cible = $('#cible');
    cible.addEventListener('click', () => j('cible-b'));          // remontée inscrite AVANT la capture
    cible.addEventListener('click', () => j('cible-c'), true);
    for (const n of [window, document, html, document.body, $('#parent')]) {
      n.addEventListener('click', () => j(nom(n) + '-c'), true);
      n.addEventListener('click', () => j(nom(n) + '-b'));
    }
  }
  if (cas === 'ordre-inscription') {
    document.addEventListener('click', () => j('B'));
    html.addEventListener('click', () => j('H'));
  }
  if (cas === 'stop-html') {
    document.addEventListener('click', () => j('document-c'), true);
    document.addEventListener('click', () => j('document-b'));
    window.addEventListener('click', () => j('window-b'));
    html.addEventListener('click', (e) => { j('html-b'); e.stopPropagation(); });
  }
  if (cas === 'stop-immediat' || cas === 'stop-simple-meme-noeud') {
    html.addEventListener('click', (e) => {
      j('html-1');
      if (cas === 'stop-immediat') e.stopImmediatePropagation(); else e.stopPropagation();
    });
    html.addEventListener('click', () => j('html-2'));
    document.addEventListener('click', () => j('document-b'));
  }
  if (cas === 'ajout-pendant-envoi') {
    document.addEventListener('click', (e) => {
      j('document-c');
      $('#cible').addEventListener('click', () => j('ajoute-cible'));
      document.addEventListener('click', () => j('ajoute-document-c'), true);
      document.addEventListener('click', () => j('ajoute-document-b'));
    }, { capture: true, once: true });
  }
  if (cas === 'annule-par-ancetre' || cas === 'temoin-navigation') {
    if (cas === 'annule-par-ancetre') $('#parent').addEventListener('click', (e) => { if (e.target.closest('a')) { e.preventDefault(); j('parent-annule'); } });
    html.addEventListener('click', (e) => j('html-defaultPrevented-' + e.defaultPrevented));
  }
  if (['clic-milieu', 'clic-ctrl-meta', 'clic-maj', 'entree-lien', 'espace-lien', 'bouton-desactive', 'span-bouton-desactive'].includes(cas)) {
    document.addEventListener('click', (e) => {
      e.preventDefault();
      j({ type: 'click', cible: nom(e.target), button: e.button, detail: e.detail, ctrl: e.ctrlKey, meta: e.metaKey, shift: e.shiftKey, trusted: e.isTrusted });
    }, true);
    document.addEventListener('auxclick', (e) => {
      e.preventDefault();
      j({ type: 'auxclick', cible: nom(e.target), button: e.button, trusted: e.isTrusted });
    }, true);
  }
  if (cas === 'focus-ne-remonte-pas') {
    document.addEventListener('focus', (e) => j('focus-b:' + nom(e.target)));
    document.addEventListener('focusin', (e) => j('focusin-b:' + nom(e.target)));
    document.addEventListener('focus', (e) => { if (e.target.id === 'champ') j('focus-c'); }, true);
  }
  if (cas === 'shadow-ouvert' || cas === 'shadow-ferme') {
    document.addEventListener('click', (e) => {
      const p = e.composedPath();
      j({ target: nom(e.target), chemin0: nom(p[0]) });
    });
  }
  if (cas === 'lien-svg') {
    document.addEventListener('click', (e) => {
      e.preventDefault();
      const lien = e.target.closest('a[href]');
      let url = 'pas d\'erreur';
      try { new URL(lien.href); } catch (err) { url = 'lève ' + err.name; }
      j({ cible: nom(e.target), trouve: lien ? nom(lien) : null, typeHref: lien ? typeof lien.href : null, url, attr: lien ? lien.getAttribute('href') : null });
    });
  }
  if (cas === 'lien-ajoute') {
    html.addEventListener('click', (e) => {
      const lien = e.target.closest('a[href]');
      if (lien) { e.preventDefault(); j('delegue-' + (lien.id || 'sans-id')); }
    });
    window.addEventListener('load', () => {
      setTimeout(() => { $('#tardif').innerHTML = '<a id="lien-tardif" href="/tardif">lien ajouté</a>'; j('insere'); }, 50);
    });
  }
})();
