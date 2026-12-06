window.__xp = [];
const evaluerOrigine = Document.prototype.evaluate;
Document.prototype.evaluate = function (x, ...reste) { window.__xp.push(String(x)); return evaluerOrigine.call(this, x, ...reste); };
// quelques secondes plus tard :
[...new Set(window.__xp)]
