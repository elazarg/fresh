// Figures for the slides. Read values come from simulate(), never from a drawing.
const $ = s => document.querySelector(s), NS = 'http://www.w3.org/2000/svg';
const fmt = (x, n = 1) => x.toFixed(n);

function simulate(ops, delay) {
  // ops: {th, t, k: 'W'|'R', loc, v}. A write lands after delay(th, loc). A read sees the last
  // landing at least delay(loc, th) old, or the thread's own latest pending write.
  const W = ops.filter(o => o.k === 'W').map(o => ({...o, land: o.t + delay(o.th, o.loc)}));
  return ops.map(o => {
    if (o.k === 'W') return null;
    const view = o.t - delay(o.loc, o.th);
    let best = null;
    for (const w of W)
      if (w.loc === o.loc && (w.land <= view + 1e-12 || (w.th === o.th && w.t < o.t)) && (!best || w.land > best.land)) best = w;
    return best ? best.v : 0;
  });
}
const op = (th, t, k, loc, v) => ({th, t, k, loc, v});

class Fig {
  constructor(sel, w, h, label) {
    this.w = w; this.h = h;
    this.svg = document.createElementNS(NS, 'svg');
    this.svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
    this.svg.setAttribute('role', 'img'); this.svg.setAttribute('aria-label', label);
    $(sel).append(this.svg);
    this.raw('defs', {}, null).innerHTML = ['sig', 'rd', 'long', 'ink'].map(c =>
      `<marker id="${sel.slice(1)}-${c}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" style="fill:var(--${c})"/></marker>`).join('');
    this.id = sel.slice(1);
    this.g = this.raw('g', {}, null);
  }
  raw(tag, at, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in at) e.setAttribute(k, at[k]);
    (parent || this.svg).append(e); return e;
  }
  clear() { this.g.replaceChildren(); return this; }
  add(tag, at) { return this.raw(tag, at, this.g); }
  line(x1, y1, x2, y2, c = 'ax', head) {
    return this.add('line', {x1, y1, x2, y2, class: c, ...(head ? {'marker-end': `url(#${this.id}-${head})`} : {})});
  }
  path(d, c, head) { return this.add('path', {d, class: c, ...(head ? {'marker-end': `url(#${this.id}-${head})`} : {})}); }
  poly(pts, c, close) { return this.path('M' + pts.map(p => p.map(v => v.toFixed(2)).join(' ')).join('L') + (close ? 'Z' : ''), c); }
  dot(cx, cy, r = 6, c = 'tc') { return this.add('circle', {cx, cy, r, class: c}); }
  box(x, y, s = 16, c = 'cell') { return this.add('rect', {x: x - s / 2, y: y - s / 2, width: s, height: s, rx: 2, class: c}); }
  text(x, y, t, c = '', anchor = 'middle') {
    const e = this.add('text', {x, y, class: c, 'text-anchor': anchor}); e.textContent = t; return e;
  }
}
function draggable(fig, get, set) {      // get(): [[x, y], ...] in svg units
  let k = -1;
  const at = e => { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(fig.svg.getScreenCTM().inverse()); return [p.x, p.y]; };
  fig.svg.addEventListener('pointerdown', e => {
    const [x, y] = at(e); let best = 34;
    get().forEach((p, i) => { const d = Math.hypot(p[0] - x, p[1] - y); if (d < best) { best = d; k = i; } });
    if (k >= 0) { fig.svg.setPointerCapture(e.pointerId); e.preventDefault(); }
  });
  fig.svg.addEventListener('pointermove', e => { if (k >= 0) set(k, ...at(e)); });
  for (const ev of ['pointerup', 'pointercancel']) fig.svg.addEventListener(ev, () => k = -1);
}
const val = id => +$('#' + id).value;
const on = (ids, f) => { ids.forEach(i => $('#' + i).addEventListener('input', f)); f(); };
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
// One round trip to the oscillating observer C, timed at A.
const echoDuration = (s, period) => 1 + .1 * Math.sin(2 * Math.PI * s / period);

const init = {
  start() {
    const f = new Fig('#f-start', 560, 450, 'Two threads and two memory cells at different places, with signals travelling between them');
    for (const r of [45, 90, 135]) f.add('circle', {cx: 150, cy: 300, r, class: 'ax'});
    f.line(150, 300, 405, 330, 'sig', 'sig'); f.line(150, 300, 250, 122, 'sig', 'sig'); f.line(262, 116, 425, 316, 'rd', 'rd');
    f.dot(150, 300, 11); f.text(150, 335, 'Thread A', 'halo'); f.dot(440, 335, 11); f.text(440, 370, 'Thread B', 'halo');
    f.box(256, 108, 24); f.text(256, 84, 'cell x', 'halo'); f.box(415, 160, 24); f.text(415, 136, 'cell y', 'halo');
    f.text(150, 210, 'news spreads', 's halo'); f.text(350, 208, 'a read returns old news', 's halo');
  },

  setting() {
    const f = new Fig('#f-setting', 560, 400, 'A write travelling to a cell and a read looking at the cell’s past');
    f.text(280, 40, 'A write'); f.dot(90, 100, 10); f.text(90, 132, 'thread'); f.box(460, 100, 24); f.text(460, 132, 'cell x');
    f.line(108, 100, 440, 100, 'sig', 'sig'); f.text(275, 88, 'x := 1 on its way', 's'); f.text(275, 122, 'takes as long as the distance', 's');
    f.line(40, 185, 520, 185);
    f.text(280, 225, 'A read'); f.dot(90, 290, 10); f.text(90, 322, 'thread'); f.box(460, 290, 24); f.text(460, 322, 'cell x');
    f.line(440, 290, 108, 290, 'rd', 'rd'); f.text(275, 278, 'what x was a moment ago', 's'); f.text(275, 312, 'just as old as the distance', 's');
    f.text(280, 375, 'Farther away means later to arrive and older to look at.', 's');
  },

  sb() {
    const f = new Fig('#f-sb', 560, 560, 'Spacetime diagram of the store buffering program');
    const T = t => 500 - t * 34, X = x => 130 + x * 50;
    on(['sb-d', 'sb-w', 'sb-s'], () => {
      const d = val('sb-d'), w = val('sb-w'), s = val('sb-s'), b = X(d);
      const ops = [op('A', 0, 'W', 'x', 1), op('A', w, 'R', 'y'), op('B', s, 'W', 'y', 1), op('B', s + w, 'R', 'x')];
      const at = {A: 0, B: d, x: 0, y: d}, r = simulate(ops, (p, q) => Math.abs(at[p] - at[q]));
      f.clear();
      f.line(40, 525, 40, 60, 'ax', 'ink'); f.text(40, 45, 'time', 's'); f.line(40, 525, 520, 525, 'ax', 'ink'); f.text(500, 548, 'place', 's');
      f.line(X(0), 520, X(0), 65, 'th'); f.line(b, 520, b, 65, 'th');
      const near = d < 1.4;
      f.text(X(0) - (near ? 18 : 0), 48, 'A, with x'); f.text(b + (near ? 34 : 0), near ? 28 : 48, 'B, with y');
      if (d > 0) {
        f.line(X(0), T(0), b, T(d), 'sig'); f.line(b, T(s), X(0), T(s + d), 'sig');
        f.line(b, T(w - d), X(0), T(w), 'rd', 'rd'); f.line(X(0), T(s + w - d), b, T(s + w), 'rd', 'rd');
      }
      const lab = (x, t, txt, c, left) => { f.dot(x, T(t), 6.5, c); f.text(x + (left ? -14 : 14), T(t) + 5, txt, 'm halo', left ? 'end' : 'start'); };
      lab(X(0), 0, 'x := 1', 'w', 1); lab(X(0), w, 'y → ' + r[1], 'r', 1); lab(b, s, 'y := 1', 'w'); lab(b, s + w, 'x → ' + r[3], 'r');
      const names = {'0,0': 'needs distance', '0,1': '', '1,0': '', '1,1': ''};
      $('#sb-out').innerHTML = Object.keys(names).map(k => `<span class="${k === r[1] + ',' + r[3] ? 'on' : ''}">r1 = ${k[0]}, r2 = ${k[2]}</span>`).join('');
    });
    const leg = document.createElement('figcaption');
    leg.innerHTML = 'Solid orange: the news of a write. Dashed blue: how far into the past of the other cell a read looks. A read returns 1 if its blue line starts above the write.';
    $('#f-sb').append(leg);
  },

  evidence() {
    const f = new Fig('#f-evidence', 560, 470, 'Nested sets of possible results for larger and larger worlds');
    const R = [[265, 215], [212, 170], [160, 126], [108, 84], [58, 42]];
    R.forEach(([rx, ry], i) => { f.add('ellipse', {cx: 280, cy: 445 - ry, rx, ry, class: 'ax', style: `fill:var(--cell);fill-opacity:${.05 + i * .035};stroke:var(--soft)`}); });
    ['any network of delays', 'flat space, any dimension', 'plane', 'line', 'one point'].forEach((t, i) => f.text(280, 445 - 2 * R[i][1] + (i === 4 ? 47 : 30), t, i === 4 ? '' : ''));
    [[ '217 operations', 0], ['35 operations', 1], ['nine writes', 2], ['store buffering', 3]].forEach(([t, i]) => {
      const y = 445 - 2 * R[i][1] + 50; f.text(280, y, t, 's'); });
    const c = document.createElement('figcaption');
    c.textContent = 'Each region is the set of results possible in that world. The small label in a ring is a test that is possible there and impossible in the next world inside. Three of them appear on later slides.';
    $('#f-evidence').append(c);
  },

  mp() {
    const f = new Fig('#f-mp', 560, 470, 'Threads A and B and cells x and y in the plane, all draggable');
    let P; const start = [[130, 270], [430, 270], [280, 90], [290, 300]], names = ['A', 'B', 'x', 'y'];
    const D = (i, j) => Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]) / 50;
    const draw = () => {
      f.clear(); const lx = D(0, 2) + D(2, 1), ly = D(0, 3) + D(3, 1), ab = D(0, 1), ok = ly < lx - 1e-9;
      const cx = (P[0][0] + P[1][0]) / 2, cy = (P[0][1] + P[1][1]) / 2, a = lx * 25, c = ab * 25, ang = Math.atan2(P[1][1] - P[0][1], P[1][0] - P[0][0]) * 180 / Math.PI;
      f.add('ellipse', {cx, cy, rx: a, ry: Math.sqrt(Math.max(0, a * a - c * c)), transform: `rotate(${ang} ${cx} ${cy})`, class: 'shade'});
      const seg = (i, j, c) => { const h = Math.hypot(P[j][0] - P[i][0], P[j][1] - P[i][1]); if (h > 1) f.line(P[i][0], P[i][1], P[j][0], P[j][1], c); };
      seg(0, 2, 'sig'); seg(2, 1, 'sig'); seg(0, 3, 'lg'); seg(3, 1, 'lg');
      P.forEach((p, i) => { const e = i < 2 ? f.dot(p[0], p[1], 11) : f.box(p[0], p[1], 22); e.classList.add('drag');
        f.text(p[0] + (i === 3 ? 22 : i === 2 ? -22 : 0), p[1] + (i < 2 ? 31 : i === 2 ? -16 : -16), names[i], 'halo'); });
      f.add('rect', {x: 0, y: 388, width: 560, height: 90, style: 'fill:var(--bg)'});
      const bar = (y, l, c, t) => { f.line(70, y, 70 + l * 26, y, c).setAttribute('style', 'stroke-width:9'); f.text(58, y + 5, t, '', 'end'); f.text(78 + l * 26, y + 5, fmt(l), 's', 'start'); };
      bar(408, lx, 'sig', 'x'); bar(432, ly, 'lg', 'y');
      f.text(280, 462, ok ? 'possible: the news of y can overtake' : 'impossible: the news of x is never later', 'verdict');
    };
    const set = k => { P = start.map(p => [...p]);
      if (k === 'owner') { P[2] = [130, 270]; P[3] = [130, 270]; } if (k === 'one') { P[2] = [280, 150]; P[3] = [280, 150]; } draw(); };
    document.querySelectorAll('[data-mp]').forEach(b => b.onclick = () => set(b.dataset.mp));
    set('far');
    draggable(f, () => P, (k, x, y) => { P[k] = [clamp(x, 20, 540), clamp(y, 30, 375)]; draw(); });
  },

  models() {
    const f = new Fig('#f-models', 1100, 215, 'Four arrangements of threads and cells');
    const c = [407, 605, 803, 1001], pt = (x, y, n, dy = 24) => { f.dot(x, y, 8); f.text(x, y + dy, n, 's'); };
    f.box(c[0] - 14, 92, 18); f.box(c[0] + 14, 92, 18); f.dot(c[0] - 14, 118, 8); f.dot(c[0] + 14, 118, 8); f.text(c[0], 150, 'no distances', 's');
    f.box(c[1] - 12, 100, 18); f.box(c[1] + 12, 100, 18); f.add('rect', {x: c[1] - 30, y: 82, width: 60, height: 36, rx: 6, class: 'ax'});
    for (const [x, y] of [[-85, 30], [85, 45], [0, 180]]) { f.line(c[1] + x, y, c[1] + x * .38, 100 + (y - 100) * .32, 'sig', 'sig'); f.dot(c[1] + x, y, 8); }
    for (const [x, y, u, v] of [[-80, 60, 1, 0], [80, 60, -1, 0], [0, 170, 0, -1]]) { f.dot(c[2] + x, y, 8); f.box(c[2] + x + (x < 0 ? 20 : x > 0 ? -20 : 22), y, 18); }
    f.line(c[2] - 42, 64, c[2] - 6, 152, 'sig', 'sig'); f.line(c[2] - 46, 58, c[2] + 40, 58, 'sig', 'sig'); f.line(c[2] + 58, 74, c[2] + 28, 150, 'sig', 'sig');
    for (const [x, y] of [[-75, 50], [75, 150]]) f.dot(c[3] + x, y, 8);
    f.box(c[3] + 55, 40, 18); f.box(c[3] - 40, 165, 18);
    f.line(c[3] - 63, 49, c[3] + 42, 41, 'sig', 'sig'); f.line(c[3] + 57, 54, c[3] + 74, 136, 'sig', 'sig'); f.line(c[3] - 71, 62, c[3] - 45, 150, 'sig', 'sig'); f.line(c[3] - 27, 164, c[3] + 62, 151, 'sig', 'sig');
    f.text(20, 60, 'circle: thread', 's', 'start'); f.text(20, 84, 'square: cell', 's', 'start'); f.text(20, 108, 'arrow: news', 's', 'start');
  },

  cone() {
    const f = new Fig('#f-cone', 560, 500, 'A light cone above and below one event');
    const cx = 280, cy = 255, H = 185, R = 185, e = .26;
    for (const s of [-1, 1]) {
      const y = cy + s * H;
      f.path(`M${cx} ${cy}L${cx - R} ${y}A${R} ${R * e} 0 0 ${s < 0 ? 1 : 0} ${cx + R} ${y}Z`, 'shade').setAttribute('style', s > 0 ? 'fill:var(--rd);fill-opacity:.12' : 'fill-opacity:1');
      const k = s < 0 ? 'stroke:var(--sig);stroke-width:2' : 'stroke:var(--rd);stroke-width:2';
      f.line(cx, cy, cx - R, y).setAttribute('style', k); f.line(cx, cy, cx + R, y).setAttribute('style', k);
      for (const q of [1 / 3, 2 / 3, 1]) f.add('ellipse', {cx, cy: cy + s * H * q, rx: R * q, ry: R * q * e, class: 'ax', style: k + ';stroke-width:1.3'});
    }
    f.dot(cx, cy, 7); f.text(cx + 16, cy + 5, 'the clap', 'halo', 'start');
    f.text(cx, cy - 118, 'can have heard it', 'halo'); f.text(cx, cy + 128, 'it can have heard of', 'halo');
    f.text(70, cy + 5, 'neither', 's'); f.text(490, cy + 5, 'neither', 's');
    f.line(28, 470, 28, 40, 'ax', 'ink'); f.text(28, 28, 'time', 's');
    const cap = document.createElement('figcaption'); cap.textContent = 'Space is a plane here. Each ring is where the news is at one moment.'; $('#f-cone').append(cap);
  },

  clocks() {
    const f = new Fig('#f-clocks', 560, 520, 'Events on a line with their two light-cone coordinates');
    const X = x => 280 + x * 40, T = t => 480 - t * 40; let p = [-1, 3];
    const Q = [['Q', 2, 8], ['R', 3, 4], ['S', -3, 9]];
    const draw = () => {
      f.clear();
      for (let k = -14; k <= 24; k += 2) for (const s of [1, -1]) {
        const pts = []; for (const x of [-6.4, 6.4]) pts.push([X(x), T(k + s * x)]);
        f.poly(pts, 'ax').setAttribute('style', 'opacity:.75'); }
      f.path(`M${X(p[0])} ${T(p[1])}L${X(p[0] - 14)} ${T(p[1] + 14)}L${X(p[0] + 14)} ${T(p[1] + 14)}Z`, 'shade');
      const lab = (n, x, t, c) => { f.dot(X(x), T(t), 7, c); f.text(X(x) + 12, T(t) - 8, `${n} (${fmt(t - x, 0)}, ${fmt(t + x, 0)})`, 'halo', 'start'); };
      Q.forEach(q => lab(...q, 'tc')); lab('P', ...p, 'w'); f.g.lastChild.previousSibling.classList.add('drag');
      $('#ck-out').innerHTML = Q.map(([n, x, t]) => { const u = [p[1] - p[0], p[1] + p[0]], v = [t - x, t + x], ok = u[0] <= v[0] && u[1] <= v[1];
        return `<div>${n} ${ok ? '<b>can</b>' : 'cannot'} have heard of P: (${u}) ${ok ? '≤' : '≰'} (${v})</div>`; }).join('');
    };
    draw(); draggable(f, () => [[X(p[0]), T(p[1])]], (k, x, y) => { p = [clamp(Math.round((x - 280) / 40), -5, 4), clamp(Math.round((480 - y) / 40), 0, 11)]; draw(); });
    const c = document.createElement('figcaption'); c.textContent = 'Space is left to right, time is upwards. The grid lines are signals to the left and to the right.'; $('#f-clocks').append(c);
  },

  nine() {
    const f = new Fig('#f-nine', 560, 480, 'Three threads at the corners of a triangle, each cell at the middle of a side');
    const C = [[280, 70], [90, 400], [470, 400]], loc = {x: [280, 400], y: [375, 235], z: [185, 235]};
    const prog = ['xyz', 'yzx', 'zxy'], ops = [], unit = 190;               // side of the triangle is 2
    prog.forEach((ls, i) => [...ls].forEach((l, k) => { const t = k / 10, d = Math.hypot(C[i][0] - loc[l][0], C[i][1] - loc[l][1]) / unit; ops.push({i, l, t, land: t + d}); }));
    on(['nine-t'], () => {
      const t = val('nine-t'); f.clear(); f.poly(C, 'ax', 1);
      for (const o of ops) if (t >= o.t && t < o.land) { const q = (t - o.t) / (o.land - o.t), a = C[o.i], b = loc[o.l], x = a[0] + (b[0] - a[0]) * q, y = a[1] + (b[1] - a[1]) * q;
        f.line(a[0], a[1], x, y, 'sig').setAttribute('style', 'opacity:.35'); f.dot(x, y, 12, 'w'); f.text(x, y + 5, o.i + 1, 'on-dark'); }
      C.forEach((c, i) => { f.dot(...c, 11); f.text(c[0], c[1] + (i ? 32 : -20), 'Thread ' + (i + 1)); });
      for (const l in loc) { const got = ops.filter(o => o.l === l && o.land <= t).sort((a, b) => a.land - b.land), v = got.length ? got.at(-1).i + 1 : 0;
        f.add('rect', {x: loc[l][0] - 32, y: loc[l][1] - 17, width: 64, height: 34, rx: 4, class: 'cell'}); f.text(loc[l][0], loc[l][1] + 5, `${l} = ${v}`, 'on-dark'); }
      f.text(280, 466, t >= 1.74 ? 'Everything has arrived: x = 1, y = 2, z = 3.' : `time ${fmt(t, 2)}`, 's');
    });
  },

  five() {
    const cv = document.createElement('canvas'), W = 640, H = 480, S = 32; cv.width = W; cv.height = H; $('#f-five').append(cv);
    cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', 'Map coloured by whose news arrives first');
    const cap = document.createElement('figcaption'); cap.textContent = 'Drag the writers. A late writer’s region shrinks. A pair counts as touching if somewhere on this map those two are heard before all others.'; $('#f-five').append(cap);
    const c = cv.getContext('2d'), col = [[222, 151, 98], [112, 160, 205], [126, 184, 143], [201, 178, 96], [178, 141, 195]], N = 'ABCDE';
    const s = [[-4, 3, 0], [4, 3, 0], [0, -4, 0], [.5, 0, 1.1], [-.2, .1, .75]];
    $('#five-d').value = 1.1; $('#five-e').value = .75;
    const draw = () => {
      s[3][2] = val('five-d'); s[4][2] = val('five-e');
      const im = c.createImageData(W, H), seen = new Set(), who = new Uint8Array(W * H);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        let a = 0, b = 0, da = 1e9, db = 1e9; const X = (x - W / 2) / S, Y = (y - H / 2) / S;
        for (let i = 0; i < 5; i++) { const d = s[i][2] + Math.hypot(X - s[i][0], Y - s[i][1]); if (d < da) { db = da; b = a; da = d; a = i; } else if (d < db) { db = d; b = i; } }
        seen.add(Math.min(a, b) * 5 + Math.max(a, b)); const k = y * W + x; who[k] = a;
        const edge = (x && who[k - 1] !== a) || (y && who[k - W] !== a), p = edge ? [40, 45, 55] : col[a]; im.data.set([...p, 255], 4 * k);
      }
      c.putImageData(im, 0, 0); c.font = '600 17px system-ui,sans-serif'; c.textAlign = 'center';
      s.forEach((p, i) => { const x = W / 2 + p[0] * S, y = H / 2 + p[1] * S; c.fillStyle = '#1d2430'; c.beginPath(); c.arc(x, y, 5, 0, 7); c.fill(); c.fillText(N[i], x + 14, y - 7); });
      const miss = []; for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) if (!seen.has(i * 5 + j)) miss.push(N[i] + N[j]);
      $('#five-out').innerHTML = `<span class="verdict">${10 - miss.length} of 10 pairs touch.</span> Missing: ${miss.join(', ') || 'none'}. In the plane at least one is always missing.`;
    };
    let k = -1; const at = e => { const r = cv.getBoundingClientRect(); return [((e.clientX - r.left) / r.width * W - W / 2) / S, ((e.clientY - r.top) / r.height * H - H / 2) / S]; };
    cv.addEventListener('pointerdown', e => { const [x, y] = at(e); let b = 1.2; s.forEach((p, i) => { const d = Math.hypot(p[0] - x, p[1] - y); if (d < b) { b = d; k = i; } }); if (k >= 0) cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', e => { if (k >= 0) { const [x, y] = at(e); s[k][0] = clamp(x, -9.5, 9.5); s[k][1] = clamp(y, -7, 7); draw(); } });
    cv.addEventListener('pointerup', () => k = -1); on(['five-d', 'five-e'], draw);
  },

  steady() {
    const f = new Fig('#f-steady', 600, 540, 'The same program in wind and in calm air');
    const T = t => 480 - t * 33;
    on(['st-v'], () => {
      const v = val('st-v'), ab = 4 / (1 + v), ba = 4 / (1 - v), sh = (ba - ab) / 2; f.clear();
      const tb = [1, 5.5], ta = [0, 4], vals = [];
      [[0, ab, ba, tb, 'in the wind'], [310, (ab + ba) / 2, (ab + ba) / 2, tb.map(t => t + sh), 'calm, B relabelled']].forEach(([o, dab, dba, b, title], side) => {
        const xa = o + 80, xb = o + 210;
        const ops = [op('A', ta[0], 'W', 'x', 1), op('A', ta[1], 'R', 'y'), op('B', b[0], 'W', 'y', 1), op('B', b[1], 'R', 'x')], home = {x: 'A', y: 'B'};
        const r = simulate(ops, (p, q) => { p = home[p] || p; q = home[q] || q; return p === q ? 0 : p === 'A' ? dab : dba; }); vals.push(r[1] + '' + r[3]);
        f.text(o + 145, 24, title); f.line(xa, 500, xa, 60, 'th'); f.line(xb, 500, xb, 60, 'th'); f.text(xa, 50, 'A', 's'); f.text(xb, 50, 'B', 's');
        f.line(xa, T(0), xb, T(dab), 'sig', 'sig'); f.line(xb, T(b[0]), xa, T(b[0] + dba), 'sig', 'sig');
        const lab = (x, t, s, c, l) => { f.dot(x, T(t), 6, c); f.text(x + (l ? -11 : 11), T(t) + 5, s, 'm halo', l ? 'end' : 'start'); };
        lab(xa, ta[0], 'x := 1', 'w', 1); lab(xa, ta[1], 'y → ' + r[1], 'r', 1); lab(xb, b[0], 'y := 1', 'w'); lab(xb, b[1], 'x → ' + r[3], 'r');
        f.text(o + 145, 526, `A to B ${fmt(dab)},  B to A ${fmt(dba)}`, 's');
      });
      if (vals[0] !== vals[1]) throw Error('steady');
    });
    const c = document.createElement('figcaption'); c.textContent = 'On each vertical line the order of dots and arriving signals is the same left and right. Only the spacing on B’s line has moved.'; $('#f-steady').append(c);
  },

  sagnac() {
    const f = new Fig('#f-sagnac', 520, 520, 'Two signals running around a rotating ring of four stations'); const R = 180, c = 260;
    const P = a => [c + R * Math.cos(a), c - R * Math.sin(a)];
    const draw = () => {
      const om = val('sg-o'), t = val('sg-t'); f.clear(); f.add('circle', {cx: c, cy: c, r: R + 34, class: 'ax', style: 'fill:var(--panel)'}); f.add('circle', {cx: c, cy: c, r: R, class: 'ax'});
      const home = [];
      for (const [s, cl] of [[1, 'sig'], [-1, 'lg']]) {
        const leg = legTime(s * om);
        home.push(4 * leg);
        for (let k = 0; k < 4 && t > k * leg; k++) {
          const a = P(s * k * Math.PI / 2 + om * k * leg), b = P(s * (k + 1) * Math.PI / 2 + om * (k + 1) * leg), q = Math.min(1, (t - k * leg) / leg);
          const e = [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q]; f.line(...a, ...e, cl); if (q < 1) f.dot(...e, 8, s > 0 ? 'w' : '').setAttribute('style', s > 0 ? '' : 'fill:var(--long)');
        }
      }
      for (let k = 0; k < 4; k++) f.dot(...P(k * Math.PI / 2 + om * t), 10);
      const h = P(om * t); f.text(c + (h[0] - c) * .8, c + (h[1] - c) * .8 + 5, 'home', 'halo');
      f.text(c, c - 4, om === 0 ? 'at rest' : om > 0 ? 'turning ↺' : 'turning ↻', 's'); 
      $('#sg-out').innerHTML = `Orange (counter-clockwise) is home at ${fmt(home[0], 2)}. Purple (clockwise) is home at ${fmt(home[1], 2)}. ${Math.abs(om) < 1e-9 ? 'Without rotation they tie.' : `<b>${home[0] < home[1] ? 'Orange' : 'Purple'} wins</b>, running against the rotation.`}`;
    };
    on(['sg-o', 'sg-t'], draw); let run = 0;
    $('#sg-play').onclick = () => { const me = ++run, t0 = performance.now(); const step = n => { if (me !== run) return; const t = (n - t0) / 900; $('#sg-t').value = t; draw(); if (t < 8) requestAnimationFrame(step); }; requestAnimationFrame(step); };
  },

  loop() {
    const f = new Fig('#f-loop', 520, 500, 'The two senses of the loop A x B y'); const c = 260, R = 165;
    const spot = {A: [c - R, c - 10], x: [c, c - R - 10], B: [c + R, c - 10], y: [c, c + R - 10]};
    on(['lp-o'], () => {
      const om = val('lp-o'), res = loopTest(om), a = res.first, b = res.second; f.clear();
      const arc = (p, q, r, cl, h, off) => { const [x1, y1] = spot[p], [x2, y2] = spot[q], mx = (x1 + x2) / 2, my = (y1 + y2) / 2, nx = mx - c, ny = my - (c - 10), n = Math.hypot(nx, ny), k = off;
        const cx = mx + nx / n * k, cy = my + ny / n * k, s = (u, v, w) => { const L = Math.hypot(w[0] - u, w[1] - v); return [u + (w[0] - u) / L * 26, v + (w[1] - v) / L * 26]; };
        const A = s(x1, y1, [cx, cy]), B = s(x2, y2, [cx, cy]); f.path(`M${A[0]} ${A[1]}Q${cx} ${cy} ${B[0]} ${B[1]}`, cl, h); };
      for (const [p, q] of [['A', 'x'], ['x', 'B'], ['B', 'y'], ['y', 'A']]) { arc(p, q, 0, 'lg', 'long', 62); arc(q, p, 0, 'sig', 'sig', -14); }
      f.svg.querySelectorAll('.lg').forEach(e => e.setAttribute('style', 'stroke:var(--rd)')); f.svg.querySelectorAll('[marker-end$="-long)"]').forEach(e => e.setAttribute('marker-end', 'url(#f-loop-rd)'));
      for (const n of 'AB') { f.dot(...spot[n], 13); f.text(spot[n][0] + (n === 'A' ? -26 : 26), spot[n][1] + 5, n); } for (const n of 'xy') { f.box(...spot[n], 24); f.text(spot[n][0], spot[n][1] + (n === 'x' ? -22 : 32), n); }
      f.text(c, c - 28, om === 0 ? 'at rest' : om > 0 ? 'turning ↺' : 'turning ↻'); f.text(c, c + 2, `blue sense takes ${fmt(a, 2)}`, 's'); f.text(c, c + 24, `orange sense takes ${fmt(b, 2)}`, 's');
      $('#lp-out').innerHTML = res.values ? `<span class="verdict">Possible.</span> The blue sense is faster. Running the program on a suitable schedule returned A: ${res.values[0]}, ${res.values[2]} and B: ${res.values[6]}, ${res.values[7]}.`
        : `<span class="verdict">Impossible.</span> The blue sense is ${om === 0 ? 'not faster, both tie' : 'slower'}. ${om === 0 ? '' : 'The mirror program, with x and y swapped, is possible instead.'}`;
    });
  },

  surfaces() {
    const f = new Fig('#f-surfaces', 1100, 330, 'Two walkers on a sphere, a plane and a saddle');
    const surf = [
      {n: 'positive: a globe', z: (x, y) => Math.sqrt(Math.max(0, 1 - x * x - y * y)) - 1, k: 1},
      {n: 'zero: flat ground', z: () => 0, k: 0},
      {n: 'negative: a saddle', z: (x, y) => .55 * (x * x - y * y), k: -1}];
    const L = 1.15, th = [-.55, .55], rot = -.45, tilt = .42;
    surf.forEach((s, i) => {
      const ox = 185 + i * 365, oy = [130, 165, 165][i], sc = 118;
      const pr = (x, y, z) => { const a = x * Math.cos(rot) - y * Math.sin(rot), b = x * Math.sin(rot) + y * Math.cos(rot); return [ox + a * sc, oy + b * sc * tilt - z * sc * .92]; };
      const g = (x, y) => { const e = 1e-4; return [(s.z(x + e, y) - s.z(x - e, y)) / 2 / e, (s.z(x, y + e) - s.z(x, y - e)) / 2 / e]; };
      const walk = a => { // geodesic from the centre
        if (s.k === 1) return [...Array(61)].map((_, j) => { const r = L * j / 60; return [Math.sin(r) * Math.cos(a), Math.sin(r) * Math.sin(a), Math.cos(r) - 1]; });
        let x = 0, y = 0, u = Math.cos(a), v = Math.sin(a); const out = [[0, 0, 0]], n = 600, h = L / n, c = s.k ? .55 : 0;
        for (let j = 1; j <= n; j++) { const [p, q] = g(x, y), A = -(2 * c * u * u - 2 * c * v * v) / (1 + p * p + q * q); u += A * p * h; v += A * q * h; x += u * h; y += v * h; if (j % 10 === 0) out.push([x, y, s.z(x, y)]); }
        return out; };
      const draw = (w, c, st) => { const e = f.poly(w.map(p => pr(...p)), c); if (st) e.setAttribute('style', st); return e; };
      for (let j = 0; j < 24; j++) draw(walk(j * Math.PI / 12), 'ax');
      for (const q of [20, 40, 60]) { const ring = [...Array(97)].map((_, j) => walk(j * Math.PI / 48)[q]); draw(ring, 'ax'); }
      const d = Math.PI / 2, W = th.map(t => walk(d + t)); W.forEach(w => { draw(w, 'sig', 'stroke-width:4'); const e = pr(...w.at(-1)); f.dot(...e, 6, 'w'); });
      const many = [...Array(41)].map((_, j) => walk(d + th[0] + (th[1] - th[0]) * j / 40)); // the straight path between them, close to the chord in polar coordinates
      const r0 = s.k === 1 ? sphChord(L, 1.1) : s.k === 0 ? flatChord(L, 1.1) : hypChord(L, 1.1);
      draw(r0.map(([r, a]) => { const w = walk(d + a), k = r / L * 60, j = Math.min(59, Math.floor(k)), t = k - j; return [0, 1, 2].map(m => w[j][m] * (1 - t) + w[j + 1][m] * t); }), 'lg', 'stroke-width:4');
      f.dot(...pr(0, 0, 0), 6); f.text(ox, 318, s.n);
    });
  },

  delays() {
    const f = new Fig('#f-rocket', 520, 380, 'Boxes that take equally long to cross in an accelerating rocket');
    const U = 32, X = x => 260 + x * U, Z = z => 350 - z * U;
    for (let k = -1; k < 4; k++) { const s = 2 ** k; for (let x = Math.ceil(-7.5 / s) * s; x + s <= 7.5 + 1e-9; x += s) f.add('rect', {x: X(x), y: Z(2 * s), width: s * U, height: s * U, class: 'ax'}); }
    f.line(20, Z(0), 500, Z(0), 'th'); f.text(260, 372, 'floor side, thrust from below', 's');
    const a = 5, z = 1.2, r = Math.hypot(a, z), pts = [...Array(61)].map((_, i) => { const t = Math.atan2(z, a) + (Math.PI - 2 * Math.atan2(z, a)) * i / 60; return [X(r * Math.cos(t)), Z(r * Math.sin(t))]; });
    f.line(X(-a), Z(z), X(a), Z(z), 'rd'); f.poly(pts, 'sig'); f.dot(X(-a), Z(z), 7); f.dot(X(a), Z(z), 7);
    f.text(260, Z(r) - 8, `quickest path: ${fmt(Math.acosh(1 + 4 * a * a / 2 / z / z))}`, 'halo'); f.text(260, Z(z) - 7, `level path: ${fmt(2 * a / z)}`, 'halo');
    const g = new Fig('#f-star', 520, 380, 'Signals passing a mass, with dots at equal steps of delay');
    const n = q => (1 + .5 / q) ** 3 / (1 - .5 / q), step = 1.35;
    [[1.9, 'close'], [3.4, ''], [5.6, 'far']].forEach(([b]) => { let x = -7.4, acc = 0; const y = 215 - b * 30; g.line(260 - 7.4 * 32, y, 505, y, 'sig');
      g.dot(260 + x * 32, y, 4.5, 'w'); let cnt = 0, last = x; while (x < 7.4) { acc += n(Math.hypot(x, b)) * .002; x += .002; if (acc >= step) { acc -= step; g.dot(260 + x * 32, y, 4.5, 'w'); cnt++; last = x; } }
      g.text(505, y - 10, `${fmt(cnt * step + acc)}`, 's halo', 'end'); });
    g.dot(260, 240, 30, 'tc'); g.text(260, 293, 'mass'); g.text(505, 16, 'total delay', 's', 'end');
    g.text(260, 340, 'Three trips of equal length on the drawing.', 's'); g.text(260, 360, 'Close to the mass the dots crowd together.', 's');
  },

  closer() {
    const f = new Fig('#f-closer', 600, 620, 'Spacetime diagram of the ten-operation program');
    on(['cl-b', 'cl-c'], () => {
      const b = val('cl-b'), c = val('cl-c'), ok = c > b + 1e-9, X = x => 225 + x * 50; f.clear();
      const g = ok ? Math.min((c - b) / 4, .5) : .2, lo = ok ? 2 * b - 2 * c + 7 * g : 0, hi = 2 * b + 6 * g + .4, k = Math.min(48, 500 / (hi - lo + 1.2)), T = t => 560 - (t - lo + .4) * k;
      const xb = 225 - b * 28, xc = 225 + c * 42;
      for (const [x, n] of [[xb, 'B'], [225, 'me'], [xc, 'C']]) { f.line(x, 590, x, 40, 'th'); f.text(x, 28, n); }
      const lab = (x, t, s, cl, l) => { f.dot(x, T(t), 5.5, cl); f.text(x + (l ? -10 : 10), T(t) + 5, s, 'm halo', l ? 'end' : 'start'); };
      const p = [op('B', b + g, 'R', 'ping'), op('B', b + 2 * g, 'W', 'pong', 1), op('me', 0, 'W', 'ping', 1), op('me', 2 * b + 3 * g, 'R', 'pong')];
      f.line(225, T(0), xb, T(b), 'sig', 'sig'); f.line(xb, T(b + 2 * g), 225, T(2 * b + 2 * g), 'sig', 'sig');
      if (ok) {
        const u0 = 2 * b + 4 * g, w0 = u0 - c + g, u1 = w0 + g, w1 = u1 - c + g;
        p.push(op('me', w1, 'W', 'q', 1), op('me', u0, 'W', 'p', 0), op('me', u0 + 2 * g, 'R', 'p'), op('C', w0, 'W', 'p', 1), op('C', u1, 'W', 'q', 0), op('C', u1 + 2 * g, 'R', 'q'));
        f.line(xc, T(w0), 225, T(w0 + c), 'lg', 'long'); f.line(225, T(w1), xc, T(w1 + c), 'lg', 'long');
      }
      const at = {B: -b, me: 0, C: c, ping: 0, pong: -b, p: 0, q: c}, v = simulate(p, (i, j) => Math.abs(at[i] - at[j]));
      p.forEach((o, i) => lab(o.th === 'B' ? xb : o.th === 'C' ? xc : 225, o.t, o.k === 'W' ? `${o.loc} := ${o.v}` : `${o.loc} → ${v[i]}`, o.k === 'W' ? 'w' : 'r', o.th === 'B'));
      const good = v.every(x => x === null || x === 1);
      $('#cl-out').innerHTML = ok ? `<span class="verdict">${good ? 'Possible' : 'Error'}.</span> Two trips to B take ${fmt(2 * b)}, two trips to C take ${fmt(2 * c)}. The schedule drawn here makes every read return 1.` : `<span class="verdict">Impossible.</span> Two trips to B take ${fmt(2 * b)} and do not fit inside two trips to C, ${fmt(2 * c)}. Only the exchange with B is drawn.`;
    });
    const cap = document.createElement('figcaption'); cap.textContent = 'Orange: the exchange with B. Purple: the two signals between me and C. The cells ping and p are stored with me, pong with B, q with C. Slopes differ because the two sides are drawn at different scales.'; $('#f-closer').append(cap);
  },

  ratios() {
    const f = new Fig('#f-ratios', 560, 520, 'Fractions closing in on a distance ratio');
    on(['ra-r'], () => {
      const r = val('ra-r'); f.clear(); let lo = [1, 1], hi = [1, 0]; const rows = [];
      while (rows.length < 9) { const m = [lo[0] + hi[0], lo[1] + hi[1]], yes = r > m[0] / m[1] + 1e-12; rows.push([m, yes]); if (yes) lo = m; else hi = m; if (m[1] > 40 || m[0] > 60) break; }
      f.text(60, 30, 'p/q', 's'); f.text(200, 30, 'C more than p/q times as far?', 's'); f.text(395, 30, 'operations', 's');
      rows.forEach(([[p, q], yes], i) => { const y = 62 + i * 30; f.text(60, y, `${p}/${q}`, 'm'); f.text(200, y, yes ? 'possible' : 'impossible', '').setAttribute('style', yes ? 'fill:var(--cell);font-weight:650' : 'fill:var(--soft)'); f.text(395, y, 4 * p + 6 * q, 'm'); });
      const L = lo[0] / lo[1], H = hi[1] ? hi[0] / hi[1] : 3.2, X = x => 40 + (x - 1) * 218, y = 400;
      f.line(40, y, 520, y, 'th'); for (const k of [1, 1.5, 2, 2.5, 3]) { f.line(X(k), y - 5, X(k), y + 5, 'th'); f.text(X(k), y + 26, k, 's'); }
      f.add('rect', {x: X(L), y: y - 24, width: Math.max(2, X(Math.min(H, 3.2)) - X(L)), height: 18, class: 'cell', style: 'opacity:.45'}); f.dot(X(r), y, 6, 'w');
      f.text(280, y - 42, `so far: between ${fmt(L, 3)} and ${hi[1] ? fmt(H, 3) : 'anything'}`, ''); f.text(280, y + 58, 'distance to C divided by distance to B', 's');
    });
  },

  rect() {
    const f = new Fig('#f-rect', 560, 470, 'A quadrilateral with fixed diagonals in spaces of different curvature');
    const a1 = 2 * Math.asin(.6), ang = [Math.PI + a1 / 2, -a1 / 2 + 2 * Math.PI, a1 / 2, Math.PI - a1 / 2];
    on(['rc-k'], () => {
      const K = val('rc-k'), k = Math.sqrt(Math.abs(K)), r = 2.5;
      const side = t => K > 1e-9 ? Math.acos(Math.cos(k * r) ** 2 + Math.sin(k * r) ** 2 * Math.cos(t)) / k : K < -1e-9 ? Math.acosh(Math.cosh(k * r) ** 2 - Math.sinh(k * r) ** 2 * Math.cos(t)) / k : 2 * r * Math.sin(t / 2);
      const s = side(a1), l = side(Math.PI - a1), kind = K > 1e-9 ? 1 : K < -1e-9 ? -1 : 0; f.clear();
      const Pt = (rr, a) => [280 + rr * 74 * Math.cos(a), 225 + rr * 74 * Math.sin(a)], C = ang.map(a => Pt(r, a));
      const curve = (i, j) => { let d = ang[j] - ang[i]; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; const m = ang[i] + d / 2, ch = chord(kind, k * r || r, Math.abs(d), 40);
        return ch.map(([q, a]) => Pt(q / (kind ? k : 1), m + Math.sign(d) * a)); };
      f.poly(C, 'ax', 1).setAttribute('style', 'stroke-dasharray:4 5'); f.line(...C[0], ...C[2], 'lg'); f.line(...C[1], ...C[3], 'lg');
      for (let i = 0; i < 4; i++) f.poly(curve(i, (i + 1) % 4), 'sig');
      C.forEach((p, i) => { f.dot(...p, 9); f.text(p[0] + (i % 3 ? 20 : -20), p[1] + (i < 2 ? -8 : 20), 'DABC'[i]); });
      f.text(280, C[0][1] - 42, `DA ${fmt(l, 3)}`, 'halo'); f.text(280, C[2][1] + 54, `BC ${fmt(l, 3)}`, 'halo'); f.text(C[0][0] - 16, 230, `CD ${fmt(s, 3)}`, 'halo', 'end'); f.text(C[1][0] + 16, 230, `AB ${fmt(s, 3)}`, 'halo', 'start');
      f.text(280, 172, 'diagonals 5', 'halo');
      const row = (g, n, p, q, d) => { const L = q * 5, S = p * d, good = L > S + 1e-9; return `<tr><td class="m">${q} × ${g} &gt; ${p} × ${n}</td><td>${fmt(L)}</td><td>${fmt(S, 2)}</td><td class="${good ? 'y' : ''}">${good ? 'holds' : Math.abs(L - S) < 1e-6 ? 'just fails' : 'fails'}</td></tr>`; };
      $('#rc-tab').innerHTML = `<table class="grid"><tr><th>demand</th><th>left</th><th>right</th><th></th></tr>${row('AC', 'AB', 5, 3, s)}${row('AC', 'BC', 5, 4, l)}${row('BD', 'CD', 5, 3, s)}${row('BD', 'DA', 5, 4, l)}</table>`;
    });
    const cap = document.createElement('figcaption'); cap.textContent = 'Dashed: the flat rectangle. The solid sides are the shortest paths in the curved space. They look bowed because this is a flat map of it, as with flight routes on a map of the Earth, so trust the numbers for the lengths.'; $('#f-rect').append(cap);
    $('#rc-prog').innerHTML = Object.entries(PROGRAM164).map(([t, o]) => `<b>Thread ${t} (${o.length} operations)</b>${o.join('; ')}`).join('') + '<b>Names</b>p and r cells carry the exchanges, l cells the long links. The number before the dot is the block.';
  },

  echoes() {
    const f = new Fig('#f-echoes', 520, 248, 'One flash takes two round trips in opposite orders');
    function draw() {
      const period = +$('#echoes input:checked').value;
      const start = .5, X = t => 32 + 210 * (t - start);
      const trip = (site, t) => t + (site === 'B' ? 1 : echoDuration(t, period));
      f.clear();
      const routes = [['B', 'C'], ['C', 'B']].map(([first, second], i) => {
        const mid = trip(first, start), end = trip(second, mid), y = 56 + 110 * i;
        f.text(16, y - 31, first + ' then ' + second, 'm', 'start');
        f.line(X(start), y, 498, y, 'ax');
        for (const [site, a, b] of [[first, start, mid], [second, mid, end]]) {
          const blue = site === 'B';
          f.line(X(a), y, X(b), y, blue ? 'echo-b' : 'echo-c');
          f.text((X(a) + X(b)) / 2, y - 10, 'via ' + site, blue ? 'r' : 'w');
          f.dot(X(b), y, 6, blue ? 'r' : 'w');
        }
        f.dot(X(start), y, 4);
        for (const t of [start, mid, end]) f.text(X(t), y + 25, fmt(t, 2), 'm');
        return end;
      });
      f.text(260, 232, 'Time on A’s clock →', 's');
      const gap = Math.abs(routes[0] - routes[1]);
      $('#echo-result').textContent = gap < 1e-10
        ? 'A tie at 2.50. One trip to B lasts a whole cycle of C, so the two orders always finish together.'
        : 'B then C finishes ' + fmt(gap, 2) + ' earlier. No constant delays can explain this single flash.';
    }
    document.querySelectorAll('#echoes input').forEach(input => input.addEventListener('change', draw));
    $('#pass-length').addEventListener('toggle', e => {
      if (e.target.open) e.target.scrollIntoView({block: 'nearest'});
    });
    draw();
  },

  flashes() {
    const f = new Fig('#f-flashes', 520, 231, 'Round-trip duration against the sending moment for B and C');
    const X = s => 60 + 424 * s, Y = d => 104 - 680 * (d - 1);
    const input = $('#phase');
    function draw() {
      const s = val('phase'), d = echoDuration(s, 1);
      const tied = Math.abs(d - 1) < 1e-10;
      f.clear();
      for (const v of [.9, 1, 1.1]) {
        f.line(X(0), Y(v), X(1), Y(v), 'ax');
        f.text(46, Y(v) + 5, fmt(v), 'm', 'end');
      }
      f.text(X(1), 14, 'Round-trip duration', 's', 'end');
      f.line(X(0), Y(1), X(1), Y(1), 'echo-b');
      f.poly(Array.from({length: 201}, (_, i) => [X(i/200), Y(echoDuration(i/200, 1))]), 'echo-c');
      f.text(X(1) + 12, Y(1) + 5, 'B', 'r');
      f.text(X(.25), Y(1.1) - 12, 'C', 'w');
      f.line(X(s), 29, X(s), 181, 'phase-line');
      f.dot(X(s), Y(1), 6, 'r');
      f.dot(X(s), Y(d), tied ? 3 : 6, 'w');
      ['0', '¼', '½', '¾', '1'].forEach((label, i) => f.text(X(i/4), 201, label));
      f.text(X(.5), 226, 'Sending time →', 's');
      $('#phase-time').textContent = fmt(s, 2);
      $('#phase-result').textContent = 'B returns at ' + fmt(s + 1, 3) + ', C at ' + fmt(s + d, 3)
        + '. ' + (tied ? 'They tie.' : (d > 1 ? 'B' : 'C') + ' arrives first.');
    }
    $('#phase-first').onclick = () => { input.value = '.25'; draw(); };
    $('#phase-second').onclick = () => { input.value = '.75'; draw(); };
    on(['phase'], draw);
  },

  size() {
    const f = new Fig('#f-size', 560, 520, 'A program execution inside a diamond, shrunk');
    on(['sz-s'], () => {
      const s = val('sz-s'); f.clear(); f.path('M280 20L520 260L280 500L40 260Z', 'shade').setAttribute('style', 'fill:var(--rd);fill-opacity:.07;stroke:var(--rd)');
      const X = x => 280 + x * 40 * s, T = t => 260 - t * 40 * s, d = 4;
      const ops = [op('A', -2.5, 'W', 'x', 1), op('A', 0, 'R', 'y'), op('B', -1.5, 'W', 'y', 1), op('B', 2.5, 'R', 'x')].map(o => ({...o, t: o.t * s}));
      const at = {A: -2 * s, B: 2 * s, x: -2 * s, y: 2 * s}, r = simulate(ops, (p, q) => Math.abs(at[p] - at[q]));
      f.line(X(-2), T(-3.2), X(-2), T(3.2), 'th'); f.line(X(2), T(-3.2), X(2), T(3.2), 'th');
      f.line(X(-2), T(-2.5), X(2), T(1.5), 'sig'); f.line(X(2), T(-1.5), X(-2), T(2.5), 'sig');
      ops.forEach((o, i) => { const x = o.th === 'A' ? X(-2) : X(2), y = 260 - o.t * 40; f.dot(x, y, 3 + 3 * s, o.k === 'W' ? 'w' : 'r');
        if (s > .35) f.text(x + (o.th === 'A' ? -11 : 11), y + 5, o.k === 'W' ? `${o.loc} := 1` : `${o.loc} → ${r[i]}`, 'm halo', o.th === 'A' ? 'end' : 'start'); });
      f.text(280, 516, `A reads ${r[1]}, B reads ${r[3]} at every size`, '');
    });
    const c = document.createElement('figcaption'); c.textContent = 'The diamond is everything that can happen between a first and a last event: a bounded region for a bounded time.'; $('#f-size').append(c);
  },
};

// ------------------------------------------------------------- geometry helpers
function chord(kind, r, angle, n) { // shortest path between two points at radius r, as [radius, angle from the middle]
  const T = kind === 1 ? Math.tan : kind === -1 ? Math.tanh : x => x, I = kind === 1 ? Math.atan : kind === -1 ? Math.atanh : x => x;
  const h = T(r) * Math.cos(angle / 2);
  return [...Array(n + 1)].map((_, i) => { const a = -angle / 2 + angle * i / n; return [I(h / Math.cos(a)), a]; });
}
const sphChord = (r, a) => chord(1, r, a, 40), flatChord = (r, a) => chord(0, r, a, 40), hypChord = (r, a) => chord(-1, r, a, 40);
function legTime(w) { // time for a signal of speed 1 to the next of four stations on a unit circle turning at rate w along its way
  let lo = 0, hi = 8; for (let i = 0; i < 60; i++) { const t = (lo + hi) / 2; 2 * Math.abs(Math.sin((Math.PI / 2 + w * t) / 2)) > t ? lo = t : hi = t; } return lo; }
function loopTest(om) { // stations clockwise on screen: A left, x top, B right, y bottom
  const place = {A: 0, x: 1, B: 2, y: 3}, cw = legTime(-om), ccw = legTime(om), D = (p, q) => (place[q] - place[p] + 4) % 4 === 1 ? cw : ccw;
  const al = D('A', 'x') + D('x', 'B'), be = D('B', 'y') + D('y', 'A'), ga = D('A', 'y') + D('y', 'B'), de = D('B', 'x') + D('x', 'A');
  const m = Math.min(de - be, ga - al), out = {first: al + be, second: ga + de, values: null};
  if (m > 1e-9) { const h = m / 4, a = [1, 2, 3, 4].map(k => be + k * h), b = [0, h, a[3] + al, a[3] + al + h];
    out.values = simulate([op('A', a[0], 'R', 'y'), op('A', a[1], 'W', 'y', 1), op('A', a[2], 'R', 'x'), op('A', a[3], 'W', 'x', 1), op('B', b[0], 'W', 'x', 2), op('B', b[1], 'W', 'y', 2), op('B', b[2], 'R', 'x'), op('B', b[3], 'R', 'y')], D);
    if ([out.values[0], out.values[2], out.values[6], out.values[7]].join() !== '2,0,1,2') throw Error('loop test'); }
  return out;
}

// ------------------------------------------------------------- navigation
const slides = [...document.querySelectorAll('main > section')], done = new Set(); let cur = 0;
const parts = [...new Set(slides.map(s => s.dataset.part))];
parts.forEach(p => { const b = document.createElement('button'); b.textContent = p; b.onclick = () => go(slides.findIndex(s => s.dataset.part === p)); $('#parts').append(b); });
function go(i, push = true) {
  cur = clamp(i, 0, slides.length - 1); slides.forEach((s, k) => s.classList.toggle('on', k === cur)); const s = slides[cur];
  if (!done.has(s.id)) { done.add(s.id); init[s.id]?.(); }
  [...$('#parts').children].forEach(b => b.classList.toggle('on', b.textContent === s.dataset.part));
  $('#count').textContent = `${cur + 1} / ${slides.length}`; $('#prev').disabled = !cur; $('#next').disabled = cur === slides.length - 1;
  scrollTo(0, 0); if (push) history.replaceState(null, '', '#' + s.id);
}
const fromHash = () => Math.max(0, slides.findIndex(s => s.id === location.hash.slice(1)));
$('#prev').onclick = () => go(cur - 1); $('#next').onclick = () => go(cur + 1);
addEventListener('hashchange', () => go(fromHash(), false));
addEventListener('keydown', e => { if (e.target.matches('input') || e.altKey || e.ctrlKey || e.metaKey) return;
  if (['ArrowRight', 'PageDown'].includes(e.key)) { go(cur + 1); e.preventDefault(); } if (['ArrowLeft', 'PageUp'].includes(e.key)) { go(cur - 1); e.preventDefault(); } });
go(fromHash());
