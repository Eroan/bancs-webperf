// Console de DevTools, page chargée et parcourue. Lecture seule.
(() => {
  const adresses = {
    'service compromis': /(^|\.)(polyfill\.io|bootcdn\.net|bootcss\.com|staticfile\.(net|org))\//,
    'service arrêté': /(^|\.)(addthis\.com|googleoptimize\.com)\/|apis\.google\.com\/js\/plusone\.js|google-analytics\.com\/(analytics|ga|urchin)\.js|xfbml\.customerchat/,
    'rustine sans objet': /\/(html5(?=(\.min)?\.js)|html5shiv|respond|picturefill|fastclick|webfont(loader)?|focus-visible|intersection-observer|ofi|object-fit-images|smoothscroll(-polyfill)?|es6-promise|modernizr|lazysizes)([-.][\w.-]*)?\.js/i,
  };
  const globales = { ga: 'loaded', addthis: '', google_optimize: '', html5: 'elements', respond: 'update', picturefill: '', FastClick: '', WebFont: 'load', objectFitImages: '', Modernizr: '', lazySizes: '' };
  const vus = new Set([...performance.getEntriesByType('resource').map((r) => r.name), ...[...document.querySelectorAll('script[src]')].map((s) => s.src)]);
  const lignes = [...vus].flatMap((u) => Object.entries(adresses).filter(([, m]) => m.test(u.replace(/^\w+:\/\//, ''))).map(([motif]) => ({ motif, trouvé: u })));
  for (const [nom, cle] of Object.entries(globales)) if (window[nom] && (!cle || window[nom][cle])) lignes.push({ motif: 'variable globale', trouvé: `window.${nom}` });
  console.table(lignes);
  return lignes.length;
})();
