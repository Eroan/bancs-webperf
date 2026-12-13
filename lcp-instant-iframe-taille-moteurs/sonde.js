// Sonde posée en ligne en tête de chaque document du banc : entrées LCP et paint, champs d'instant compris.
window.__lcp = []; window.__paint = []; window.__erreurs = [];
addEventListener('error', (e) => window.__erreurs.push(String(e.message || e.type)));
(function () {
  var champ = function (e, nom) { return (nom in e) ? e[nom] : 'absent'; };
  try {
    new PerformanceObserver(function (liste) {
      liste.getEntries().forEach(function (e) {
        window.__lcp.push({
          startTime: e.startTime, renderTime: e.renderTime, loadTime: e.loadTime,
          paintTime: champ(e, 'paintTime'), presentationTime: champ(e, 'presentationTime'),
          size: e.size, el: e.element ? e.element.tagName + '#' + e.element.id : null, url: e.url || ''
        });
      });
    }).observe({ type: 'largest-contentful-paint', buffered: true });
  } catch (err) { window.__erreurs.push('lcp: ' + err); }
  try {
    new PerformanceObserver(function (liste) {
      liste.getEntries().forEach(function (e) {
        window.__paint.push({ name: e.name, startTime: e.startTime, paintTime: champ(e, 'paintTime'), presentationTime: champ(e, 'presentationTime') });
      });
    }).observe({ type: 'paint', buffered: true });
  } catch (err) { window.__erreurs.push('paint: ' + err); }
})();
