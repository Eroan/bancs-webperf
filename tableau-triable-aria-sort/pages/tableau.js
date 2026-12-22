// Tableau triable : les boutons sont posés par le script, le tableau reste lisible sans lui.
const comparer = new Intl.Collator(document.documentElement.lang || 'fr', { numeric: true, sensitivity: 'base' }).compare;
const nombre = (t) => parseFloat(t.replace(/\s/g, '').replace('\u2212', '-').replace(',', '.'));
const lire = (cellule) => (cellule.dataset.valeur ?? cellule.querySelector('time')?.dateTime ?? cellule.textContent).trim();

for (const table of document.querySelectorAll('table.triable')) {
  const etat = document.createElement('p');
  etat.setAttribute('role', 'status');
  etat.className = 'lecteur';
  table.after(etat);

  for (const th of table.querySelectorAll('thead th[data-tri]')) {
    const bouton = document.createElement('button');
    bouton.type = 'button';
    bouton.append(...th.childNodes);
    th.append(bouton);
    bouton.addEventListener('click', () => trier(table, th, etat));
  }
}

function trier(table, th, etat) {
  const croissant = th.getAttribute('aria-sort') !== 'ascending';
  for (const autre of th.parentElement.cells) autre.removeAttribute('aria-sort');
  th.setAttribute('aria-sort', croissant ? 'ascending' : 'descending');

  const corps = table.tBodies[0];
  const enNombre = th.dataset.tri === 'nombre';
  const lignes = [...corps.rows].map((ligne) => {
    const brut = lire(ligne.cells[th.cellIndex]);
    return { ligne, valeur: enNombre ? nombre(brut) : brut };
  });
  const vide = (v) => v === '' || Number.isNaN(v);
  lignes.sort((a, b) => {
    if (vide(a.valeur) || vide(b.valeur)) return vide(a.valeur) - vide(b.valeur); // les vides restent en bas
    const ordre = enNombre ? a.valeur - b.valeur : comparer(a.valeur, b.valeur);
    return croissant ? ordre : -ordre;
  });
  corps.append(...lignes.map((l) => l.ligne)); // déplace les lignes, ne les recrée pas
  etat.textContent = `Tableau trié par ${th.textContent.trim()}, ordre ${croissant ? 'croissant' : 'décroissant'}.`;
}
