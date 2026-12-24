// Daven · davenapp.com: the scenes answer to the scroll. Nothing here moves by itself: where the page stands decides where the camera, the sun and the
// words stand, forwards and back, and when the scroll stops, everything stops. The page scrolls as any page does. Without this file, with reduced motion,
// or on a line too slow for it, every scene is a still picture with all its words.
(function scroll() {
  const { calm, near, onto, scale, EDGE } = window.DAVEN;
  const tall = matchMedia('(max-width: 40em), (max-aspect-ratio: 1/1)');
  const V = '104'; const link = navigator.connection;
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
    film.due = () => set !== '' && set !== 'none' && performance.now() - sought < 8000; let sought = 0; // its pictures are on their way: until they are here the words stay with the still
    film.load = () => {
      const mine = cut(); if (set === mine) return; set = mine; film.stop?.abort(); const stop = film.stop = new AbortController();
      [...clear.keys()].forEach(drop); blobs = []; busy = new Set(); film.ready = false; film.head = null; film.drawn = -1; film.on = false; film.flow = null; pane?.forget(); canvas.classList.remove('is-on'); sought = performance.now();
      if (thin() || !live()) { set = ''; return; }
      higher(); inTurn(canvas, () => Promise.resolve(set !== mine || stop.signal.aborted ? null : bring('assets/roll/' + name + '-' + mine + '.roll?v=' + V, stop, (head, i, blob, count) => {
        if (set !== mine) return;
        if (blob === undefined) { film.head = head; canvas.width = head.w; canvas.height = head.h; blobs = new Array(head.n); return; }
        blobs[i] = blob;
        // every second picture is here: enough to follow the hand. It sets out from the still, so nothing jumps.
        if (!film.ready && count >= head.n / 2) { film.ready = true; const look = film.seen && !film.near; film.x = look ? rest * (head.n - 1) : film.goal * (head.n - 1); fresh = look ? performance.now() : 0; wake();
          if (pane) movement('assets/roll/' + name + '-' + mine + '.flow?v=' + V, stop).then((flow) => { if (set === mine && flow) { film.flow = flow; wake(); } }).catch(() => {}); }
      })).catch(() => { if (!film.ready) set = 'none'; }));
    };
    // on a tall screen the sky, the wall and the leather go on above the picture: a strip of small pictures from the same camera, UP widths above it and IN into it
    const IN = 0.22; const rooms = { window: 19, dawn: 9, kedusha: 20, days: 36 }[name] || 0; const broad = name === 'kedusha'; const UP = () => (tall.matches ? 1.05 : 0.6); const airy = () => film.above === cut_(); const cut_ = () => (tall.matches ? 'tall' : 'wide'); let above = null; const sheet = document.createElement('canvas');
    const higher = () => { const which = cut_(); if (!rooms || above?.which === which || !(tall.matches || broad)) return; const strip = above = new Image(); above.which = which; film.above = ''; above.onload = () => { if (above !== strip) return; film.above = which; if (last_) film.sit(film.at); film.along?.(); }; above.onerror = () => {}; above.src = 'assets/room/' + name + (which === 'wide' ? '-desk' : '') + '.avif?v=' + V; };
    const BLUR = [[0, 0], ...[1.1, 2.3].flatMap((far, k) => Array.from({ length: 6 + k * 6 }, (_, i, n = 6 + k * 6) => [Math.cos((i / n) * 6.2832) * far, Math.sin((i / n) * 6.2832) * far]))];
    // The same room once more, small and out of focus, over the whole stage: on a tall screen it goes on above and below the picture, and it is what is left when the camera lets go of the focus.
    let wall = null; let lit = false; const rough = document.createElement('canvas'); rough.width = 40; let wallAt = -9; let last_ = null; const paint = (map, wide_, high) => {
      if (!wall) return; last_ = [map, wide_, high]; const at = film.at; if (!at) return; const ink = rough.getContext('2d'); const k = rough.width / at.W; const ratio = wide_ / high; const h = Math.max(at.h, at.w / ratio) * k; const w = h * ratio; const x = at.x * k + (at.w * k - w) * at.px; const y = at.y * k + (at.h * k - h) * at.py; const { width: W, height: H } = rough;
      ink.fillStyle = '#0d0a06'; ink.fillRect(0, 0, W, H); ink.drawImage(map, 0, 0, wide_, high, x, y, w, h);
      if (y > 0.5) { ink.save(); ink.translate(0, y); ink.scale(1, -1); ink.drawImage(map, 0, 0, wide_, high * 0.09, x, -1, w, y + 1); ink.restore(); }
      const low = y + h; if (low < H - 0.5) { ink.save(); ink.translate(0, H); ink.scale(1, -1); ink.drawImage(map, 0, high * 0.94, wide_, high * 0.06, x, 0, w, H - y - h + 1); ink.restore(); const fall = ink.createLinearGradient(0, low - 1, 0, Math.min(H, low + 9)); fall.addColorStop(0, 'rgba(13,10,6,0)'); fall.addColorStop(1, 'rgba(13,10,6,0.88)'); ink.fillStyle = fall; ink.fillRect(0, low - 1, W, H - low + 1); }
      // out of focus: the small picture laid over itself a little to every side, once for each picture of the film. A filter would do it again for every movement of the page, and a small phone cannot
      const soft = wall.getContext('2d'); const S = wall.width / W; soft.globalCompositeOperation = 'source-over'; BLUR.forEach(([dx, dy], i) => { soft.globalAlpha = 1 / (i + 1); soft.drawImage(rough, dx * S, dy * S, wall.width, wall.height); });
      if (airy()) {
        const e = wall.width / at.W / 1.02; const wide = h / k * ratio; const left = at.x + (at.w - wide) * at.px; const roof = at.y + (at.h - h / k) * at.py; const cell = above.naturalWidth / rooms; const tallness = above.naturalHeight; const place = clamp(film.drawn >= 0 && film.head ? film.drawn / (film.head.n - 1) : rest) * (rooms - 1); const a = Math.floor(place); const pen_ = sheet.getContext('2d'); sheet.width = cell; sheet.height = tallness;
        pen_.drawImage(above, a * cell, 0, cell, tallness, 0, 0, cell, tallness); if (place > a) { pen_.globalAlpha = place - a; pen_.drawImage(above, (a + 1) * cell, 0, cell, tallness, 0, 0, cell, tallness); pen_.globalAlpha = 1; }
        const out = pen_.createLinearGradient(0, tallness * (1 - 0.7 * IN / (UP() + IN)), 0, tallness); out.addColorStop(0, '#000'); out.addColorStop(1, 'transparent'); pen_.globalCompositeOperation = 'destination-in'; pen_.fillStyle = out; pen_.fillRect(0, 0, cell, tallness);
        soft.globalAlpha = 1; const y0 = (roof - UP() * wide) * e; if (y0 > 0) soft.drawImage(sheet, 0, 0, cell, 2, left * e, 0, wide * e, y0 + 1); soft.drawImage(sheet, left * e, y0, wide * e, (UP() + IN) * wide * e);
      } else if (lit) { soft.globalCompositeOperation = 'lighter'; soft.globalAlpha = 0.7; soft.drawImage(wall, 0, 0); } soft.globalAlpha = 1;
    };
    film.room = (act, see) => {
      wall = document.createElement('canvas'); wall.className = 'wall'; wall.width = 120; wall.height = 240; rough.height = 80; lit = act.matches('.act--gold'); wall.setAttribute('aria-hidden', 'true'); wall.act = act; wall.see = see; act.prepend(wall); const still = see.querySelector('img:not(.glass img)'); if (!still) return;
      const first = () => still.decode().then(() => { if (!film.on && still.naturalWidth) paint(still, still.naturalWidth, still.naturalHeight); }).catch(() => {}); if (still.complete) first(); still.addEventListener('load', first);
    };
    film.sit = (at) => { film.at = at; if (!at) return; if (!wall) return; const h = Math.max(20, Math.round(40 * at.H / at.W)); const fine = airy() ? 320 : 120; if (rough.height !== h || wall.width !== fine) { rough.height = h; wall.width = fine; wall.height = Math.round(h * fine / 40); } wallAt = -9; if (last_) { const map = film.on ? clear.get(Math.round(film.drawn)) : last_[0] instanceof HTMLImageElement ? last_[0] : null; if (map) try { paint(map, map.naturalWidth || map.width, map.naturalHeight || map.height); } catch { /* the next picture paints it */ } } };
    film.wall = () => wall;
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
      if (!film.seen) film.x = to; else if (wait && film.drawn < 0) { /* this first picture is the still's own */ } else { const slow = fresh && performance.now() - fresh < 900 ? 320 : film.haste ? 40 : 95; film.x = onward(film.x + Math.sign(gap) * Math.min(Math.abs(gap), Math.min(film.gentle && !film.haste ? dt * film.gentle : 1e3, Math.max(Math.abs(gap) * (1 - Math.exp(-dt / slow)), dt * 0.014)))); if (Math.abs(to - film.x) < 0.03) { film.x = to; fresh = 0; } }
      if (gap) way = Math.sign(gap); work();
      const a = Math.floor(film.x); const f = film.x - a;
      let i = a; let mix = 0;
      if (clear.has(a) && (f < 0.02 || clear.has(a + 1))) mix = f < 0.02 ? 0 : f; else i = nearest(Math.round(film.x), 10);
      if (i >= 0 && i + mix !== film.drawn) {
        if (!pane) { pen.globalAlpha = 1; pen.drawImage(clear.get(i), 0, 0, canvas.width, canvas.height); if (mix) { pen.globalAlpha = mix; pen.drawImage(clear.get(i + 1), 0, 0, canvas.width, canvas.height); } } else if (!pane.draw(i, clear.get(i), mix ? clear.get(i + 1) : null, mix, film.flow)) return false;
        film.drawn = i + mix; asked = -1; if (Math.abs(film.drawn - wallAt) >= 1) { wallAt = film.drawn; const map = clear.get(i); paint(map, map.width, map.height); }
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
  function run(element, { film = null, tell = () => {}, from = 0.7, to = 0.45, first = false, way = null, hold = null, watch = element, start = 0, pace = null, pics = null, then: after = null, soon = null }) {
    const act = element.querySelector('.act__stage') || element; const see = element.querySelector('.act__see'); if (see && film) film.room(act, see);
    const one = { element, act, see, film, tell, pics, after_all: after, u: -1, top: 0, high: 0, tall: 0, pinned: false };
    one.fit = () => {
      element.classList.remove('is-pinned', 'is-half'); one.half = false; one.inside = !tall.matches && element.matches('.shelf-run__stage'); if (film && see) film.home(one.inside); if (!live()) { one.pinned = false; return; }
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
      element.classList.add('is-half'); const stay = act.querySelector('[data-stay]'); const foot = act.querySelector(':scope > .act__foot'); one.t = stay ? Math.round((stay.offsetHeight + 24) * devicePixelRatio) / devicePixelRatio : 0; const late = foot && 'late' in foot.dataset; one.f = foot && !late && foot.offsetHeight ? foot.offsetHeight + 12 : 0; one.late = late ? foot : null;
      if (film) film.home(true);
      one.half = one.t + one.f + 200 <= innerHeight; element.classList.toggle('is-half', one.half); element.style.setProperty('--t', one.t + 'px'); element.style.setProperty('--f', one.f + 'px'); element.style.setProperty('--l', (late && foot.offsetHeight ? foot.offsetHeight + 18 : 0) + 'px');
    };
    one.measure = () => { const r = (one.pinned ? element : watch).getBoundingClientRect(); // where the picture stands beside a whole section, it is that section that is in view or not
      one.top = r.top + scrollY; one.high = r.height; one.tall = one.pinned ? act.offsetHeight : 0; one.run = parseFloat(getComputedStyle(act, '::after').height) || 0; one.after = one.late ? one.late.offsetHeight + 12 : 0; if (one.late && !one.late.offsetHeight) one.after = 0; one.screen = one.half ? see.offsetHeight + one.t + one.f : 0; const s = see.getBoundingClientRect(); one.seeTop = s.top + scrollY - (one.shift || 0); one.seeHigh = s.height; const under = act.querySelector(':scope > .act__foot'); act.style.setProperty('--under', (under ? under.offsetHeight : 0) + 'px'); act.style.setProperty('--room', Math.max(0, Math.round(s.top - act.getBoundingClientRect().top)) + 'px'); };
    one.step = (y, vh, dt) => {
      let stuck = false; const at = one.top - y; if (soon && at < vh * 3) { soon(); soon = null; } const kept = joins.some((j) => (j.moving || j.due) && (j.one === one || j.two === one)); const seen = kept || (at < vh * 1.5 && at + one.high > -vh * 1.2); if (film) film.near = at > vh || at + one.high < 0; const was = one.seen; one.seen = seen;
      if (!seen) { if (film) { film.seen = false; if (was) film.sleep(); } if (was === undefined || was) { one.goal = at > 0 ? start : 1; tell(one.goal); if (film) film.goal = one.goal; } return false; }
      let a; let b; const own = way && way(y, vh, one);
      if (own) [a, b] = own; else if (one.half) { b = one.top + one.high - one.screen - (one.after || 0); a = first ? 0 : b - one.run - vh * 0.3; stuck = y > b - one.run && y < b; } else if (one.pinned) { a = first ? 0 : one.before ? one.top + one.before.long * (one.before.exact ? 0.97 : 0.62) : one.top - vh * from; b = one.after_ ? one.after_.two.top + (one.after_.exact ? -vh * 0.02 : one.after_.long * 0.1) : one.top + one.high - one.tall + vh * to; } else { a = first ? 0 : one.seeTop - vh * 0.8; b = one.seeTop + one.seeHigh - vh * 0.25; }
      const p = one.after_?.exact && one.after_.q > 0 && one.after_.q < 1 ? 1 : one.before?.exact && one.before.q > 0 && one.before.q < 1 ? 0 : start + (1 - start) * (pace && (one.pinned || one.held) ? pace(clamp((y - a) / Math.max(1, b - a))) : clamp((y - a) / Math.max(1, b - a))); one.goal = p;
      // the picture is further away than the words, so it passes more slowly; and the light comes up as the camera comes down to it
      const over = one.pinned && !kept && !(one.after_ && at < 0) ? Math.max(0, at) || Math.min(0, at + one.high - one.tall) : 0; one.shift = tall.matches || act.matches('.act--gold, .act--morning') ? 0 : Math.round(-over * 0.3 * 10) / 10; // on a tall screen the words stand over and under the picture, so it keeps its place; so do the gold letters, which carry their own caption
      see.style.translate = one.shift ? '0 ' + one.shift + 'px' : ''; see.style.setProperty('--stay', -one.shift + 'px'); // the shade at the edges stays with the page while the picture slides under it
      // its edge is soft while it comes or goes, and it stays in full light
      const go = one.pinned && over < 0 && !one.after_ && !(one.last && root.classList.contains('is-final')) ? clamp(-over / vh / 0.22) : 0; const come = one.pinned && over > 0 && !one.under ? clamp(over / vh / 0.3) : 0;
      if (go !== one.go || come !== one.come) { one.go = go; one.come = come; element.classList.toggle('is-moving', go > 0 || come > 0); act.style.setProperty('--go', go.toFixed(3)); act.style.setProperty('--come', come.toFixed(3)); }
      if (one.slide) { const k = clamp((y - one.top - (one.before ? one.before.long : 0)) / one.slide); if (k !== one.k) { one.k = k; act.style.setProperty('--k', k.toFixed(4)); } }
      one.stuck = stuck; let more = false; let u = p;
      if (film) { film.goal = film.whole_ ? film.whole_(p) : p; film.seen = true; more = film.step(dt); if (film.ready) u = film.x / (film.head.n - 1); else if (film.holds && film.due()) u = 0; }
      if (u !== one.u || film?.drawn !== one.shows) { one.u = u; one.shows = film?.drawn; tell(u); } // what lies on the picture goes by the picture that is really there
      camera(one, u);
      // what goes on after the last picture, on the same screen
      if (after && one.pinned) { const raw = clamp((y - a) / Math.max(1, b - a)); one.on = one.on === undefined || !film.on ? raw : one.on + Math.max(-dt / 900, Math.min(dt / 900, (raw - one.on) * (1 - Math.exp(-dt / 95)))); if (Math.abs(raw - one.on) < 0.0008) one.on = raw; after(film.on && film.x >= film.head.n - 1.01 ? one.on : 0, one); if (one.lens) camera(one, u); if (one.on !== raw) more = true; }
      return more;
    };
    runs.push(one); if (film) near(watch, first ? '0px' : '2600px', () => { one.close = true; settled(film.load); });
    return one;
  }
  const settled = (go) => { const run_ = () => setTimeout(go, 60); if (document.readyState === 'complete') run_(); else addEventListener('load', run_, { once: true }); };

  // ---- From one scene to the next. Every passage has a cause of its own, one that a camera in a real house would meet: night falls round the lit phone and day comes up; the camera goes
  // into the page and out of it; the leather turns out to be the cover of the siddur on the sill; it goes past the wall into the next room; it lets go of the focus and finds the books. Two pictures
  // are never seen through each other, the words of one scene are gone before the words of the next are there, and like everything here it stands where the scroll stands.
  const pacer = (points) => (p) => { let i = 1; while (i < points.length - 1 && p > points[i][0]) i += 1; const [a, u] = points[i - 1]; const [b, v] = points[i]; return u + (v - u) * clamp((p - a) / (b - a)); }; // where the visitor is given longer, and where less
  const joins = []; const made = (name) => { const e = document.createElement('div'); e.className = name; e.setAttribute('aria-hidden', 'true'); return e; }; const dusk = made('dusk'); const gleam = made('gleam'); const jamb = made('jamb'); const leaf = made('leaf'); gleam.append(document.createElement('i')); { const [a, b] = ['chan', 'kedusha'].map((n) => '<img alt="" width="402" height="874" data-src="assets/app/page-' + n + '.avif" />'); leaf.innerHTML = a + b + '<div><b>' + a + '</b><b>' + b + '<s></s></b></div>'; }
  const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t); const form = () => (tall.matches ? 'port' : 'desk');
  const spot = (one, points) => { const ratio = one.pics[form()][0]; const { x, y, w, h } = one.frame; const high = Math.max(h, w / ratio); const wide_ = high * ratio; const [px, py] = one.place; return points.map((v, i) => (i % 2 ? y + (h - high) * py + v * high : x + (w - wide_) * px + v * wide_)); }; // from parts of the picture to points of the stage
  // the 3 x 3 that lays a square of one onto four corners, and its way back
  const square = ([x0, y0, x1, y1, x2, y2, x3, y3]) => { const dx1 = x1 - x2; const dx2 = x3 - x2; const sx = x0 - x1 + x2 - x3; const dy1 = y1 - y2; const dy2 = y3 - y2; const sy = y0 - y1 + y2 - y3; const d = dx1 * dy2 - dx2 * dy1; const g = (sx * dy2 - dx2 * sy) / d; const h = (dx1 * sy - sx * dy1) / d; return [x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h, 1]; };
  const back = ([a, b, c, d, e, f, g, h, i]) => [e * i - f * h, c * h - b * i, b * f - c * e, f * g - d * i, a * i - c * g, c * d - a * f, d * h - e * g, b * g - a * h, a * e - b * d];
  const times = (m, n) => [0, 1, 2].flatMap((r) => [0, 1, 2].map((c) => m[r * 3] * n[c] + m[r * 3 + 1] * n[c + 3] + m[r * 3 + 2] * n[c + 6]));
  const lay3 = (e, m) => { const [a, b, c, d, f, g, h, i, k] = m.map((v) => v / m[8]); e.style.transformOrigin = '0 0'; e.style.transform = 'matrix3d(' + [a, d, 0, h, b, f, 0, i, 0, 0, 1, 0, c, g, 0, k].map((v) => v.toFixed(8)).join(',') + ')'; };
  const carry = (one, from, here, full) => { const shift = (q) => q.map((v, i) => v - (i % 2 ? one.frame.y : one.frame.x)); let m = times(square(shift(here)), back(square(shift(from)))); if (full) { /* the right edge of the picture never comes into the screen: it moves over by what is missing */ const { w, h } = one.frame; const miss = w + 1 - Math.min(...[0, h].map((y) => (m[0] * w + m[1] * y + m[2]) / (m[6] * w + m[7] * y + m[8]))); if (miss > 0) { here.forEach((v, i) => { if (i % 2 === 0) here[i] = v + miss; }); m = times([1, 0, miss, 0, 1, 0, 0, 0, 1], m); } } one.layers.forEach((e) => lay3(e, m)); follow(one, m); }; // brings what stands on one set of corners onto another, and the room with it
  // the room above goes with the picture, about the same point; its box is 1.02 of the stage, which its drawing allows for
  const follow = (one, m) => { if (!one.film) return; one.film.along = () => follow(one, m); const wall = one.film.above && one.film.wall(); if (!wall) return; const { x, y } = one.frame; const S = 1.02; const put = (a, b, z) => [z, 0, a, 0, z, b, 0, 0, 1]; lay3(wall, times(put(0, 0, 1 / S), times(put(x, y, 1), times(m, times(put(-x, -y, 1), put(0, 0, S)))))); };
  const zoom = (one, [cx, cy], [tx, ty], k) => { const { x, y } = one.frame; one.layers.forEach((e) => { e.style.transformOrigin = '0 0'; e.style.transform = 'translate(' + (tx - x - (cx - x) * k).toFixed(2) + 'px,' + (ty - y - (cy - y) * k).toFixed(2) + 'px) scale(' + k.toFixed(5) + ')'; }); follow(one, [k, 0, tx - x - (cx - x) * k, 0, k, ty - y - (cy - y) * k, 0, 0, 1]); };
  // where a scene has a camera of its own, it is there whenever no passage has the scene in hand
  const camera = (one, u) => { if (!one.lens || !one.layers || one.before?.q < 1 || one.after_?.q > 0) { one.z = -1; return; } const [px_, py, z] = one.pinned ? one.lens(one, u) : [0, 0, 1]; const px = Math.min(one.frame.x + one.frame.w, Math.max(one.frame.x, px_)); /* a point outside the picture would draw its edge into the screen */ if (z !== one.z) { one.z = z; if (z > 1) zoom(one, [px, py], [px, py], z); else loose(one); } };
  const loose = (one) => { const room = one.film?.wall(); if (room) { room.style.transform = ''; one.film.along = null; } one.layers?.forEach((e) => { e.style.transform = ''; e.style.transformOrigin = ''; e.style.opacity = ''; e.style.removeProperty('--e'); }); one.asleep?.(0); one.act.classList.remove('is-open', 'is-soft'); one.act.style.clipPath = one.act.style.opacity = one.act.style.transform = one.see.style.opacity = ''; };
  const night = (v) => { dusk.style.opacity = v.toFixed(3); dusk.style.background = ''; };
  // the outline of a phone's glass on four corners, or of the whole phone when it is let out by a part of its width
  const outline = (q, out = 0) => { const N = [0, 1, 2, 3]; const unit = (i, k) => { const dx = q[k * 2] - q[i * 2]; const dy = q[k * 2 + 1] - q[i * 2 + 1]; const l = Math.hypot(dx, dy); return [dx / l, dy / l]; }; const wide_ = Math.hypot(q[2] - q[0], q[3] - q[1]); const g = wide_ * out; const r = wide_ * (0.145 + out);
    return N.map((i) => { const p = unit(i, (i + 3) % 4); const n = unit(i, (i + 1) % 4); const x = q[i * 2] - (p[0] + n[0]) * g; const y = q[i * 2 + 1] - (p[1] + n[1]) * g; const at = (u) => (x + u[0] * r).toFixed(1) + ' ' + (y + u[1] * r).toFixed(1); return (i ? 'L' : 'M') + at(p) + 'Q' + x.toFixed(1) + ' ' + y.toFixed(1) + ' ' + at(n); }).join('') + 'Z'; };
  const PASS = {
    // Shabbos goes out: the candles burn low, the night passes over the room, and behind it stands a weekday morning. The phone stays where it is and only its glass takes the light
    night(j, q, { one, two, a, b, W, H }) {
      const here = mix(a, b, ease((q - 0.1) / 0.44)); carry(one, a, here); carry(two, b, here); one.layers.forEach((e) => e.style.setProperty('--e', (1 - ease(q / 0.16)).toFixed(3))); const l = Math.min(here[0], here[6]); const r = Math.max(here[2], here[4]);
      const k = clamp((q - 0.35) / 0.32); const x = q < 0.35 ? W * 1.6 + (r + (r - l) * 0.08 - W * 1.6) * (q / 0.35) : q > 0.67 ? l - (r - l) * 0.08 + (-W * 0.6 - l) * ((q - 0.67) / 0.33) : r - (r - l) * (k * 1.16 - 0.08);
      const low = ease(q / 0.34) * 0.66; const day = (1 - ease((q - 0.38) / 0.46)) * 0.8; const p = (d) => ((x / W + d) * 100).toFixed(2) + '%'; const dark = (v) => 'rgb(8 6 4 / ' + v.toFixed(3) + ')';
      dusk.style.opacity = 1; dusk.style.background = 'linear-gradient(97deg,' + (q < 0.35 ? dark(low * 1.5) + ' 2%,' + dark(low) + ' 16%,' : '') + dark(low) + ' ' + p(-0.4) + ',' + dark(0.94) + ' ' + p(-0.08) + ',' + dark(0.94) + ' ' + p(0.04) + ',' + dark(day) + ' ' + p(0.3) + ')'; dusk.style.clipPath = 'path(evenodd,"M-9 -9H' + (W + 9) + 'V' + (H + 9) + 'H-9Z' + outline(here, 0.05) + '")';
      const lean = (r - l) * 0.05; one.act.style.clipPath = q <= 0.35 ? '' : q >= 0.67 ? 'inset(0 100% 0 0)' : 'polygon(0 0,' + (x + lean).toFixed(1) + 'px 0,' + (x - lean).toFixed(1) + 'px 100%,0 100%)';
      gleam.classList.toggle('is-on', k > 0 && k < 1); gleam.style.clipPath = 'path("' + outline(here) + '")'; gleam.firstElementChild.style.cssText = 'width:' + ((r - l) * 0.5).toFixed(1) + 'px;transform:translateX(' + (x - (r - l) * 0.25).toFixed(1) + 'px) skewX(-6deg)';
    },
    // into the page, along it as a thumb would move it, and out of it again
    page(j, q, { one, two, a, b, W, H }) {
      const wide_ = tall.matches ? Math.max(W, H * 0.4614) : W * 0.5; const high = wide_ * 2.1741; const x = (W - wide_) / 2; const y = tall.matches ? (H - high) / 2 : -high * 0.1; const full = [x, y, x + wide_, y, x + wide_, y + high, x, y + high]; const into = ease(q / 0.42); const out = ease((q - 0.58) / 0.42);
      const here = q < 0.5 ? mix(a, full, into) : mix(full, b, out); carry(one, a, mix(a, full, into)); carry(two, b, mix(full, b, out)); one.act.style.opacity = q < 0.5 ? 1 : 0; night(0.94 * Math.min(ease(q / 0.4), 1 - ease((q - 0.6) / 0.38))); dusk.style.clipPath = '';
      leaf.classList.add('is-on'); const m = square(here); lay3(leaf, [m[0] / 402, m[1] / 874, m[2], m[3] / 402, m[4] / 874, m[5], m[6] / 402, m[7] / 874, 1]); leaf.style.opacity = Math.min(1, q / 0.05, (1 - q) / 0.09).toFixed(3); const p = ease((q - 0.3) / 0.4); leaf.style.setProperty('--p', p.toFixed(4));
      // the line with the Name comes in whole or not at all, never over an edge
      leaf.classList.toggle('is-hush', p < 0.86 || Math.max(here[1] + (here[7] - here[1]) * 0.79, here[3] + (here[5] - here[3]) * 0.79) > H);
    },
    // the lamp over the leather goes out while the camera leans into it; it comes away again, and the leather was the siddur on the sill
    cover(j, q, { one, two, W, H }) {
      const book = tall.matches ? [0.066, 0.62, 9] : [0.2, 0.57, 5]; const mid = [W * 0.5, H * 0.5]; const lean = spot(one, tall.matches ? [0.5, 0.3] : [0.42, 0.48]); const k = ease(q / 0.5); zoom(one, lean, mix(lean, mid, k), 3.4 ** k);
      const c = spot(two, book.slice(0, 2)); const [px, py, z] = two.lens ? two.lens(two, two.u) : [0, 0, 1]; const v = 1 - ease((q - 0.34) / 0.52); const s = z * (book[2] / z) ** v; zoom(two, c, mix([px + (c[0] - px) * z, py + (c[1] - py) * z], mid, clamp((s - z) / (book[2] - z))), s); [one, two].forEach((e) => e.act.classList.add('is-open')); one.asleep?.(q); one.act.style.opacity = (1 - ease((q - 0.4) / 0.16)).toFixed(3); night(0.42 * ease(q / 0.42) * (1 - ease((q - 0.48) / 0.34))); dusk.style.clipPath = '';
    },
    // past the wall and into the next room
    wall(j, q, { one, two, W }) { if (one.lens) { const [px, py, z] = one.lens(one, one.u ?? 1); zoom(one, [px, py], [px, py], z); } const thick = W * (tall.matches ? 0.42 : 0.3); const x = ease((q - 0.03) / 0.94) * (W + thick); one.act.style.transform = 'translateX(' + (-x).toFixed(1) + 'px)'; two.act.style.transform = 'translateX(' + (W + thick - x).toFixed(1) + 'px)'; jamb.classList.add('is-on'); jamb.style.width = (thick + 2).toFixed(1) + 'px'; jamb.style.transform = 'translateX(' + (W - x - 1).toFixed(1) + 'px)'; night(0); },
    // the camera lets go of the focus, and finds it again on the books
    focus(j, q, { one, two }) { if (one.lens) { const [px, py, z] = one.lens(one, one.u ?? 1); zoom(one, [px, py], [px, py], z); } [one, two].forEach((e) => e.act.classList.add('is-soft')); [[one, 1 - ease(q / 0.36)], [two, ease((q - 0.62) / 0.36)]].forEach(([e, v]) => { (e.inside ? e.layers : [e.see]).forEach((x) => { x.style.opacity = v.toFixed(3); }); }); one.act.style.opacity = (1 - ease((q - 0.34) / 0.3)).toFixed(3); night(0); },
  };
  const STILL = 0.0004; // a passage that has taken hold of both scenes and has not yet moved
  const join = (j, y, dt, leap) => {
    const { one, two } = j; let goal = clamp((y - two.top) / (j.long * 0.95)); const f = one.film;
    // behind a very fast hand the passage waits until the scene it takes away has come to its end
    if (goal < 1 && goal > j.lead && f.on && f.seen && f.goal - f.x / (f.head.n - 1) > 0.15) goal = Math.max(j.lead, Math.min(goal, j.q || 0));
    // behind a hand that flings the page the passages stand in a line: one ends before the next begins, no scene is left out, and the longer the line, the quicker they go. Only a true jump, to a link or by a key, goes past them
    j.goal = goal; const line = joins.filter((x) => x !== j && x.q !== undefined && Math.abs((x.goal ?? x.q) - x.q) > 0.5).length; one.film.haste = two.film.haste = line > 0;
    const due = !leap && ((j.q <= 0 && goal > 0 && j.prev?.q < 1) || (j.q >= 1 && goal < 1 && j.next?.q > 0)); if (j.due && !due) j.was = -1; j.due = due; if (due) return true;
    // the light goes the whole way across the glass, so nobody is left with half of one day and half of another
    if (j.kind === 'night' && !leap && goal > 0.33 && goal < 0.69) goal = goal < 0.5 ? 0.33 : 0.69;
    // where the two phones have to lie on each other, neither scene sets out before it stands at that very place
    if (leap) { j.wait = false; j.held = 0; } else if (j.exact && j.q !== undefined) {
      const g = two.film; j.wait = false;
      if (j.q <= STILL && goal > 0 && f.on && f.seen && f.x < (f.head.n - 1) * 0.985) { goal = STILL; j.wait = true; }
      else if (j.q >= 1 - STILL && goal < 1 && g.on && g.seen && g.x > (g.head.n - 1) * 0.015) { goal = 1 - STILL; j.wait = true; }
      // it waits for a moment only: a picture that is late never holds the page
      if (j.wait) { j.held = (j.held || 0) + dt; if (j.held > (line ? 500 : 1100)) { j.wait = false; goal = goal === STILL ? 0.01 : 0.99; } } else j.held = 0;
    }
    if (leap || j.q === undefined) j.q = goal; else { const gap = goal - j.q; const by = Math.min(0.26, (dt * (1 + line * 0.5)) / 240, Math.max(Math.abs(gap) * (1 - Math.exp((-dt * (1 + line * 0.6)) / 60)), (dt * (1 + line)) / 1200)); // never less than four pictures, and on a quick phone some fifteen: a flick is a quick move, not a flash
      const go = j.kind === 'night' && j.q > 0.32 && j.q < 0.7 && !line ? Math.min(by, dt / 1000) : by; j.q = Math.abs(gap) <= go ? goal : j.q + Math.sign(gap) * go; }
    const q = j.q; if (q === j.was) return Boolean(j.wait); const moving = q > 0 && q < 1; const had = j.was === -1 || (j.was > 0 && j.was < 1); j.was = q;
    one.element.classList.toggle('is-gone', q >= 1); one.element.classList.toggle('is-past', q > 0.6); j.moving = moving; const held = (e) => joins.some((x) => (x.moving || x.due) && (x.one === e || x.two === e)); // a scene may be in the hands of two passages at once, when the page is flung
    [one, two].forEach((e) => { const yes = held(e); e.act.classList.toggle('is-joining', yes); e.see.classList.toggle('is-rolling', yes && e.film.on); });
    if (!moving) { if (had || j.fresh) { [one, two].forEach((e) => { if (!held(e)) { loose(e); e.z = -1; if (e.u !== undefined) camera(e, e.u); } }); if (!joins.some((x) => x.moving)) [dusk, gleam, jamb, leaf].forEach((e) => e.classList.remove('is-on')); } j.fresh = false; if (q >= 1) one.act.style.setProperty('--say', 0); else one.act.style.removeProperty('--say'); two.root.style.setProperty('--say', q >= 1 ? 1 : 0); return had; } // once more round, so both scenes go on from where the page now stands
    one.act.style.setProperty('--say', (1 - clamp(q / 0.2)).toFixed(3)); two.root.style.setProperty('--say', clamp((q - j.late) / (0.99 - j.late)).toFixed(3)); dusk.classList.add('is-on');
    const room = { one, two, W: root.clientWidth, H: one.act.offsetHeight }; const [, , out] = one.pics[form()]; const [, into] = two.pics[form()]; if (out) room.a = spot(one, out); if (into) room.b = spot(two, into); PASS[j.kind](j, q, room);
    return q !== goal;
  };

  let on = 0; let then = 0; let from = null; let off = 0;
  function frame(now) {
    const gone = then ? now - then : 16; const dt = Math.min(100, gone || 16); then = now; const y = scrollY; const vh = innerHeight; let more = false;
    // no hand goes faster than some ten screens a second. And where the last of these scenes has gone up out of sight, nothing is left to be seen of a passage
    const end = joins.length ? joins[joins.length - 1].end : 0; const leap = from === null || Math.abs(y - from) > vh * (2.5 + gone / 100) || y >= end || from >= end; from = y;
    if (live()) { runs.forEach((one) => { if (one.step(y, vh, dt)) more = true; }); joins.forEach((j) => { if (join(j, y, dt, leap)) more = true; });
      // a page that is already further on takes the held scene up with it
      const up = joins.length && joins.some((j) => j.moving || j.due) ? Math.max(0, Math.round(y - end + (joins[joins.length - 1].two.tall || vh))) : 0; if (up !== off) { off = up; root.style.setProperty('--off', -up + 'px'); } const held = runs.some((one) => one.seen && one.stuck); if (held !== root.classList.contains('in-scene')) root.classList.toggle('in-scene', held); }
    on = more ? requestAnimationFrame(frame) : 0; if (!more) then = 0;
  }
  function wake() { on ||= requestAnimationFrame(frame); }
  // whoever came by a link to a place on the page is brought there again when the scenes above it have been measured, until they move by themselves
  let bound = performance.getEntriesByType('navigation')[0]?.type === 'navigate' ? decodeURIComponent(location.hash.slice(1)) : ''; const free = () => { bound = ''; }; ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach((name) => addEventListener(name, free, { once: true, passive: true }));
  const seat = (one) => { const f = one.film.canvas.parentElement; const q = f.getBoundingClientRect(); const s = one.see.getBoundingClientRect(); const g = one.pinned ? one.act.getBoundingClientRect() : s; one.frame = { x: q.left, y: q.top - g.top - (one.pinned ? one.shift || 0 : 0), w: q.width, h: q.height }; one.place = getComputedStyle(one.film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); one.layers = f.matches('.set, .table__in, [data-words]') ? [f] : [...f.querySelectorAll('.cine, .reel__still')]; };
  let wide = 0;
  const lay = () => {
    // whoever stands at an ordinary part of the page still stands there after the scenes above it have been measured again
    const here = scrollY > 2 ? [...document.querySelectorAll('main h2, main h3, main li, main p')].find((e) => { const y = e.getBoundingClientRect().top; return y >= -4 && y < innerHeight * 0.8 && e.offsetHeight && !e.closest('.run, .shelf-run'); }) : null; const stood = here?.getBoundingClientRect().top;
    root.classList.toggle('is-live', live()); runs.forEach((one) => { one.fit(); one.element.classList.remove('is-lift', 'is-under', 'is-moving'); one.lift = one.under = false; one.before = one.after_ = null; loose(one); one.act.classList.remove('is-joining'); one.element.classList.remove('is-gone', 'is-past'); (one.root || one.element).style.removeProperty('--say'); one.act.style.removeProperty('--say'); one.k = -1; one.go = one.come = 0; ['--go', '--come'].forEach((name) => one.act.style.removeProperty(name)); });
    // where one scene stands directly after another, the next one is already there, lit, behind it: the first is drawn up and away like a blind, and no dark falls between them
    document.querySelectorAll('.shelf-run').forEach((e) => {
      e.classList.remove('is-under', 'is-over', 'is-told', 'is-held'); const own = runs.find((one) => e.contains(one.element)); if (!own) return; own.held = false;
      // on a wide screen the shelf holds its place and each of its three sayings has the screen to itself, if every one of them fits
      if (live() && !tall.matches && !own.pinned) { e.classList.add('is-held'); own.held = [...e.querySelectorAll(':scope > .act__say')].every((say) => { const all = [...say.children]; return all.at(-1).getBoundingClientRect().bottom - all[0].getBoundingClientRect().top < innerHeight - 110; }); e.classList.toggle('is-held', own.held); }
      if (!own.pinned) return; e.classList.add('is-told');
      // on a tall screen the words on what is free stand above and below the books, if there is room for both; if not, they come before the shelf
      const said = e.querySelector('.shelf-run__in'); const need = [...said.children].reduce((sum, one) => sum + one.offsetHeight, 0); own.apart = need + 90 > innerHeight * 0.58; e.classList.toggle('is-over', !own.apart);
    });
    joins.length = 0; [dusk, gleam, jamb, leaf].forEach((e) => { e.classList.remove('is-on'); if (!e.parentElement) document.querySelector('main')?.append(e); }); const pages = [...leaf.querySelectorAll('img')]; if (runs.some((one) => one.onward === 'page')) near(document.querySelector('[data-days]'), '1200px', () => pages.forEach((img) => { img.src ||= img.dataset.src; }));
    runs.forEach((one, i) => { one.element.style.zIndex = 20 - i; const next = one.element.nextElementSibling; const two = runs.find((other) => other.element === next || (next?.matches('.shelf-run') && next.contains(other.element))); if (!one.pinned || !two || two.apart) return;
      if (two.pinned || (next !== two.element && !tall.matches)) { two.under = two.pinned; one.lift = true; next.classList.add('is-under'); two.element.classList.add('is-under'); one.element.classList.add('is-lift'); two.root = next; const j = { one, two, fresh: true, kind: one.onward || 'focus', exact: one.onward === 'night' || one.onward === 'page', late: one.onward === 'page' || one.onward === 'cover' ? 0.87 : 0.78, lead: one.lead || 0.14 }; one.after_ = two.before = j; joins.push(j); } });
    // the last scene keeps the foot of the page: the visit ends in full light, with the button
    const foot = document.querySelector('.footer'); const last = runs.find((one) => one.element.id === 'start'); const high = foot?.matches('.footer--home') ? foot.offsetHeight : 0; root.style.setProperty('--foot', high + 'px'); root.classList.add('is-final'); if (last) last.last = true;
    root.classList.toggle('is-final', Boolean(last?.pinned && high && (tall.matches ? last.see.offsetHeight > innerWidth * 0.82 : high < innerHeight * 0.24)));
    if (bound) document.getElementById(bound)?.scrollIntoView({ block: 'start', behavior: 'instant' }); else if (here) { const by = here.getBoundingClientRect().top - stood; if (Math.abs(by) > 1) scrollBy({ top: by, behavior: 'instant' }); }
    runs.forEach((one) => { one.measure(); const f = one.film?.canvas.parentElement; if (!f) return; const c = getComputedStyle(one.film.canvas).objectPosition.split(' ').map((v) => parseFloat(v) / 100); const box = one.half || one.inside ? one.see : one.act; const q = f.getBoundingClientRect(); const g = box.getBoundingClientRect(); const up = one.half ? one.t : 0; if (g.width) one.film.sit({ W: g.width, H: g.height + up, x: q.left - g.left, y: q.top - g.top + up - (one.pinned ? one.shift || 0 : 0), w: q.width, h: q.height, px: c[0], py: c[1] }); });
    joins.forEach((j) => { if (j.two.root !== j.two.element && !j.two.pinned) j.two.top = j.two.root.getBoundingClientRect().top + scrollY; j.long = Math.max(1, j.one.top + j.one.high - j.one.tall - j.two.top); j.end = (j.two.pinned ? j.two.element : j.two.root).getBoundingClientRect().bottom + scrollY; j.prev = joins.find((x) => x.two === j.one); j.next = joins.find((x) => x.one === j.two); seat(j.one); seat(j.two); }); from = null; runs.forEach((one) => { if (one.after_all && one.pinned) seat(one); });
    if (wide !== innerWidth) { wide = innerWidth; runs.forEach((one) => { if (one.film && one.close) one.film.load(); }); }
    if (!live()) runs.forEach((one) => { one.see.style.translate = ''; one.see.style.removeProperty('--stay'); one.film?.canvas.classList.remove('is-on'); one.tell(null); }); wake();
  };
  addEventListener('scroll', wake, { passive: true }); addEventListener('resize', lay); addEventListener('load', lay); calm.addEventListener('change', () => { wide = 0; lay(); });

  // Words that belong to a stretch of the way stand there while the page is in it: [[from, to], ...], one for each, and they change half way between two, so there is always a caption. As a still, the first one stands.
  const cues = (list, spans, quiet) => { let was = -2; return (u) => { let k = 0; if (u !== null) spans.forEach(([a], i) => { if (i && u >= (spans[i - 1][1] + a) / 2) k = i; }); if (u !== null && quiet?.some(([a, b]) => u > a + 0.004 && u < b - 0.004)) k = -1; /* quiet: no caption at all while one day gives way to the next; nobody can stop there */ if (k === was) return; was = k; list.forEach((one, i) => one.classList.toggle('is-on', i === k)); }; };

  window.DAVEN.roll = { runs, carry, lay3, square, joins, roll, run, pacer, spot, lay, wake, ease, clamp, cues, tall, cut, onto, scale, EDGE };
})();
