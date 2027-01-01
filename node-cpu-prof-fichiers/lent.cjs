const { spawnSync } = require('node:child_process');
const { Worker, isMainThread } = require('node:worker_threads');
function lente(ms) { const t = Date.now(); let s = 0; while (Date.now() - t < ms) s += Math.sqrt(s + 1); return s; }
if (!isMainThread || process.argv[2] === 'enfant') { lente(200); }
else {
  lente(300);
  const w = new Worker(__filename);
  w.on('exit', () => { require('node:fs').mkdirSync('sous', { recursive: true }); spawnSync(process.execPath, [__filename, 'enfant'], { cwd: 'sous', stdio: 'inherit' }); });
}
