// Daven · davenapp.com: on an iPhone or iPad the page is shown whole and still, as it is for whoever asks for less motion: every scene as a picture with all its words, and nothing that moves with the page.
// Safari there gives a page far less memory than a computer does, and the moving scenes ask for more than it can be trusted to give. This stands before everything else and says to all of them what the visitor's own setting would say.
(function () {
  // for trying it on a phone: ?meter=1 puts a small meter on the screen (meter.js). It sends nothing anywhere
  var mine = document.currentScript; if (/[?&]meter=1/.test(location.search)) document.addEventListener('DOMContentLoaded', function () { var m = document.createElement('script'); m.src = mine.src.replace('still.js', 'meter.js'); document.body.append(m); });
  var it = navigator; if (/Android/.test(it.userAgent)) document.documentElement.classList.add('is-droid'); /* Daven is an iPhone app: here the page offers to send it to one */
  if (!(/iP(hone|ad|od)/.test(it.userAgent) || (it.platform === 'MacIntel' && it.maxTouchPoints > 1))) return;
  var root = document.documentElement;
  // Safari's bar comes and goes while the page is scrolled, and the window is then 80 or 90 px higher or lower. A rule that asks for the height of the window would lay the page out anew in the middle of a movement.
  // So these rules are answered once, by the smallest window there is (100svh), and again only when the phone is turned
  var tall = []; var wide = 0; var walk = function (list, go) { for (var i = 0; i < list.length; i += 1) { if (list[i].media) go(list[i].media); if (list[i].cssRules) walk(list[i].cssRules, go); } };
  var sheets = function (go) { for (var i = 0; i < document.styleSheets.length; i += 1) try { walk(document.styleSheets[i].cssRules, go); } catch (e) { /* a sheet that is not ours */ } };
  var stand = function () {
    if (wide === innerWidth) return; wide = innerWidth; var rod = document.createElement('i'); rod.style.cssText = 'position:fixed;top:0;height:100vh;height:100svh'; root.append(rod); var high = rod.offsetHeight; rod.remove();
    tall.forEach(function (one) { one[0].mediaText = one[1].replace(/\((min|max)-height:\s*([\d.]+)(px|em)\)/g, function (_, way, n, unit) { var limit = n * (unit === 'em' ? 16 : 1); return (way === 'min' ? high >= limit : high <= limit) ? '(min-width: 0px)' : '(max-width: 0px)'; }); });
  };
  var steady = function () { sheets(function (media) { if (/(min|max)-height/.test(media.mediaText)) tall.push([media, media.mediaText]); }); stand(); addEventListener('resize', stand); window.stand_ = stand; /* scroll.js asks for it before it measures: when a phone is turned, Safari may tell of its media queries before it tells of the new window */ };
  // an iPhone gets the moving page that is made for it (scroll.js, lean): one surface, few pictures open. ?motion=0 is the still one, ?motion=1 the moving one again.
  // If Safari ever stops the page for want of memory it loads it anew without having said goodbye (pagehide). Then this visit goes on with the still page: it cannot happen twice
  var wish = /[?&]motion=([01])/.exec(location.search); try { if (wish) sessionStorage.setItem('motion', wish[1]); wish = sessionStorage.getItem('motion'); } catch (e) { wish = wish && wish[1]; }
  var fell = false; var note = function (v) { try { if (v) sessionStorage.setItem('going', '1'); else sessionStorage.removeItem('going'); } catch (e) { /* no storage: nothing is known, and nothing is kept */ } };
  try { fell = sessionStorage.getItem('going') === '1'; if (fell) { sessionStorage.setItem('motion', '0'); wish = '0'; } } catch (e) { /* as above */ }
  if (wish !== '0' && /iP(hone|od)/.test(it.userAgent) && !matchMedia('(prefers-reduced-motion: reduce)').matches) { root.dataset.lean = ''; note(1); addEventListener('pagehide', function () { note(0); }); addEventListener('pageshow', function (e) { if (e.persisted) note(1); }); steady(); return; }
  root.dataset.nogl = ''; root.classList.add('is-still');
  var said = function (q) { return q.replace(/\(prefers-reduced-motion:\s*reduce\)/g, '(min-width: 0px)').replace(/\(prefers-reduced-motion:\s*no-preference\)/g, '(max-width: 0px)'); };
  var ask = window.matchMedia.bind(window); window.matchMedia = function (q) { return ask(said(String(q))); };
  sheets(function (media) { if (/prefers-reduced-motion/.test(media.mediaText)) media.mediaText = said(media.mediaText); }); steady();
  // the pictures that are there for a still page only
  var sources = function () { document.querySelectorAll('source[media*="prefers-reduced-motion"]').forEach(function (one) { one.media = said(one.media); }); };
  new MutationObserver(function (_, me) { sources(); if (document.readyState !== 'loading') me.disconnect(); }).observe(root, { childList: true, subtree: true }); document.addEventListener('DOMContentLoaded', sources);
})();
