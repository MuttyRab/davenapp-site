// Daven · davenapp.com: for browsers from before Chrome 108 (many phones with a system of their own). They do not know svh and lvh, or before 105 the units of a box (cqw, cqh), and drop every rule that has one: pictures without a size, black places.
// Here those rules are written again in what they do know. A browser that knows the units never asks for this file.
(function () {
  var boxes = CSS.supports('width', '1cqw'); var where = [];
  document.querySelectorAll('link[rel="stylesheet"]').forEach(function (link) {
    var ask = new XMLHttpRequest(); try { ask.open('GET', link.href, false); ask.send(); } catch (e) { return; } if (ask.status !== 200) return;
    var css = ask.responseText.replace(/\/\*[\s\S]*?\*\//g, '');
    if (!boxes) css.replace(/([^{};]+)\{[^{}]*container-type:\s*size[^{}]*\}/g, function (_, name) { where.push(name.trim()); });
    css = css.replace(/(-?[\d.]+)[sl]vh\b/g, '$1vh'); if (!boxes) css = css.replace(/(-?[\d.]+)cq([wh])\b/g, 'calc($1 * var(--cq$2, 1v$2))');
    var own = document.createElement('style'); own.textContent = css.replace(/url\((['"]?)(?!data:|https?:|\/|#)/g, function (all, q) { return 'url(' + q + link.href.replace(/[^/]*$/, ''); }); link.after(own); link.disabled = true;
  });
  if (boxes || !where.length || !window.ResizeObserver) return;
  var size = function (e) { var w = e.clientWidth; var h = e.clientHeight; if (!w || !h) return; e.style.setProperty('--cqw', w / 100 + 'px'); e.style.setProperty('--cqh', h / 100 + 'px'); };
  var watch = new ResizeObserver(function (all) { all.forEach(function (one) { size(one.target); }); });
  var start = function () { document.querySelectorAll(where.join(',')).forEach(function (e) { size(e); watch.observe(e); }); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
