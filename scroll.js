// Daven · davenapp.com: the scenes answer to the scroll. Nothing here moves by itself: where the page stands decides where the camera, the sun and the
// words stand, forwards and back, and when the scroll stops, everything stops. The page scrolls as any page does. Without this file, with reduced motion,
// or on a line too slow for it, every scene is a still picture with all its words.
(function scroll() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const V = '94'; const link = navigator.connection;
  const thin = () => Boolean(link?.saveData) || /2g/.test(link?.effectiveType || '');
  const small = () => tall.matches && innerWidth * devicePixelRatio <= 640; // the smallest phones have a cut of their own, a third of the weight
  const cut = () => (tall.matches ? (small() ? 'mini' : 'port') : 'desk');
  const modest = (navigator.deviceMemory || 4) <= 2 || (navigator.hardwareConcurrency || 4) <= 4;
  const clamp = (v) => Math.min(1, Math.max(0, v)); const ease = (v) => { const u = clamp(v); return u * u * (3 - 2 * u); };
  const live = () => !calm.matches; const root = document.documentElement;
  root.classList.toggle('is-live', live());
  const runs = [];

  // ---- Between two pictures. Each roll has a small companion that says how everything moves from one picture to the next (.flow, on a coarse grid). With it the
  // graphics chip draws the moment between: the first picture carried forward, the second carried back, so a book or a letter is one sharp thing on its way
  // and never two laid over each other. Without WebGL, or before the companion is here, the two are mixed, as film does.
  const SHADER = ['attribute vec2 p; varying vec2 u; void main(){ u = vec2(p.x, 1.0 - p.y); gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }',
    'precision highp float; varying vec2 u; uniform sampler2D a, b, m; uniform float t; uniform vec2 s; void main(){ vec2 v = (texture2D(m, u).ra - 0.50196) * s; gl_FragColor = vec4(mix(texture2D(a, u - v * t), texture2D(b, u + v * (1.0 - t)), t).rgb, 1.0); }'];
  // A device that cannot keep up at full size, or has no graphics chip at all, draws smaller while the page moves, where nobody can tell, and at full size the moment it rests.
  let pace = 16; let heavy = false; const keepsUp = (dt) => { if (dt < 250 && !('chip' in root.dataset)) pace += (dt - pace) * 0.08; if (pace > 29) heavy = true; };
  const chipless = (gl) => { const more = gl.getExtension('WEBGL_debug_renderer_info'); return !!more && /swiftshader|llvmpipe|software|basic render/i.test(gl.getParameter(more.UNMASKED_RENDERER_WEBGL)); };
  function lens(canvas) {
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false, depth: false, stencil: false, desynchronized: false }); if (!gl) return null;
    const pane = { gl, held: [-1, -1], pair: -1, lost: false }; let at; heavy ||= !('chip' in root.dataset) && chipless(gl);
    pane.set = () => {
      const program = gl.createProgram(); SHADER.forEach((text, i) => { const one = gl.createShader(i ? gl.FRAGMENT_SHADER : gl.VERTEX_SHADER); gl.shaderSource(one, text); gl.compileShader(one); gl.attachShader(program, one); }); gl.linkProgram(program);
      if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return false; gl.useProgram(program); at = (name) => gl.getUniformLocation(program, name);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW); const place = gl.getAttribLocation(program, 'p'); gl.enableVertexAttribArray(place); gl.vertexAttribPointer(place, 2, gl.FLOAT, false, 0, 0);
      pane.maps = [0, 1, 2].map((i) => { const map = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, map); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v)); return map; });
      pane.where = { a: at('a'), b: at('b'), m: at('m'), t: at('t'), s: at('s') }; gl.uniform1i(pane.where.m, 2); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE_ALPHA, 1, 1, 0, gl.LUMINANCE_ALPHA, gl.UNSIGNED_BYTE, new Uint8Array([128, 128])); pane.held = [-1, -1]; pane.pair = -1; return true;
    };
    // the picture goes to whichever of the two places does not hold the other one
    const hold = (i, map, keep) => { let k = pane.held.indexOf(i); if (k >= 0) return k; k = pane.held[0] === keep ? 1 : 0; gl.activeTexture(gl.TEXTURE0 + k); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, map); pane.held[k] = i; return k; };
    pane.draw = (i, one, two, t, flow) => {
      if (gl.isContextLost()) return false; if (canvas.width !== one.width) { canvas.width = one.width; canvas.height = one.height; } gl.viewport(0, 0, canvas.width, canvas.height);
      const a = hold(i, one, two ? i + 1 : -1); const b = two ? hold(i + 1, two, i) : a;
      if (two && flow && pane.pair !== i) { gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE_ALPHA, flow.w, flow.h, 0, gl.LUMINANCE_ALPHA, gl.UNSIGNED_BYTE, flow.map(i)); pane.pair = i; }
      const w = pane.where; gl.uniform1i(w.a, a); gl.uniform1i(w.b, b); gl.uniform1f(w.t, two ? t : 0); const k = two && flow ? flow.s[i] : 0; gl.uniform2f(w.s, k, k * canvas.width / canvas.height); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); return true;
    };
    pane.forget = () => { pane.held = [-1, -1]; pane.pair = -1; };
    return pane.set() ? pane : null;
  }
  async function movement(address, stop) {
    if (!window.DecompressionStream) return null; const answer = await fetch(address, { signal: stop.signal }); if (!answer.ok) return null;
    const all = new Uint8Array(await new Response(answer.body.pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()); const long = new DataView(all.buffer).getUint32(0); const head = JSON.parse(new TextDecoder().decode(all.subarray(4, 4 + long)));
    const [w, h] = head.g; const one = w * h; const from = 4 + long; const out = new Uint8Array(one * 2); let last = -1;
    const map = (i) => { if (i === last) return out; last = i; for (let c = 0; c < 2; c += 1) for (let y = 0, q = from + (i * 2 + c) * one; y < h; y += 1) for (let x = 0, row = 0; x < w; x += 1, q += 1) { row += all[q]; const k = (y * w + x) * 2 + c; out[k] = row + (y ? out[k - w * 2] : 128); } return out; };
    return { w, h, s: head.s, map };
  }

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
  const sharp = async (blob, less) => {
    if (window.createImageBitmap) { try { return await (less ? createImageBitmap(blob, { resizeWidth: less[0], resizeHeight: less[1], resizeQuality: 'low' }) : createImageBitmap(blob)); } catch { /* an older Safari: by way of an image */ } }
    const img = new Image(); img.src = URL.createObjectURL(blob); try { await img.decode(); } finally { URL.revokeObjectURL(img.src); } return img;
  };
  // one roll after another, and always the one nearest to where the visitor is
  const waiting = []; let going = false; const inTurn = async (canvas, go) => {
    waiting.push({ go, far: () => { const q = canvas.parentElement.getBoundingClientRect(); return q.bottom < 0 ? -2 * q.bottom : Math.max(0, q.top); } }); if (going) return; going = true; await new Promise((ok) => { setTimeout(ok, 120); });
    while (waiting.length) { waiting.sort((a, b) => a.far() - b.far()); try { await waiting.shift().go(); } catch { /* the next one all the same */ } } going = false;
  };

  function roll(box, name, { after = null, rest = 0 } = {}) {
    const canvas = document.createElement('canvas'); canvas.className = 'cine'; canvas.setAttribute('aria-hidden', 'true');
    const pane = 'nogl' in root.dataset ? null : lens(canvas); const pen = pane ? null : canvas.getContext('2d', { alpha: false });
    if (pane) { canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); canvas.classList.remove('is-on'); }); canvas.addEventListener('webglcontextrestored', () => { if (pane.set()) { film.drawn = -1; film.on = false; wake(); } }); }
    if (after) after.after(canvas); else box.append(canvas);
    const film = { name, canvas, head: null, on: false, x: 0, goal: 0, drawn: -1, ready: false, seen: false };
    let blobs = []; let clear = new Map(); let busy = new Set(); let set = ''; let way = 1; let fresh = 0; const KEEP = modest ? 10 : 22; const HANDS = modest ? 2 : 3;
    const drop = (i) => { clear.get(i)?.close?.(); clear.delete(i); };
    film.load = () => {
      const mine = cut(); if (set === mine) return; set = mine; film.stop?.abort(); const stop = film.stop = new AbortController();
      [...clear.keys()].forEach(drop); blobs = []; busy = new Set(); film.ready = false; film.head = null; film.drawn = -1; film.on = false; film.flow = null; pane?.forget(); canvas.classList.remove('is-on');
      if (thin() || !live()) { set = ''; return; }
      inTurn(canvas, () => Promise.resolve(set !== mine || stop.signal.aborted ? null : bring('assets/roll/' + name + '-' + mine + '.roll?v=' + V, stop, (head, i, blob, count) => {
        if (set !== mine) return;
        if (blob === undefined) { film.head = head; canvas.width = head.w; canvas.height = head.h; blobs = new Array(head.n); return; }
        blobs[i] = blob;
        // every second picture is here: enough to follow the hand. It sets out from the still, so nothing jumps.
        if (!film.ready && count >= head.n / 2) { film.ready = true; const look = film.seen && !film.near; film.x = look ? rest * (head.n - 1) : film.goal * (head.n - 1); fresh = look ? performance.now() : 0; wake();
          if (pane) movement('assets/roll/' + name + '-' + mine + '.flow?v=' + V, stop).then((flow) => { if (set === mine && flow) { film.flow = flow; wake(); } }).catch(() => {}); }
      })).catch(() => { if (!film.ready) set = 'none'; }));
    };
    // On a tall screen the picture ends below the words. The room does not: what stands along the picture's upper edge goes on behind them, soft and out of the light.
    let wall = null; let wallAt = -9; const paint = (map, wide_, high) => { if (!wall) return; const ink = wall.getContext('2d'); ink.setTransform(1, 0, 0, -1, 0, wall.height); ink.drawImage(map, 0, 0, wide_, high * 0.035, 0, 0, wall.width, wall.height); };
    film.room = (act, see) => {
      wall = document.createElement('canvas'); wall.className = 'wall'; wall.width = 20; wall.height = 14; wall.setAttribute('aria-hidden', 'true'); wall.act = act; wall.see = see; act.prepend(wall); const still = see.querySelector('img:not(.glass img)'); if (!still) return;
      const first = () => still.decode().then(() => { if (!film.on && still.naturalWidth) paint(still, still.naturalWidth, still.naturalHeight); }).catch(() => {}); if (still.complete) first(); still.addEventListener('load', first);
    };
    film.home = (inside) => { if (!wall) return; const at = inside ? wall.see : wall.act; if (wall.parentElement !== at) at.prepend(wall); };
    const nearest = (i, reach) => { for (let d = 0; d <= reach; d += 1) { if (clear.has(i - d)) return i - d; if (clear.has(i + d)) return i + d; } return -1; };
    const have = (i) => { for (let d = 0; d < 4; d += 1) { if (blobs[i - d]) return i - d; if (blobs[i + d]) return i + d; } return -1; };
    const work = () => {
      const last = film.head.n - 1; const a = Math.floor(film.x); const to = Math.round(film.goal * last); const want = [];
      const add = (i) => { const k = have(Math.max(0, Math.min(last, i))); if (k >= 0 && !want.includes(k)) want.push(k); };
      // behind a fast hand, make for where it is going instead of every picture on the way
      const step = Math.max(1, Math.min(4, Math.floor(Math.abs(to - film.x) / 8)));
      add(a); if (step === 1) add(a + 1); const side = Math.sign(to - a); if (side) for (let i = a + side, d = 0; d < 9 && i >= 0 && i <= last; i += side, d += 1) if (blobs[i] && d + 1 >= step) { add(i); break; } for (let i = 1; i <= KEEP * 0.6; i += 1) add(a + (way > 0 ? 1 : 0) + way * i * step); add(to); for (let i = 1; i <= 3; i += 1) add(a - way * i);
      for (const i of want) { if (busy.size >= HANDS) break; if (clear.has(i) || busy.has(i)) continue; busy.add(i); const mine = set; const of = blobs;
        sharp(blobs[i], pane && heavy && film.head.w > 600 && [Math.round(film.head.w * 0.5), Math.round(film.head.h * 0.5)]).then((map) => { if (mine !== set || of !== blobs) { map.close?.(); return; } busy.delete(i); clear.set(i, map); wake(); }).catch(() => { busy.delete(i); }); }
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
    // where the moving pictures are small ones, the picture it comes to rest on is opened once more, whole
    let asked = -1; const whole = (i) => {
      if (asked === i || !blobs[i]) return; asked = i; const mine = set;
      sharp(blobs[i]).then((map) => { if (mine === set && film.drawn === i && Math.round(film.goal * (film.head.n - 1)) === i) pane.draw(i + 0.5, map, null, 0, null); else asked = -1; map.close?.(); }).catch(() => {});
    };
    // one step towards where the page stands. It rests on a whole picture, so a still page is a sharp page.
    film.step = (dt) => {
      if (!film.ready) return false; if (film.on && !film.near && film.x !== Math.round(film.goal * (film.head.n - 1))) keepsUp(dt);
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
        if (!pane) { pen.globalAlpha = 1; pen.drawImage(clear.get(i), 0, 0, canvas.width, canvas.height); if (mix) { pen.globalAlpha = mix; pen.drawImage(clear.get(i + 1), 0, 0, canvas.width, canvas.height); } } else if (!pane.draw(i, clear.get(i), mix ? clear.get(i + 1) : null, mix, film.flow)) return false;
        film.drawn = i + mix; asked = -1; if (Math.abs(film.drawn - wallAt) >= 1) { wallAt = film.drawn; paint(clear.get(i), film.head.w, film.head.h); }
        // it takes the place of the still in one go if nobody is looking yet; in view it only comes in where it shows what the still shows, so two moments are never seen through each other
        if (!film.on) { film.on = true; canvas.style.transition = film.near ? 'none' : ''; canvas.classList.add('is-on'); }
      }
      if (film.x === to && film.drawn === to && clear.get(to)?.width < film.head.w) whole(to);
      return film.x !== to || film.drawn !== to;
    };
    film.sleep = () => { [...clear.keys()].forEach(drop); film.drawn = -1; pane?.forget(); };
    return film;
  }

  // ---- A run: a scene that stays while the page goes on under it. If its words and its picture do not fit one screen together, it is an ordinary part of the page.
  function run(element, { film = null, tell = () => {}, from = 0.7, to = 0.45, first = false, way = null, hold = null, watch = element, start = 0, pace = null, pics = null }) {
    const act = element.querySelector('.act__stage') || element; const see = element.querySelector('.act__see'); if (see && film) film.room(act, see);
    const one = { element, act, see, film, tell, pics, u: -1, top: 0, high: 0, tall: 0, pinned: false };
    one.fit = () => {
      element.classList.remove('is-pinned', 'is-half'); one.half = false; if (film && see) film.home(false); if (!live()) { one.pinned = false; return; }
      if (hold && hold()) { one.pinned = false; return; }
      const room = act.dataset.room ? Number(act.dataset.room) : 0; // measured as it would stand when pinned: the words, the line under the picture, and enough picture to be worth looking at
      element.classList.add('is-pinned'); const words = [...act.querySelectorAll(':scope > .act__say, :scope > .act__foot, :scope > .tooled > .nusach')].filter((e) => getComputedStyle(e).display !== 'none');
      const need = words.reduce((sum, e) => sum + e.offsetHeight, 0) + 24 + (tall.matches ? Math.max(210, Math.min(innerWidth * (room || 0.72), 420)) : act.matches('.act--gold') ? 220 : -24);
      one.pinned = need <= Math.min(innerHeight, root.clientHeight); element.classList.toggle('is-pinned', one.pinned); one.slide = 0; act.classList.remove('is-slide');
      if (one.pinned && tall.matches && act.dataset.full) {
        // a phone with little height: once the scene stands, its heading goes on up with the page and the picture comes after it, until the whole of it is there
        const lack = Math.round(act.dataset.full * innerWidth - see.offsetHeight); const stay = act.querySelector('[data-stay]'); const up = stay.getBoundingClientRect().top - act.getBoundingClientRect().top - 20; if (lack > 12 && up > 40) { one.slide = Math.min(lack, up); act.style.setProperty('--slide', one.slide + 'px'); act.classList.add('is-slide'); }
      }
      if (one.pinned || !tall.matches) return;
      // a short screen: the heading goes by first, and then the picture has the screen to itself, with only the words that change
      element.classList.add('is-half'); const stay = act.querySelector('[data-stay]'); const foot = act.querySelector(':scope > .act__foot'); one.t = stay ? stay.offsetHeight + 24 : 0; const late = foot && 'late' in foot.dataset; one.f = foot && !late && foot.offsetHeight ? foot.offsetHeight + 12 : 0; one.late = late ? foot : null;
      if (film) film.home(true);
      one.half = one.t + one.f + 200 <= innerHeight; element.classList.toggle('is-half', one.half); element.style.setProperty('--t', one.t + 'px'); element.style.setProperty('--f', one.f + 'px'); element.style.setProperty('--l', (late && foot.offsetHeight ? foot.offsetHeight + 18 : 0) + 'px');
    };
    one.measure = () => { const r = (one.pinned ? element : watch).getBoundingClientRect(); // where the picture stands beside a whole section, it is that section that is in view or not
      one.top = r.top + scrollY; one.high = r.height; one.tall = one.pinned ? act.offsetHeight : 0; one.run = parseFloat(getComputedStyle(act, '::after').height) || 0; one.after = one.late ? one.late.offsetHeight + 12 : 0; if (one.late && !one.late.offsetHeight) one.after = 0; one.screen = one.half ? see.offsetHeight + one.t + one.f : 0; const s = see.getBoundingClientRect(); one.seeTop = s.top + scrollY - (one.shift || 0); one.seeHigh = s.height; const under = act.querySelector(':scope > .act__foot'); act.style.setProperty('--under', (under ? under.offsetHeight : 0) + 'px'); act.style.setProperty('--room', Math.max(0, Math.round(s.top - act.getBoundingClientRect().top)) + 'px'); };
    one.step = (y, vh, dt) => {
      let stuck = false; const at = one.top - y; const seen = at < vh * 1.5 && at + one.high > -vh * 0.3; if (film) film.near = at > vh || at + one.high < 0; const was = one.seen; one.seen = seen;
      if (!seen) { if (film) { film.seen = false; if (was) film.sleep(); } if (was === undefined || was) { one.goal = at > 0 ? start : 1; tell(one.goal); if (film) film.goal = one.goal; } return false; }
      let a; let b; const own = way && way(y, vh, one);
      if (own) [a, b] = own; else if (one.half) { b = one.top + one.high - one.screen - (one.after || 0); a = first ? 0 : b - one.run - vh * 0.3; stuck = y > b - one.run && y < b; } else if (one.pinned) { a = first ? 0 : one.before ? one.top + one.before.long * 0.62 : one.top - vh * from; b = one.after_ ? one.after_.two.top + one.after_.long * 0.1 : one.top + one.high - one.tall + vh * to; } else { a = first ? 0 : one.seeTop - vh * 0.8; b = one.seeTop + one.seeHigh - vh * 0.25; }
      const p = start + (1 - start) * (pace && one.pinned ? pace(clamp((y - a) / Math.max(1, b - a))) : clamp((y - a) / Math.max(1, b - a))); one.goal = p;
      // the picture is further away than the words, so it passes more slowly; and the light comes up as the camera comes down to it
      const over = one.pinned && !(one.after_ && at < 0) ? Math.max(0, at) || Math.min(0, at + one.high - one.tall) : 0; one.shift = tall.matches || act.matches('.act--gold') ? 0 : Math.round(-over * 0.3 * 10) / 10; // on a tall screen the words stand over and under the picture, so it keeps its place; so do the gold letters, which carry their own caption
      see.style.translate = one.shift ? '0 ' + one.shift + 'px' : ''; see.style.setProperty('--stay', -one.shift + 'px'); // the shade at the edges stays with the page while the picture slides under it
      // its edge is soft while it comes or goes, and it stays in full light
      const go = one.pinned && over < 0 && !one.after_ && !(one.last && root.classList.contains('is-final')) ? clamp(-over / vh / 0.22) : 0; const come = one.pinned && over > 0 && !one.under ? clamp(over / vh / 0.3) : 0;
      if (go !== one.go || come !== one.come) { one.go = go; one.come = come; element.classList.toggle('is-moving', go > 0 || come > 0); act.style.setProperty('--go', go.toFixed(3)); act.style.setProperty('--come', come.toFixed(3)); }
      if (one.slide) { const k = clamp((y - one.top - (one.before ? one.before.long : 0)) / one.slide); if (k !== one.k) { one.k = k; act.style.setProperty('--k', k.toFixed(4)); } }
      one.stuck = stuck; let more = false; let u = p;
      if (film) { film.goal = p; film.seen = true; more = film.step(dt); if (film.ready) u = film.x / (film.head.n - 1); }
      if (u !== one.u) { one.u = u; tell(u); }
      return more;
    };
    runs.push(one); if (film) near(watch, first ? '0px' : '2600px', () => { one.close = true; settled(film.load); });
    return one;
  }
  const settled = (go) => { const run_ = () => setTimeout(go, 60); if (document.readyState === 'complete') run_(); else addEventListener('load', run_, { once: true }); };

  // ---- From one scene to the next. Both stand on the same screen, one behind the other, and the phone is the one thing they share: each room is carried so that its
  // phone lies exactly on the other's, while a shaft of light goes across and leaves the next room where it has passed. Nothing is laid over anything else, and the words of one
  // scene are gone before the words of the next are there. Like everything here it stands where the scroll stands.
  const pacer = (points) => (p) => { let i = 1; while (i < points.length - 1 && p > points[i][0]) i += 1; const [a, u] = points[i - 1]; const [b, v] = points[i]; return u + (v - u) * clamp((p - a) / (b - a)); }; // where the visitor is given longer, and where less
  const joins = []; const beam = document.createElement('div'); beam.className = 'beam'; beam.setAttribute('aria-hidden', 'true');
  const edge = (one, which) => { // the upper edge of the phone, in points of the stage
    const [ratio, into, out, close] = one.pics[tall.matches ? 'port' : 'desk']; const [x0, y0, x1, y1] = which === 2 ? close : which ? out : into; const { x, y, w, h } = one.frame; const high = Math.max(h, w / ratio); const wide_ = high * ratio; const [px, py] = one.place;
    const at = (u, v) => [x + (w - wide_) * px + u * wide_, y + (h - high) * py + v * high]; return [...at(x0, y0), ...at(x1, y1)];
  };
  const carry = (one, from, [ax, ay, bx, by], aside = 0) => { // the turn, the size and the way that bring one edge onto another
    const { x, y } = one.frame; const vx = from[2] - from[0]; const vy = from[3] - from[1]; const wx = bx - ax; const wy = by - ay; const n = vx * vx + vy * vy; const a = (wx * vx + wy * vy) / n; const b = (wy * vx - wx * vy) / n; const sx = from[0] - x; const sy = from[1] - y;
    const how = 'matrix(' + [a, b, -b, a, ax - x - aside - (a * sx - b * sy), ay - y - (b * sx + a * sy)].map((v) => v.toFixed(5)).join(',') + ')'; one.layers.forEach((e) => { e.style.transformOrigin = '0 0'; e.style.transform = how; });
  };
  const loose = (one) => one.layers?.forEach((e) => { e.style.transform = ''; e.style.transformOrigin = ''; });
  const join = (j, y, dt) => {
    const { one, two } = j; let goal = clamp((y - two.top) / (j.long * 0.95)); const f = one.film;
    // behind a very fast hand the light waits until the scene it takes away has come to its end
    if (goal < 1 && goal > j.lead && f.on && f.seen && f.goal - f.x / (f.head.n - 1) > 0.15) goal = Math.max(j.lead, Math.min(goal, j.q || 0)); const near_ = y > two.top - innerHeight * 2 && y < two.top + j.long + innerHeight * 2;
    if (!near_ || j.q === undefined) j.q = goal; else { j.q += (goal - j.q) * (1 - Math.exp(-dt / 60)); if (Math.abs(goal - j.q) < 0.0015) j.q = goal; }
    const q = j.q; if (q === j.was) return false; const moving = q > 0 && q < 1; const had = j.was > 0 && j.was < 1; j.was = q;
    one.element.classList.toggle('is-gone', q >= 1); one.element.classList.toggle('is-past', q > 0.6); [one, two].forEach((e) => { e.act.classList.toggle('is-joining', moving); e.see.classList.toggle('is-rolling', moving && e.film.on); });
    if (!moving) { if (had || j.fresh) { loose(one); loose(two); one.act.style.webkitMaskImage = one.act.style.maskImage = ''; beam.classList.remove('is-on'); } j.fresh = false; if (q >= 1) one.act.style.setProperty('--say', 0); else one.act.style.removeProperty('--say'); two.root.style.setProperty('--say', q >= 1 ? 1 : 0); if (q <= 0) two.root.style.setProperty('--say', 0); return false; }
    one.act.style.setProperty('--rim', (1 - clamp(q / 0.16)).toFixed(3)); two.act.style.setProperty('--rim', clamp((q - 0.8) / 0.18).toFixed(3)); // off its place, a picture has soft edges
    one.act.style.setProperty('--say', (1 - clamp(q / 0.2)).toFixed(3)); two.root.style.setProperty('--say', clamp((q - 0.74) / 0.24).toFixed(3));
    const t = ease((q - 0.04) / 0.94); const a = edge(one, one.pics[tall.matches ? 'port' : 'desk'][3] ? 2 : 1); const b = edge(two, 0); const aside = two.aside && !tall.matches ? two.aside * two.frame.w : 0; b[0] += aside; b[2] += aside;
    const long = (e) => Math.hypot(e[2] - e[0], e[3] - e[1]); const turn = (e) => Math.atan2(e[3] - e[1], e[2] - e[0]); const la = long(a); const lb = long(b);
    // the phone never gets smaller than a room can bear without showing its own edge: it grows before the light has passed, and shrinks after it
    const k = lb > la ? ease(q / 0.6) : ease((q - 0.4) / 0.58); const size = (la + (lb - la) * k) * (1 + (j.push || 0) * Math.sin(Math.PI * clamp(q)) ** 2) / 2; const way_ = turn(a) + (turn(b) - turn(a)) * t; const mx = ((a[0] + a[2]) * (1 - t) + (b[0] + b[2]) * t) / 2; const my = ((a[1] + a[3]) * (1 - t) + (b[1] + b[3]) * t) / 2;
    const here = [mx - Math.cos(way_) * size, my - Math.sin(way_) * size, mx + Math.cos(way_) * size, my + Math.sin(way_) * size]; carry(one, a, here); carry(two, b.map((v, i) => (i % 2 ? v : v - aside)), here, aside);
    // the light goes the way the phone goes
    const right = b[0] + b[2] >= a[0] + a[2]; const soft = tall.matches ? 14 : 8; const run_ = clamp((q - j.lead) / (0.86 - j.lead)); const at = -soft - 8 + run_ * (116 + 2 * soft); const mask = 'linear-gradient(' + (right ? 98 : 262) + 'deg, transparent ' + (at - soft).toFixed(2) + '%, #000 ' + (at + soft).toFixed(2) + '%)'; one.act.style.webkitMaskImage = one.act.style.maskImage = mask;
    beam.classList.add('is-on'); beam.style.opacity = Math.sin(Math.PI * run_).toFixed(3); beam.style.transform = 'translateX(' + ((right ? at : 100 - at) - 50).toFixed(2) + 'vw) skewX(-8deg)';
    return q !== goal;
  };

  let on = 0; let then = 0;
  function frame(now) {
    const dt = Math.min(64, now - then || 16); then = now; const y = scrollY; const vh = innerHeight; let more = false;
    if (live()) { runs.forEach((one) => { if (one.step(y, vh, dt)) more = true; }); joins.forEach((j) => { if (join(j, y, dt)) more = true; }); const held = runs.some((one) => one.seen && one.stuck); if (held !== root.classList.contains('in-scene')) root.classList.toggle('in-scene', held); }
    on = more ? requestAnimationFrame(frame) : 0; if (!more) then = 0;
  }
  function wake() { on ||= requestAnimationFrame(frame); }
  // whoever came by a link to a place on the page is brought there again when the scenes above it have been measured, until they move by themselves
  let bound = performance.getEntriesByType('navigation')[0]?.type === 'navigate' ? decodeURIComponent(location.hash.slice(1)) : ''; const free = () => { bound = ''; }; ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach((name) => addEventListener(name, free, { once: true, passive: true }));
  let wide = 0;
  const lay = () => {
    // whoever stands at an ordinary part of the page still stands there after the scenes above it have been measured again
    const here = scrollY > 2 ? [...document.querySelectorAll('main h2, main h3, main li, main p')].find((e) => { const y = e.getBoundingClientRect().top; return y >= -4 && y < innerHeight * 0.8 && e.offsetHeight && !e.closest('.run, .shelf-run'); }) : null; const stood = here?.getBoundingClientRect().top;
    root.classList.toggle('is-live', live()); runs.forEach((one) => { one.fit(); one.element.classList.remove('is-lift', 'is-under', 'is-moving'); one.lift = one.under = false; one.before = one.after_ = null; loose(one); one.act.classList.remove('is-joining'); one.element.classList.remove('is-gone', 'is-past'); (one.root || one.element).style.removeProperty('--say'); one.act.style.removeProperty('--say'); one.act.style.webkitMaskImage = one.act.style.maskImage = ''; one.k = -1; one.go = one.come = 0; ['--go', '--come'].forEach((name) => one.act.style.removeProperty(name)); });
    // where one scene stands directly after another, the next one is already there, lit, behind it: the first is drawn up and away like a blind, and no dark falls between them
    document.querySelectorAll('.shelf-run').forEach((e) => {
      e.classList.remove('is-under', 'is-over', 'is-told'); const own = runs.find((one) => e.contains(one.element)); if (!own?.pinned) return; e.classList.add('is-told');
      // on a tall screen the words on what is free stand above and below the books, if there is room for both; if not, they come before the shelf
      const said = e.querySelector('.shelf-run__in'); const need = [...said.children].reduce((sum, one) => sum + one.offsetHeight, 0); own.apart = need + 90 > innerHeight * 0.58; e.classList.toggle('is-over', !own.apart);
    });
    joins.length = 0; beam.classList.remove('is-on'); if (!beam.parentElement) document.querySelector('main')?.append(beam);
    runs.forEach((one, i) => { one.element.style.zIndex = 20 - i; const next = one.element.nextElementSibling; const two = runs.find((other) => other.element === next || (next?.matches('.shelf-run') && next.contains(other.element))); if (!one.pinned || !two || two.apart) return;
      if (two.pinned || (next !== two.element && !tall.matches)) { two.under = two.pinned; one.lift = true; next.classList.add('is-under'); two.element.classList.add('is-under'); one.element.classList.add('is-lift'); two.root = next; const j = { one, two, fresh: true, push: one.push || 0, lead: one.lead || 0.14 }; one.after_ = two.before = j; joins.push(j); } });
    // the last scene keeps the foot of the page: the visit ends in full light, with the button
    const foot = document.querySelector('.footer'); const last = runs.find((one) => one.element.id === 'start'); const high = foot?.matches('.footer--home') ? foot.offsetHeight : 0; root.style.setProperty('--foot', high + 'px'); root.classList.add('is-final'); if (last) last.last = true;
    root.classList.toggle('is-final', Boolean(last?.pinned && high && (tall.matches ? last.see.offsetHeight > innerWidth * 0.82 : high < innerHeight * 0.24)));
    if (bound) document.getElementById(bound)?.scrollIntoView({ block: 'start', behavior: 'instant' }); else if (here) { const by = here.getBoundingClientRect().top - stood; if (Math.abs(by) > 1) scrollBy({ top: by, behavior: 'instant' }); }
    runs.forEach((one) => one.measure());
    joins.forEach((j) => { if (j.two.root !== j.two.element && !j.two.pinned) j.two.top = j.two.root.getBoundingClientRect().top + scrollY; j.long = Math.max(1, j.one.top + j.one.high - j.one.tall - j.two.top); [j.one, j.two].forEach((one) => { const f = one.film.canvas.parentElement; const q = f.getBoundingClientRect(); const s = one.see.getBoundingClientRect(); const g = one.pinned ? one.act.getBoundingClientRect() : s; one.frame = { x: q.left, y: q.top - g.top - (one.pinned ? one.shift || 0 : 0), w: q.width, h: q.height }; one.place = getComputedStyle(one.film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); one.layers = f.matches('.set, .table__in, [data-words]') ? [f] : [...f.querySelectorAll('.cine, .reel__still')]; }); });
    if (wide !== innerWidth) { wide = innerWidth; runs.forEach((one) => { if (one.film && one.close) one.film.load(); }); }
    if (!live()) runs.forEach((one) => { one.see.style.translate = ''; one.see.style.removeProperty('--stay'); one.film?.canvas.classList.remove('is-on'); one.tell(null); }); wake();
  };
  addEventListener('scroll', wake, { passive: true }); addEventListener('resize', lay); addEventListener('load', lay); calm.addEventListener('change', () => { wide = 0; lay(); });

  // Words that belong to a stretch of the way stand there while the page is in it: [[from, to], ...], one for each, and they change half way between two, so there is always a caption. As a still, the first one stands.
  const cues = (list, spans) => { let was = -2; return (u) => { let k = 0; if (u !== null) spans.forEach(([a], i) => { if (i && u >= (spans[i - 1][1] + a) / 2) k = i; }); if (k === was) return; was = k; list.forEach((one, i) => one.classList.toggle('is-on', i === k)); }; };

  window.DAVEN.roll = { runs, joins, roll, run, pacer, lay, wake, ease, clamp, cues, tall, cut, onto, scale, EDGE };
})();
