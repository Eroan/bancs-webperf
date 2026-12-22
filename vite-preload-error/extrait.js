addEventListener('vite:preloadError', (evenement) => {
  const derniere = Number(sessionStorage.getItem('morceau-recharge'));
  if (Date.now() - derniere < 60_000) return;        // déjà rechargé : l'erreur remonte à l'interface
  sessionStorage.setItem('morceau-recharge', Date.now());
  evenement.preventDefault();
  location.reload();
});
