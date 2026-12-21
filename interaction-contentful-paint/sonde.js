// Sonde en tête de page : journal des entrées ICP, event, soft-navigation, LCP, et des défilements.
window.__j = { icp: [], ev: [], sn: [], lcp: [], scroll: [], erreurs: [] };
(function () {
  var el = function (n) { return n ? n.tagName + (n.id ? '#' + n.id : '') : null; };
  var obs = function (type, f, plus) {
    try { new PerformanceObserver(function (l) { l.getEntries().forEach(function (e) { f(e); }); }).observe(Object.assign({ type: type, buffered: true }, plus || {})); }
    catch (x) { window.__j.erreurs.push(type + ' : ' + x); }
  };
  obs('interaction-contentful-paint', function (e) {
    var l = e.largestContentfulPaint;
    window.__j.icp.push({ name: e.name, startTime: e.startTime, duration: e.duration, interactionId: e.interactionId,
      paintTime: e.paintTime, presentationTime: e.presentationTime, navigationId: e.navigationId,
      lcp: l ? { el: el(l.element), size: l.size, url: l.url, renderTime: l.renderTime } : null });
  });
  obs('event', function (e) {
    if (e.interactionId) window.__j.ev.push({ name: e.name, startTime: e.startTime, duration: e.duration, interactionId: e.interactionId, cible: el(e.target) });
  }, { durationThreshold: 16 });
  obs('soft-navigation', function (e) {
    var g = e.getLargestInteractionContentfulPaint ? e.getLargestInteractionContentfulPaint() : null;
    window.__j.sn.push({ name: e.name, startTime: e.startTime, interactionId: e.interactionId, navigationId: e.navigationId,
      plusGrande: g ? { interactionId: g.interactionId, el: g.largestContentfulPaint ? el(g.largestContentfulPaint.element) : null } : null });
  });
  obs('largest-contentful-paint', function (e) { window.__j.lcp.push({ startTime: e.startTime, el: el(e.element), size: e.size }); });
  addEventListener('scroll', function (e) { window.__j.scroll.push({ t: performance.now(), isTrusted: e.isTrusted, y: scrollY }); }, { passive: true });
})();
