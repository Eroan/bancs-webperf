// Délai entre une interaction et l'affichage du plus grand contenu qu'elle a
// produit dans une zone donnée (Chromium 151+). Une valeur par interaction.
const zone = document.querySelector('#resultats');
const affichages = new Map(); // interactionId → ms depuis l'interaction
new PerformanceObserver((liste) => {
  for (const e of liste.getEntries()) {
    const el = e.largestContentfulPaint.element;
    if (el && zone.contains(el)) affichages.set(e.interactionId, Math.round(e.duration));
  }
}).observe({ type: 'interaction-contentful-paint', buffered: true });
