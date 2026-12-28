// before the page's own scripts: a clock that only goes when told to. Every picture is 1/60 s, however long this machine takes to make it
(() => { let now = 1000; const q = new Map(); let id = 0; const real = { raf: requestAnimationFrame.bind(window), st: setTimeout.bind(window) }; let on = false; const p0 = performance.now.bind(performance);
  performance.now = () => (on ? now : p0());
  window.requestAnimationFrame = (f) => { if (!on) return real.raf(f); id += 1; q.set(id, f); return id; }; const c = cancelAnimationFrame.bind(window); window.cancelAnimationFrame = (i) => { q.delete(i); c(i); };
  let open = 0; const cib = window.createImageBitmap.bind(window); window.createImageBitmap = (...a) => { open += 1; const r = cib(...a); r.then(() => { open -= 1; }, () => { open -= 1; }); return r; };
  window.__clock = { get open() { return open; }, start() { now = p0(); on = true; }, tick(ms) { now += ms; const all = [...q.values()]; q.clear(); all.forEach((f) => f(now)); }, get now() { return now; }, real }; })();
