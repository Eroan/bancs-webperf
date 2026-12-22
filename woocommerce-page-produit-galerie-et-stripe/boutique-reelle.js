// Collé dans la console, sur la fiche produit d'une boutique réelle (rien n'est modifié sur le site).
// Charge la même fiche dans un cadre de 412 x 800, une fois sans et une fois avec la règle d'opacité, douze passages en alternance.
// Témoin : dans les deux cas une feuille est ajoutée au même instant ; sans la règle, elle ne vise rien.
window.resultats = [];
const nom = (u) => (u || '').split('?')[0].split('/').pop();
const passe = (regle) => new Promise((fin) => {
  const f = document.createElement('iframe');
  f.style.cssText = 'position:fixed;left:0;top:0;width:412px;height:800px;z-index:999999;background:#fff';
  document.body.appendChild(f);
  const vide = f.contentWindow.document;
  const r = { regle, lcp: [], galerieLue: null, visible: null };
  let w = null;
  f.src = location.pathname;
  const guetter = () => {
    const d = f.contentDocument;
    if (!w && d && d !== vide && d.documentElement) {
      w = f.contentWindow;
      const s = d.createElement('style');
      s.textContent = (regle ? '.woocommerce-product-gallery' : '.temoin-inerte') + '{opacity:1 !important}';
      d.documentElement.appendChild(s);
      new w.PerformanceObserver((l) => { for (const e of l.getEntries()) r.lcp.push([Math.round(e.startTime), nom(e.url)]); })
        .observe({ type: 'largest-contentful-paint', buffered: true });
      const suivre = () => {
        const g = w.document.querySelector('.woocommerce-product-gallery');
        if (g && r.galerieLue === null) r.galerieLue = Math.round(w.performance.now());
        if (g && parseFloat(w.getComputedStyle(g).opacity) >= 0.99) { r.visible = Math.round(w.performance.now()); return; }
        w.requestAnimationFrame(suivre);
      };
      w.requestAnimationFrame(suivre);
    }
    if (!w) setTimeout(guetter, 2);
  };
  guetter();
  setTimeout(() => { f.remove(); window.resultats.push(r); fin(); }, 7000);
});
(async () => { for (let n = 0; n < 12; n++) await passe(n % 2 === 1); console.table(window.resultats); })();
