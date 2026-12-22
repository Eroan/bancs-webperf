// <ul data-liste>…</ul> <a href="?page=2" data-suite>Charger plus</a> <p role="status" data-etat></p>
document.querySelectorAll('a[data-suite]').forEach((lien) => {
  const liste = document.querySelector('[data-liste]');
  const etat = document.querySelector('[data-etat]');
  let enCours = false;

  lien.addEventListener('click', async (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;   // nouvel onglet : comportement du lien
    e.preventDefault();
    if (enCours) return;
    enCours = true;
    lien.setAttribute('aria-busy', 'true');
    try {
      const reponse = await fetch(lien.href);
      if (!reponse.ok) throw new Error(reponse.status);
      const page = new DOMParser().parseFromString(await reponse.text(), 'text/html');
      const ajouts = [...page.querySelectorAll('[data-liste] > *')];
      if (!ajouts.length) throw new Error('page sans élément');
      liste.append(...ajouts);
      history.replaceState(history.state, '', lien.href);
      etat.textContent = `${ajouts.length} éléments ajoutés, ${liste.children.length} affichés`;
      ajouts[0].querySelector('a, button')?.focus();                      // avant de retirer le lien, qui porte le focus
      const suite = page.querySelector('a[data-suite]');
      if (suite) lien.href = suite.getAttribute('href');
      else lien.remove();
    } catch {
      location.assign(lien.href);                                         // repli : la pagination ordinaire
    } finally {
      enCours = false;
      lien.removeAttribute('aria-busy');
    }
  });
});
