<template><main><h1>Accueil</h1>
<NuxtImg src="/une.jpg" format="webp" width="1200" height="600" sizes="100vw md:1200px"
  loading="eager" :preload="{ fetchPriority: 'high' }" />
<NuxtImg src="/une.jpg" format="webp" width="1200" height="600" loading="lazy" />
<NuxtLink to="/blog/a">Blog</NuxtLink></main></template>
