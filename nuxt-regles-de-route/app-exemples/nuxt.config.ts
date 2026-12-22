export default defineNuxtConfig({
  compatibilityDate: '2026-12-01',
  telemetry: false,
  modules: ['@nuxt/image', '@nuxt/fonts'],
  hooks: process.env.BANC_MANIFEST ? { 'build:manifest'(manifest) { for (const chunk of Object.values(manifest)) chunk.prefetch = false } } : {},
  routeRules: {
    '/': { prerender: true },
    '/blog/**': { prerender: true },
    '/produits/**': { swr: 3600 },
    '/compte/**': { ssr: false },
  },
})
