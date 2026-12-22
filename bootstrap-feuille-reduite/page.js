// Script de la page : une classe écrite entière, une classe composée.
document.querySelector('.navbar-toggler').addEventListener('click', () => document.querySelector('.navbar-collapse').classList.toggle('show'));
function message(type, texte) { const d = document.createElement('div'); d.className = `alert alert-${type}`; d.textContent = texte; document.querySelector('main').prepend(d); }
document.querySelector('form').addEventListener('submit', (e) => { e.preventDefault(); message(e.target.checkValidity() ? 'success' : 'danger', 'Envoyé'); });
