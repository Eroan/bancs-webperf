const envoyer = (formulaire, barre) => new Promise((fini, echec) => {
  const x = new XMLHttpRequest();
  x.upload.addEventListener('progress', (e) => { if (e.lengthComputable) { barre.max = e.total; barre.value = e.loaded; } });
  x.addEventListener('load', () => (x.status < 400 ? fini(x.response) : echec(new Error(`HTTP ${x.status}`))));
  x.addEventListener('error', () => echec(new Error('connexion interrompue')));
  x.open(formulaire.method, formulaire.action);
  x.send(new FormData(formulaire));
});
