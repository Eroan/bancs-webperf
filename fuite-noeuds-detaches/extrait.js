function ouvrirFenetre(fenetre) {
  const fin = new AbortController();
  addEventListener('resize', () => replacer(fenetre), { signal: fin.signal });
  addEventListener('keydown', (e) => e.key === 'Escape' && fermer(), { signal: fin.signal });
  const minuteur = setInterval(() => actualiser(fenetre), 1000);
  function fermer() {
    fin.abort();                // retire tous les écouteurs du composant
    clearInterval(minuteur);
    fenetre.remove();
  }
  return fermer;
}
