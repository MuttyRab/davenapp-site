// Daven · davenapp.com: the scenes answer to the scroll. Nothing here moves by itself: where the page stands decides where the camera, the sun and the
// words stand, forwards and back, and when the scroll stops, everything stops. The page scrolls as any page does. Without this file, with reduced motion,
// or on a line too slow for it, every scene is a still picture with all its words.
(function scroll() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const V = '90'; const link = navigator.connection;
  const thin = () => Boolean(link?.saveData) || /2g/.test(link?.effectiveType || '');
  const small = () => tall.matches && innerWidth * devicePixelRatio <= 640; // the smallest phones have a cut of their own, a third of the weight
  const cut = () => (tall.matches ? (small() ? 'mini' : 'port') : 'desk');
  const modest = (navigator.deviceMemory || 4) <= 2 || (navigator.hardwareConcurrency || 4) <= 4;
  const clamp = (v) => Math.min(1, Math.max(0, v)); const ease = (v) => { const u = clamp(v); return u * u * (3 - 2 * u); };
  const live = () => !calm.matches; const root = document.documentElement;
  root.classList.toggle('is-live', live());
  const runs = [];

  // ---- A roll: the pictures of one camera move in one file, a few first, then the ones between them, so it can be used before all of it is here.
  // The file: four bytes with the length of the heading, the heading (JSON: n, w, h, order, size, and what the page must know of each picture), the pictures.
  const QUIET = 9000;
  async function bring(address, stop, got) {
    let timer = 0; const wait = () => { clearTimeout(timer); timer = setTimeout(() => stop.abort(), QUIET); };
    try {
      wait(); const answer = await fetch(address, { signal: stop.signal }); if (!answer.ok) throw new Error('roll');
      const reader = answer.body.getReader(); let store = new Uint8Array(1 << 20); let have = 0; let at = 0; let head = null; let next = 0;
      for (;;) {
        const { done, value } = await reader.read(); if (done) break; wait();
        if (have + value.length > store.length) { const more = new Uint8Array(Math.max(store.length * 2, have + value.length)); more.set(store.subarray(0, have)); store = more; }
        store.set(value, have); have += value.length;
        if (!head && have >= 4) { const long = new DataView(store.buffer).getUint32(0); if (have >= 4 + long) { head = JSON.parse(new TextDecoder().decode(store.subarray(4, 4 + long))); at = 4 + long; got(head); } }
        while (head && next < head.n && have >= at + head.size[next]) { got(head, head.order[next], new Blob([store.slice(at, at + head.size[next])], { type: 'image/avif' }), next + 1); at += head.size[next]; next += 1; }
      }
      if (!head || next < head.n) throw new Error('short');
    } finally { clearTimeout(timer); }
  }
  const sharp = async (blob) => {
    if (window.createImageBitmap) { try { return await createImageBitmap(blob); } catch { /* an older Safari: by way of an image */ } }
    const img = new Image(); img.src = URL.createObjectURL(blob); try { await img.decode(); } finally { URL.revokeObjectURL(img.src); } return img;
  };
  let line = Promise.resolve(); // one roll after another, in the order the page needs them

  function roll(box, name, { after = null, rest = 0 } = {}) {
    const canvas = document.createElement('canvas'); canvas.className = 'cine'; canvas.setAttribute('aria-hidden', 'true'); const pen = canvas.getContext('2d', { alpha: false });
    if (after) after.after(canvas); else box.append(canvas);
    const film = { name, canvas, head: null, on: false, x: 0, goal: 0, drawn: -1, ready: false, seen: false };
    let blobs = []; let clear = new Map(); let busy = new Set(); let set = ''; let way = 1; let fresh = 0; const KEEP = modest ? 10 : 22; const HANDS = modest ? 2 : 3;
    const drop = (i) => { clear.get(i)?.close?.(); clear.delete(i); };
    film.load = () => {
      const mine = cut(); if (set === mine) return; set = mine; film.stop?.abort(); const stop = film.stop = new AbortController();
      [...clear.keys()].forEach(drop); blobs = []; busy = new Set(); film.ready = false; film.head = null; film.drawn = -1; film.on = false; canvas.classList.remove('is-on');
      if (thin() || !live()) { set = ''; return; }
      line = line.then(() => (set !== mine || stop.signal.aborted ? null : bring('assets/roll/' + name + '-' + mine + '.roll?v=' + V, stop, (head, i, blob, count) => {
        if (set !== mine) return;
        if (blob === undefined) { film.head = head; canvas.width = head.w; canvas.height = head.h; blobs = new Array(head.n); return; }
        blobs[i] = blob;
        // every second picture is here: enough to follow the hand. It sets out from the still, so nothing jumps.
        if (!film.ready && count >= head.n / 2) { film.ready = true; const look = film.seen && !film.near; film.x = look ? rest * (head.n - 1) : film.goal * (head.n - 1); fresh = look ? performance.now() : 0; wake(); }
      }))).catch(() => { if (!film.ready) set = 'none'; });
    };
    const nearest = (i, reach) => { for (let d = 0; d <= reach; d += 1) { if (clear.has(i - d)) return i - d; if (clear.has(i + d)) return i + d; } return -1; };
    const have = (i) => { for (let d = 0; d < 4; d += 1) { if (blobs[i - d]) return i - d; if (blobs[i + d]) return i + d; } return -1; };
    const work = () => {
      const last = film.head.n - 1; const a = Math.floor(film.x); const to = Math.round(film.goal * last); const want = [];
      const add = (i) => { const k = have(Math.max(0, Math.min(last, i))); if (k >= 0 && !want.includes(k)) want.push(k); };
      // behind a fast hand, make for where it is going instead of every picture on the way
      const step = Math.max(1, Math.min(4, Math.floor(Math.abs(to - film.x) / 8)));
      add(a); if (step === 1) add(a + 1); const side = Math.sign(to - a); if (side) for (let i = a + side, d = 0; d < 9 && i >= 0 && i <= last; i += side, d += 1) if (blobs[i] && d + 1 >= step) { add(i); break; } for (let i = 1; i <= KEEP * 0.6; i += 1) add(a + (way > 0 ? 1 : 0) + way * i * step); add(to); for (let i = 1; i <= 3; i += 1) add(a - way * i);
      for (const i of want) { if (busy.size >= HANDS) break; if (clear.has(i) || busy.has(i)) continue; busy.add(i); const mine = set; const of = blobs;
        sharp(blobs[i]).then((map) => { if (mine !== set || of !== blobs) { map.close?.(); return; } busy.delete(i); clear.set(i, map); wake(); }).catch(() => { busy.delete(i); }); }
      if (clear.size > KEEP) [...clear.keys()].filter((i) => !want.includes(i)).sort((p, q) => Math.abs(q - film.x) - Math.abs(p - film.x)).slice(0, clear.size - KEEP).forEach(drop);
    };
    // a slow phone cannot open every picture a fast hand passes. Then the scene follows a little later, through the pictures it has, and never leaps.
    const onward = (x) => {
      const from = film.drawn; if (from < 0) return x; const side = Math.sign(x - from); if (Math.abs(x - from) < 1.5) return x;
      const far = Math.min(Math.abs(x - from), Math.max(3, film.head.n * 0.04)); const at = from + side * far; const f = Math.floor(at);
      if (clear.has(f) && clear.has(f + 1)) return at;
      let best = from; for (const k of clear.keys()) if ((k - best) * side > 0 && (at - k) * side >= 0) best = k;
      if (best === from) { let next = Infinity; for (const k of clear.keys()) { const d = (k - from) * side; if (d > 0 && d < next) next = d; } if (next < 10 && next <= Math.abs(x - from) + 1) best = from + side * next; }
      return best;
    };
    // one step towards where the page stands. It rests on a whole picture, so a still page is a sharp page.
    film.step = (dt) => {
      if (!film.ready) return false;
      // the still is on screen and the scene is about to take over from it: it always sets out from the picture that matches the still, and waits for that one if it has to
      const from = Math.round(rest * (film.head.n - 1)); const wait = !film.on && film.seen && !film.near;
      if (wait && !clear.has(have(from))) { film.x = from; work(); return true; }
      if (wait && Math.abs(film.x - from) > 1) { film.x = from; fresh = performance.now(); }
      const to = Math.round(film.goal * (film.head.n - 1)); const gap = to - film.x;
      if (!film.seen) film.x = to; else if (wait && film.drawn < 0) { /* this first picture is the still's own */ } else { const slow = fresh && performance.now() - fresh < 900 ? 320 : 95; film.x = onward(film.x + gap * (1 - Math.exp(-dt / slow))); if (Math.abs(to - film.x) < 0.03) { film.x = to; fresh = 0; } }
      if (gap) way = Math.sign(gap); work();
      const a = Math.floor(film.x); const f = film.x - a;
      let i = a; let mix = 0;
      if (clear.has(a) && (f < 0.02 || clear.has(a + 1))) mix = f < 0.02 ? 0 : f; else i = nearest(Math.round(film.x), 10);
      if (i >= 0 && i + mix !== film.drawn) {
        pen.globalAlpha = 1; pen.drawImage(clear.get(i), 0, 0, canvas.width, canvas.height);
        if (mix) { pen.globalAlpha = mix; pen.drawImage(clear.get(i + 1), 0, 0, canvas.width, canvas.height); }
        film.drawn = i + mix;
        // it takes the place of the still in one go if nobody is looking yet; in view it only comes in where it shows what the still shows, so two moments are never seen through each other
        if (!film.on) { film.on = true; canvas.style.transition = film.near ? 'none' : ''; canvas.classList.add('is-on'); }
      }
      return film.x !== to || film.drawn !== to;
    };
    film.sleep = () => { [...clear.keys()].forEach(drop); film.drawn = -1; };
    return film;
  }

  // ---- A run: a scene that stays while the page goes on under it. If its words and its picture do not fit one screen together, it is an ordinary part of the page.
  function run(element, { film = null, tell = () => {}, from = 0.7, to = 0.45, first = false, way = null, hold = null, watch = element, start = 0 }) {
    const act = element.querySelector('.act__stage') || element; const see = element.querySelector('.act__see'); const lay = document.createElement('span'); lay.className = 'shade'; lay.setAttribute('aria-hidden', 'true'); act.append(lay);
    const one = { element, act, see, film, tell, u: -1, top: 0, high: 0, tall: 0, pinned: false };
    one.fit = () => {
      element.classList.remove('is-pinned', 'is-half'); one.half = false; if (!live()) { one.pinned = false; return; }
      if (hold && hold()) { one.pinned = false; return; }
      const room = act.dataset.room ? Number(act.dataset.room) : 0; // measured as it would stand when pinned: the words, the line under the picture, and enough picture to be worth looking at
      element.classList.add('is-pinned'); const words = [...act.querySelectorAll(':scope > .act__say, :scope > .act__foot, :scope > .tooled > .nusach')].filter((e) => getComputedStyle(e).display !== 'none');
      const need = words.reduce((sum, e) => sum + e.offsetHeight, 0) + 24 + (tall.matches ? Math.max(210, Math.min(innerWidth * (room || 0.72), 420)) : act.matches('.act--gold') ? 220 : -24);
      one.pinned = need <= Math.min(innerHeight, root.clientHeight); element.classList.toggle('is-pinned', one.pinned);
      if (one.pinned || !tall.matches) return;
      // a short screen: the heading goes by first, and then the picture has the screen to itself, with only the words that change
      element.classList.add('is-half'); const stay = act.querySelector('[data-stay]'); const foot = act.querySelector(':scope > .act__foot'); one.t = stay ? stay.offsetHeight + 24 : 0; const late = foot && 'late' in foot.dataset; one.f = foot && !late && foot.offsetHeight ? foot.offsetHeight + 12 : 0; one.late = late ? foot : null;
      one.half = one.t + one.f + 200 <= innerHeight; element.classList.toggle('is-half', one.half); element.style.setProperty('--t', one.t + 'px'); element.style.setProperty('--f', one.f + 'px'); element.style.setProperty('--l', (late && foot.offsetHeight ? foot.offsetHeight + 18 : 0) + 'px');
    };
    one.measure = () => { const r = element.getBoundingClientRect(); one.top = r.top + scrollY; one.high = r.height; one.tall = one.pinned ? act.offsetHeight : 0; one.run = parseFloat(getComputedStyle(act, '::after').height) || 0; one.after = one.late ? one.late.offsetHeight + 12 : 0; if (one.late && !one.late.offsetHeight) one.after = 0; one.screen = one.half ? see.offsetHeight + one.t + one.f : 0; const s = see.getBoundingClientRect(); one.seeTop = s.top + scrollY - (one.shift || 0); one.seeHigh = s.height; };
    one.step = (y, vh, dt) => {
      let stuck = false; const at = one.top - y; const seen = at < vh * 1.5 && at + one.high > -vh * 0.3; if (film) film.near = at > vh || at + one.high < 0; const was = one.seen; one.seen = seen;
      if (!seen) { if (film) { film.seen = false; if (was) film.sleep(); } if (was === undefined || was) { one.goal = at > 0 ? start : 1; tell(one.goal); if (film) film.goal = one.goal; } return false; }
      let a; let b; const own = way && way(y, vh, one);
      if (own) [a, b] = own; else if (one.half) { b = one.top + one.high - one.screen - (one.after || 0); a = first ? 0 : b - one.run - vh * 0.3; stuck = y > b - one.run && y < b; } else if (one.pinned) { a = first ? 0 : one.top - vh * from; b = one.top + one.high - one.tall + vh * to; } else { a = first ? 0 : one.seeTop - vh * 0.8; b = one.seeTop + one.seeHigh - vh * 0.25; }
      const p = start + (1 - start) * clamp((y - a) / Math.max(1, b - a)); one.goal = p;
      // the picture is further away than the words, so it passes more slowly; and the light comes up as the camera comes down to it
      const over = one.pinned ? Math.max(0, at) || Math.min(0, at + one.high - one.tall) : 0; one.shift = tall.matches || act.matches('.act--gold') ? 0 : Math.round(-over * 0.3 * 10) / 10; // on a tall screen the words stand over and under the picture, so it keeps its place; so do the gold letters, which carry their own caption
      see.style.translate = one.shift ? '0 ' + one.shift + 'px' : ''; see.style.setProperty('--stay', -one.shift + 'px'); // the shade at the edges stays with the page while the picture slides under it
      const dark = one.pinned && !('plain' in act.dataset) ? ease(Math.abs(over) / vh / 0.42) : 0; if (dark !== one.dark) { one.dark = dark; lay.style.opacity = dark.toFixed(3); }
      one.stuck = stuck; let more = false; let u = p;
      if (film) { film.goal = p; film.seen = true; more = film.step(dt); if (film.ready) u = film.x / (film.head.n - 1); }
      if (u !== one.u) { one.u = u; tell(u); }
      return more;
    };
    runs.push(one); if (film) near(watch, first ? '0px' : '2600px', () => { one.close = true; settled(film.load); });
    return one;
  }
  const settled = (go) => { const run_ = () => setTimeout(go, 60); if (document.readyState === 'complete') run_(); else addEventListener('load', run_, { once: true }); };

  let on = 0; let then = 0;
  function frame(now) {
    const dt = Math.min(64, now - then || 16); then = now; const y = scrollY; const vh = innerHeight; let more = false;
    if (live()) { runs.forEach((one) => { if (one.step(y, vh, dt)) more = true; }); const held = runs.some((one) => one.seen && one.stuck); if (held !== root.classList.contains('in-scene')) root.classList.toggle('in-scene', held); }
    on = more ? requestAnimationFrame(frame) : 0; if (!more) then = 0;
  }
  function wake() { on ||= requestAnimationFrame(frame); }
  let wide = 0;
  const lay = () => {
    root.classList.toggle('is-live', live()); runs.forEach((one) => one.fit()); runs.forEach((one) => one.measure());
    if (wide !== innerWidth) { wide = innerWidth; runs.forEach((one) => { if (one.film && one.close) one.film.load(); }); }
    if (!live()) runs.forEach((one) => { one.see.style.translate = ''; one.see.style.removeProperty('--stay'); one.film?.canvas.classList.remove('is-on'); one.tell(null); }); wake();
  };
  addEventListener('scroll', wake, { passive: true }); addEventListener('resize', lay); addEventListener('load', lay); calm.addEventListener('change', () => { wide = 0; lay(); });

  // Words that belong to a stretch of the way stand there only while the page is in it: [[from, to], ...], one for each. As a still, the first one stands.
  const cues = (list, spans) => { let was = -2; return (u) => { const k = u === null ? 0 : spans.findIndex(([a, b]) => u >= a && u <= b); if (k === was) return; was = k; list.forEach((one, i) => one.classList.toggle('is-on', i === k)); }; };

  window.DAVEN.roll = { runs, roll, run, lay, wake, ease, clamp, cues, tall, cut, onto, scale, EDGE };
})();
