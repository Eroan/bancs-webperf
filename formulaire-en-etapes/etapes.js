// Formulaire complet dans le HTML ; chaque étape est un <fieldset data-etape> dont la <legend> contient un titre tabindex="-1"
document.querySelectorAll('form[data-etapes]').forEach((form) => {
  const etapes = [...form.querySelectorAll('fieldset[data-etape]')];
  const envoi = form.querySelector('[type="submit"]');
  const cle = 'etapes:' + (form.id || location.pathname);
  const titrePage = document.title;
  let courante = 0;

  const bouton = (texte, action) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = texte;
    b.addEventListener('click', action);
    envoi.before(b);
    return b;
  };
  const precedent = bouton('Précédent', () => history.back());
  const suivant = bouton('Suivant', avancer);

  const champs = (racine) => [...racine.elements].filter((c) => c.name && c.type !== 'fieldset');

  function afficher(n, focus) {
    courante = n;
    etapes.forEach((e, i) => { e.hidden = i !== n; });
    precedent.hidden = n === 0;
    suivant.hidden = n === etapes.length - 1;
    envoi.hidden = !suivant.hidden;
    document.title = `Étape ${n + 1} sur ${etapes.length} : ${titrePage}`;
    if (focus) etapes[n].querySelector('legend [tabindex="-1"]').focus();
  }

  function avancer() {
    const erreur = champs(etapes[courante]).find((c) => !c.checkValidity());
    if (erreur) { erreur.reportValidity(); return; }
    history.pushState({ etape: courante + 1 }, '');
    afficher(courante + 1, true);
    garder();
  }

  function garder() {
    const valeurs = champs(form)
      .filter((c) => !['password', 'file', 'hidden', 'submit'].includes(c.type) && !c.closest('[data-sans-memoire]'))
      .map((c) => [c.name, c.value, ['checkbox', 'radio'].includes(c.type) ? c.checked : null]);
    try { sessionStorage.setItem(cle, JSON.stringify(valeurs)); } catch { /* stockage refusé : le formulaire marche sans */ }
  }

  function retrouver() {
    let valeurs = [];
    try { valeurs = JSON.parse(sessionStorage.getItem(cle)) || []; } catch { return; }
    for (const [nom, valeur, coche] of valeurs) {
      for (const c of champs(form).filter((x) => x.name === nom)) {
        if (coche === null) c.value = valeur;
        else if (c.value === valeur) c.checked = coche;
      }
    }
  }

  form.addEventListener('input', garder);
  form.addEventListener('submit', (e) => {            // Entrée dans un champ déclenche aussi « submit »
    if (courante < etapes.length - 1) { e.preventDefault(); avancer(); return; }
    try { sessionStorage.removeItem(cle); } catch { /* rien à vider */ }
  });
  addEventListener('popstate', (e) => afficher(e.state?.etape ?? 0, true));

  form.noValidate = true;                             // l'étape courante est contrôlée par avancer()
  retrouver();
  // Reprise après rechargement : première étape incomplète avant celle demandée, sinon celle demandée
  const voulue = history.state?.etape ?? 0;
  const incomplete = etapes.findIndex((e) => champs(e).some((c) => !c.checkValidity()));
  afficher(incomplete === -1 ? voulue : Math.min(voulue, incomplete), false);
});
