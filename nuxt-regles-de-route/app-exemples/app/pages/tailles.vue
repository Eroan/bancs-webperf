<template><main><h1>Tailles</h1>
<NuxtImg src="/une.jpg" format="webp" width="1200" height="600" sizes="sm:100vw md:1200px" />
<NuxtImg src="/une.jpg" format="webp" width="1200" height="600" sizes="sm:100vw md:1200px" loading="eager" :preload="{ fetchPriority: 'high' }" />
<NuxtImg src="/une.jpg" format="webp" width="1200" height="600" sizes="100vw sm:50vw md:400px" /></main></template>
