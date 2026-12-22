function yieldToMain() {
  return globalThis.scheduler?.yield?.() ?? new Promise((suite) => setTimeout(suite, 0));
}

async function parMorceaux(elements, traiter, budget = 16) {
  let debut = performance.now();
  for (const element of elements) {
    traiter(element);
    if (performance.now() - debut >= budget) {
      await yieldToMain();
      debut = performance.now();
    }
  }
}
