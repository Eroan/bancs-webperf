// À charger en type="module" : exécuté après l'analyse du HTML, jamais bloquant.
for (const bloc of document.querySelectorAll('.partage')) {
  const url = document.querySelector('link[rel="canonical"]')?.href || location.href;
  const donnees = { title: document.title, url };
  const natif = bloc.querySelector('.partage-natif');
  const copier = bloc.querySelector('.partage-copier');
  const champ = bloc.querySelector('.partage-champ');
  const etat = bloc.querySelector('.partage-etat');

  // Dernier recours : l'adresse sélectionnée dans un champ, à copier à la main.
  const montrerAdresse = () => {
    const saisie = champ.querySelector('input');
    saisie.value = url;
    champ.hidden = false;
    saisie.select();
    etat.textContent = 'Copiez l’adresse affichée.';
  };

  if (navigator.canShare?.(donnees)) {
    natif.hidden = false;
    natif.addEventListener('click', async () => {
      try {
        await navigator.share(donnees); // premier appel du clic : aucun await avant
      } catch (erreur) {
        // AbortError : le visiteur a fermé le panneau. InvalidStateError : panneau déjà ouvert.
        if (!['AbortError', 'InvalidStateError'].includes(erreur.name)) montrerAdresse();
      }
    });
  }

  copier.hidden = false;
  copier.addEventListener('click', async () => {
    etat.textContent = '';
    try {
      await navigator.clipboard.writeText(url);
      champ.hidden = true;
      etat.textContent = 'Lien copié.';
    } catch {
      montrerAdresse(); // refus du navigateur, ou page servie en HTTP
    }
  });
}
