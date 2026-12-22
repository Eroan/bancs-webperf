[...document.querySelectorAll('table:not([role="presentation"], [role="none"])')].map((t) => ({
  titre: document.getElementById(t.getAttribute('aria-labelledby'))?.textContent.trim()
    || t.getAttribute('aria-label') || t.caption?.textContent.trim() || '(sans titre)',
  entetes: t.querySelectorAll('th').length,
  sansScope: t.querySelectorAll('th:not([scope], [id])').length,
  fusionnees: t.querySelectorAll('[rowspan], [colspan]').length,
  affichage: getComputedStyle(t).display,
}))
