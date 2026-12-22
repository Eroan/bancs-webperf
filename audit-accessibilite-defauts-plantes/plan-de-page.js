(() => {
  const visibles = (s) => [...document.querySelectorAll(s)].filter((e) => e.checkVisibility());
  const niveau = (e) => Number(e.getAttribute('aria-level') || e.tagName[1] || 2);
  let avant = 0;
  const plan = visibles('h1,h2,h3,h4,h5,h6,[role="heading"]').map((e) => {
    const n = niveau(e), saut = n > avant + 1; avant = n;
    return `${'  '.repeat(n - 1)}h${n} ${e.textContent.trim().replace(/\s+/g, ' ') || '(vide)'}${saut ? '  <- saut de niveau' : ''}`;
  });
  return [`titre : ${document.title || '(absent)'}`, `langue : ${document.documentElement.lang || '(absente)'}`,
    `h1 : ${visibles('h1').length}`, `main visibles : ${visibles('main,[role="main"]').length}`,
    `nav sans nom : ${visibles('nav').filter((e) => !e.ariaLabel && !e.getAttribute('aria-labelledby')).length} sur ${visibles('nav').length}`, ...plan].join('\n');
})()
