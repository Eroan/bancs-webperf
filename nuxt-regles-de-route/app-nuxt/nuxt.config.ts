export default defineNuxtConfig({
  compatibilityDate: '2026-12-01',
  telemetry: false,
  routeRules: {
    '/prerendu': { prerender: true },
    '/swr': { swr: 5 },
    '/isr': { isr: 5 },
    '/client': { ssr: false },
    '/sans-script': { noScripts: true },
    '/entetes': { headers: { 'cache-control': 'public, max-age=0, s-maxage=300' } }
  }
})
