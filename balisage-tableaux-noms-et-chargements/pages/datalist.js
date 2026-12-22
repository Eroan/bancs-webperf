const champ = document.querySelector('#ville');
champ.addEventListener('input', () => {
  const connue = !champ.value || [...champ.list.options].some((o) => o.value === champ.value);
  champ.setCustomValidity(connue ? '' : 'Choisissez une ville de la liste.');
});
