// Observateur coupé, et infobulles créées au premier survol ou clic au lieu de l'être toutes au démarrage
$.protip({ observer: false });
{
  const reglages = $._protipClassInstance.settings, selecteur = reglages.selector;
  reglages.selector = '.aucune-infobulle'; // la recherche du démarrage, différée par setTimeout, ne trouve rien
  setTimeout(() => { reglages.selector = selecteur; }); // rétabli juste après elle
}
