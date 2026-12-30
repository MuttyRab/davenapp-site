// Daven · davenapp.com: on an iPhone or iPad the page is shown whole and still, as it is for whoever asks for less motion: every scene as a picture with all its words, and nothing that moves with the page.
// Safari there gives a page far less memory than a computer does, and the moving scenes ask for more than it can be trusted to give. This stands before everything else and says to all of them what the visitor's own setting would say.
(function () {
  var it = navigator; if (!(/iP(hone|ad|od)/.test(it.userAgent) || (it.platform === 'MacIntel' && it.maxTouchPoints > 1))) return;
  var root = document.documentElement; root.dataset.nogl = ''; root.classList.add('is-still');
  var said = function (q) { return q.replace(/\(prefers-reduced-motion:\s*reduce\)/g, '(min-width: 0px)').replace(/\(prefers-reduced-motion:\s*no-preference\)/g, '(max-width: 0px)'); };
  var ask = window.matchMedia.bind(window); window.matchMedia = function (q) { return ask(said(String(q))); };
  var rules = function (list) { for (var i = 0; i < list.length; i += 1) { var one = list[i]; if (one.media && /prefers-reduced-motion/.test(one.media.mediaText)) one.media.mediaText = said(one.media.mediaText); if (one.cssRules) rules(one.cssRules); } };
  for (var i = 0; i < document.styleSheets.length; i += 1) try { rules(document.styleSheets[i].cssRules); } catch (e) { /* a sheet that is not ours */ }
  // the pictures that are there for a still page only
  var sources = function () { document.querySelectorAll('source[media*="prefers-reduced-motion"]').forEach(function (one) { one.media = said(one.media); }); };
  new MutationObserver(function (_, me) { sources(); if (document.readyState !== 'loading') me.disconnect(); }).observe(root, { childList: true, subtree: true }); document.addEventListener('DOMContentLoaded', sources);
})();
