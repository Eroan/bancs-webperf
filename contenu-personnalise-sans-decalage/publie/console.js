new PerformanceObserver((liste) => {
  for (const e of liste.getEntries()) {
    if (!e.hadRecentInput) console.log('décalage', e.value.toFixed(3), e.sources.map((s) => s.node));
  }
}).observe({ type: 'layout-shift', buffered: true });
