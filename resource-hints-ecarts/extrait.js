const origines = new Set(performance.getEntriesByType('resource').map(e => new URL(e.name).origin));
({
  preloadSansAs: [...document.querySelectorAll('link[rel=preload]:not([as])')].map(l => l.href),
  sansCrossorigin: [...document.querySelectorAll('link[rel=preload][as=font]:not([crossorigin]), link[rel=preconnect]:not([crossorigin])')].map(l => l.href),
  nbPreconnect: document.querySelectorAll('link[rel=preconnect]').length,
  scriptsPrecharges: [...document.querySelectorAll('link[rel=preload][as=script]')].flatMap(l => [...document.scripts]
    .filter(s => s.src === l.href && (s.type === 'module' || ((s.async || s.defer) && s.fetchPriority !== 'low')))
    .map(s => (s.type === 'module' ? 'module, modulepreload attendu : ' : 'async ou defer : ') + s.src)),
  indicesInutiles: [...document.querySelectorAll('link[rel=preconnect], link[rel=dns-prefetch]')]
    .filter(l => !origines.has(new URL(l.href).origin)).map(l => l.href),
})
