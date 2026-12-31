// Daven · davenapp.com: a meter for trying the page on a real phone, there only with ?meter=1. It writes on the screen and sends nothing anywhere.
// It counts what can be seen from inside: whether the browser stopped the page and began it again, how often the screen stood still for longer than a twentieth of a second, how often a script moved the page, and what the pictures take.
(function () {
  if (!/[?&]meter=1/.test(location.search)) return; var box = document.createElement('pre'); box.setAttribute('aria-hidden', 'true');
  box.style.cssText = 'position:fixed;left:6px;top:calc(env(safe-area-inset-top) + 74px);z-index:9999;margin:0;padding:6px 8px;border-radius:8px;background:rgb(0 0 0 / .78);color:#ffe2a6;font:600 11px/1.35 ui-monospace,Menlo,monospace;white-space:pre;pointer-events:none';
  var get = function (k) { try { return +sessionStorage.getItem(k) || 0; } catch (e) { return 0; } }; var set = function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* nothing is kept then */ } };
  // a page that goes in the ordinary way says so; one that was stopped never could
  var killed = get('m.killed') + (get('m.alive') ? 1 : 0); set('m.killed', killed); set('m.alive', 1); addEventListener('pagehide', function () { set('m.alive', 0); }); addEventListener('pageshow', function () { set('m.alive', 1); });
  var was = 0; var late = 0; var worst = 0; var frames = 0; var moving = 0; var resizes = 0; var moved = 0; var stir = 0; var far = 0;
  addEventListener('scroll', function () { stir = performance.now(); far = Math.max(far, scrollY); }, { passive: true }); addEventListener('resize', function () { resizes += 1; });
  ['scrollTo', 'scrollBy'].forEach(function (n) { var f = window[n]; window[n] = function () { moved += 1; return f.apply(window, arguments); }; });
  var tick = function (now) { var d = now - was; was = now; if (now - stir < 250 && d < 3000) { frames += 1; moving += d; if (d > 50) late += 1; worst = Math.max(worst, d); } requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  setInterval(function () { var mb = 0; var n = 0; document.querySelectorAll('canvas').forEach(function (c) { if (c.width > 200) { n += 1; mb += c.width * c.height * 4 / 1e6; } });
    box.textContent = 'stopped by the phone: ' + killed + '\nframes a second: ' + (moving ? Math.round(frames / moving * 1000) : '-') + '\nstalls: ' + late + ', longest ' + Math.round(worst) + ' ms\nmoved by script: ' + moved + '\nbar changes: ' + resizes + '\ncanvases: ' + n + ', ' + Math.round(mb) + ' MB\nwindow ' + innerWidth + ' x ' + innerHeight + ' @' + devicePixelRatio + '\nat ' + Math.round(scrollY) + ' of ' + (document.documentElement.scrollHeight - innerHeight); }, 500);
  (document.body || document.documentElement).append(box);
})();
