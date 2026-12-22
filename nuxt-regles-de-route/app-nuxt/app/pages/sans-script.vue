<script setup>
const { data } = await useFetch("/api/heure")
const n = ref(0)
</script>
<template><main><h1>sans-script</h1><p id="h">{{ data?.h }}</p><button @click="n++">{{ n }}</button></main></template>
