[...document.querySelectorAll('iframe')].map((cadre) => [
  cadre.src || '(sans src)',
  ...['focus-without-user-activation', 'media-playback-while-not-visible']
    .map((regle) => `${regle} : ${cadre.featurePolicy.allowsFeature(regle) ? 'permis' : 'bloqué'}`),
]);
