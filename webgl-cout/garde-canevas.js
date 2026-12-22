// Boucle de rendu qui ne tourne que si le canevas est visible ; dessiner(temps) rend une image
export function animer(canevas, dessiner) {
  const reduit = matchMedia('(prefers-reduced-motion: reduce)');
  let visible = false, id = 0;
  const tour = (t) => { id = requestAnimationFrame(tour); dessiner(t); };
  const regler = () => {
    cancelAnimationFrame(id);
    id = 0;
    if (!visible) return;
    if (reduit.matches) dessiner(0);            // une image fixe, sans boucle
    else id = requestAnimationFrame(tour);
  };
  const vue = new IntersectionObserver(([e]) => { visible = e.isIntersecting; regler(); }, { rootMargin: '100px' });
  vue.observe(canevas);
  reduit.addEventListener('change', regler);
  canevas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); cancelAnimationFrame(id); });   // autorise la restauration
  canevas.addEventListener('webglcontextrestored', regler);
  return () => { vue.disconnect(); reduit.removeEventListener('change', regler); cancelAnimationFrame(id); };
}
