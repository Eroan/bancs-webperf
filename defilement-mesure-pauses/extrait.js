(() => { const fin = performance.now() + 10000; let prec = performance.now(), debut = prec, n = 0, longues = 0;
  requestAnimationFrame(function f(t) { n++; if (t - prec > 25) longues++; prec = t;
    if (t < fin) requestAnimationFrame(f);
    else console.log({ fps: Math.round(1000 * n / (t - debut)), partLongues: Math.round(100 * longues / n) + ' %' }); }); })();
