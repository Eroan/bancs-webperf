const entete = document.querySelector('.entete');
let dernierY = scrollY, enAttente = false;

addEventListener('scroll', () => {
  if (enAttente) return;
  enAttente = true;
  requestAnimationFrame(() => {
    enAttente = false;
    const y = Math.max(0, scrollY);
    if (Math.abs(y - dernierY) < 8) return;            // tremblement du doigt, rebond en haut de page
    entete.classList.toggle('est-masque', y > dernierY && y > 100);
    dernierY = y;
  });
}, { passive: true });
