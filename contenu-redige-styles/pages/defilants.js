// Tableaux et blocs de code trop larges : un cadre qui défile, atteignable au clavier et nommé.
for (const bloc of document.querySelectorAll('.contenu :is(table, pre)')) {
  if (bloc.closest('.hors-contenu, .defilant')) continue;
  let cadre = bloc;
  if (bloc.matches('table')) {
    cadre = document.createElement('div');
    cadre.className = 'defilant';
    bloc.replaceWith(cadre);
    cadre.append(bloc);
  }
  if (cadre.scrollWidth <= cadre.clientWidth) continue;
  cadre.tabIndex = 0;
  cadre.setAttribute('role', 'region');
  cadre.setAttribute('aria-label', bloc.caption?.textContent.trim() || (bloc.matches('table') ? 'Tableau' : 'Code'));
}
