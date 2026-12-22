for (const champ of document.querySelectorAll('.envoi input[type="file"][data-max-octets]')) {
  const zone = champ.form;
  const erreur = zone.querySelector('.envoi-erreur');
  const liste = zone.querySelector('.envoi-liste');
  const etat = zone.querySelector('.envoi-etat');
  const types = champ.accept.split(',').map((t) => t.trim().toLowerCase());
  const taille = (o) => `${(o / 1048576).toLocaleString('fr', { maximumFractionDigits: 1 })} Mo`;
  let gardes = [];

  champ.addEventListener('change', () => {
    const refus = [];
    for (const f of champ.files) {
      if (gardes.some((g) => g.name === f.name && g.size === f.size && g.lastModified === f.lastModified)) continue;
      if (!types.some((t) => f.name.toLowerCase().endsWith(t))) refus.push(`${f.name} : format refusé.`);
      else if (f.size > champ.dataset.maxOctets) refus.push(`${f.name} : ${taille(f.size)}, trop lourd.`);
      else if (gardes.length >= champ.dataset.maxFichiers) refus.push(`${f.name} : nombre maximal atteint.`);
      else gardes.push(f);
    }
    appliquer(refus);
  });

  function appliquer(refus = []) {
    const lot = new DataTransfer(); // seule façon de réécrire la liste d'un champ de fichiers
    for (const f of gardes) lot.items.add(f);
    champ.files = lot.files; // ne déclenche pas « change »
    erreur.textContent = refus.join(' ');
    if (refus.length) champ.setAttribute('aria-invalid', 'true'); else champ.removeAttribute('aria-invalid');
    liste.replaceChildren(...gardes.map((f, i) => {
      const li = document.createElement('li');
      const retirer = document.createElement('button');
      retirer.type = 'button';
      retirer.textContent = `Retirer ${f.name}`;
      retirer.addEventListener('click', () => {
        gardes = gardes.filter((g) => g !== f);
        appliquer();
        (liste.querySelectorAll('button')[Math.min(i, gardes.length - 1)] ?? champ).focus(); // le focus ne se perd pas
      });
      li.append(`${f.name} (${taille(f.size)}) `, retirer);
      return li;
    }));
    etat.textContent = `${gardes.length} fichier${gardes.length > 1 ? 's' : ''} prêt${gardes.length > 1 ? 's' : ''} à l'envoi.`;
  }
}
