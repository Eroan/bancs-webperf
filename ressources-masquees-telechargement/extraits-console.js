// part du DOM dans des blocs en display: none
console.log((() => {
  const exclus = 'script, style, template, noscript, link, meta, svg, dialog';
  const els = [...document.body.querySelectorAll('*')].filter(e => !e.closest(exclus));
  const masque = e => { for (; e && e !== document.body; e = e.parentElement) if (getComputedStyle(e).display === 'none') return true; return false; };
  const n = els.filter(masque).length;
  return `${n} / ${els.length} éléments masqués (${Math.round(100 * n / els.length)} %) à ${innerWidth} px`;
})());
// images et iframes masquées, déjà chargées
console.log([...document.images].filter(i => i.complete && i.naturalWidth && i.loading !== 'lazy' && !i.checkVisibility()).map(i => i.currentSrc));
console.log([...document.querySelectorAll('iframe')].filter(f => f.loading !== 'lazy' && !f.checkVisibility()).map(f => f.src));
