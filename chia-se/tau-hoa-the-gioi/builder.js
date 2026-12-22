/* Bộ dựng khối low-poly: gom mọi khối vào một lưới có màu theo đỉnh, mỗi mô hình chỉ tốn 1–2 lượt vẽ */
(() => {
'use strict';
const T = THREE, V = (x, y, z) => new T.Vector3(x, y, z);
const cache = new Map(), _c = new T.Color();
const rgb = h => { if (typeof h !== 'string') return h; let v = cache.get(h); if (!v) { _c.set(h); v = [_c.r, _c.g, _c.b]; cache.set(h, v); } return v; };
const mix = (a, b, t) => { a = rgb(a); b = rgb(b); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; };
const col = c => typeof c === 'string' ? rgb(c) : c;
const rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const geo = new Map();
const G = (k, f) => { let g = geo.get(k); if (!g) { g = f(); if (g.index) g = g.toNonIndexed(); geo.set(k, g); } return g; };
const m1 = new T.Matrix4(), q1 = new T.Quaternion(), e1 = new T.Euler(), a = V(), b_ = V(), c_ = V(), n = V(), ab = V(), ac = V();

class B {
  constructor() { this.p = []; this.n = []; this.c = []; this.m = new T.Matrix4(); this.st = []; this._g = null; }
  get g() { return this._g || (this._g = Object.assign(new B(), { m: this.m })); } // lớp phát sáng ban đêm
  at(x, y, z, ry, s, fn) {
    const old = this.m;
    this.m = old.clone().multiply(new T.Matrix4().compose(V(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(0, ry, 0)), V(s, s, s)));
    if (this._g) this._g.m = this.m; fn(this); this.m = old; if (this._g) this._g.m = old; return this;
  }
  // Chia đôi cạnh dài để mặt phẳng lớn cong theo thế giới (xem world.js), không bị đất che
  _tri(p, q, r, c1, c2, c3) {
    const M = (this.max || 14) ** 2, x = p.distanceToSquared(q), y = q.distanceToSquared(r), z = r.distanceToSquared(p);
    if (x > M || y > M || z > M) {
      const A = p.clone(), B1 = q.clone(), C = r.clone(), mid = (u, w) => u.clone().add(w).multiplyScalar(.5);
      if (x >= y && x >= z) { const m = mid(A, B1); this._tri(A, m, C, c1, c1, c3); this._tri(m, B1, C, c2, c2, c3); }
      else if (y >= z) { const m = mid(B1, C); this._tri(A, B1, m, c1, c2, c2); this._tri(A, m, C, c1, c3, c3); }
      else { const m = mid(C, A); this._tri(A, B1, m, c1, c2, c1); this._tri(m, B1, C, c3, c2, c3); }
      return;
    }
    ab.subVectors(q, p); ac.subVectors(r, p); n.crossVectors(ab, ac).normalize();
    this.p.push(p.x, p.y, p.z, q.x, q.y, q.z, r.x, r.y, r.z);
    this.n.push(n.x, n.y, n.z, n.x, n.y, n.z, n.x, n.y, n.z);
    this.c.push(c1[0], c1[1], c1[2], c2[0], c2[1], c2[2], c3[0], c3[1], c3[2]);
  }
  tri(p, q, r, c) { c = col(c); this._tri(a.copy(p).applyMatrix4(this.m), b_.copy(q).applyMatrix4(this.m), c_.copy(r).applyMatrix4(this.m), c, c, c); return this; }
  quad(p, q, r, s, c) { return this.tri(p, q, r, c).tri(p, r, s, c); }
  // f(x,y,z) trong hệ toạ độ khối đơn vị → màu
  add(g, c, x, y, z, o = {}) {
    e1.set(o.rx || 0, o.ry || 0, o.rz || 0, o.order || 'XYZ');
    m1.compose(V(x, y, z), q1.setFromEuler(e1), V(o.sx ?? 1, o.sy ?? 1, o.sz ?? 1)).premultiply(this.m);
    if (g.index) g = g.toNonIndexed();
    const P = g.attributes.position.array, f = typeof c === 'function' ? c : null, k = f ? null : col(c);
    for (let i = 0; i < P.length; i += 9) {
      const kk = f ? col(f((P[i] + P[i + 3] + P[i + 6]) / 3, (P[i + 1] + P[i + 4] + P[i + 7]) / 3, (P[i + 2] + P[i + 5] + P[i + 8]) / 3)) : k;
      this._tri(a.set(P[i], P[i + 1], P[i + 2]).applyMatrix4(m1), b_.set(P[i + 3], P[i + 4], P[i + 5]).applyMatrix4(m1), c_.set(P[i + 6], P[i + 7], P[i + 8]).applyMatrix4(m1), kk, kk, kk);
    }
    return this;
  }
  // y luôn là mặt đáy của khối
  box(w, h, d, x, y, z, c, o) { return this.add(G('box', () => new T.BoxGeometry(1, 1, 1)), c, x, y + h / 2, z, { ...o, sx: w, sy: h, sz: d }); }
  cyl(rt, rb, h, x, y, z, c, seg = 10, o) { return this.add(G(`c${rt}/${rb}/${seg}`, () => new T.CylinderGeometry(rt, rb, 1, seg)), c, x, y + h / 2, z, { ...o, sy: h }); }
  cone(r, h, x, y, z, c, seg = 8, o) { return this.add(G(`k${seg}`, () => new T.ConeGeometry(1, 1, seg)), c, x, y + h / 2, z, { ...o, sx: r, sy: h, sz: r }); }
  pyr(w, h, x, y, z, c, o) { return this.cone(w * Math.SQRT1_2, h, x, y, z, c, 4, { ry: Math.PI / 4, ...o }); }
  ball(r, x, y, z, c, o = {}) { return this.add(G(`s${o.seg || 8}`, () => new T.SphereGeometry(1, o.seg || 8, Math.round((o.seg || 8) * .7))), c, x, y, z, { ...o, sx: r * (o.sx || 1), sy: r * (o.sy || 1), sz: r * (o.sz || 1) }); }
  ico(r, x, y, z, c, o = {}) { return this.add(G(`i${o.d || 0}`, () => new T.IcosahedronGeometry(1, o.d || 0)), c, x, y, z, { ...o, sx: r * (o.sx || 1), sy: r * (o.sy || 1), sz: r * (o.sz || 1) }); }
  dome(r, x, y, z, c, o = {}) { return this.add(G(`d${o.seg || 14}`, () => new T.SphereGeometry(1, o.seg || 14, 6, 0, Math.PI * 2, 0, Math.PI / 2)), c, x, y, z, { ...o, sx: r * (o.sx || 1), sy: r * (o.sy || 1), sz: r * (o.sz || 1) }); }
  torus(r, t, x, y, z, c, o = {}) { return this.add(new T.TorusGeometry(r, t, 6, o.seg || 16, o.arc || Math.PI * 2), c, x, y, z, o); }
  lathe(pts, x, y, z, c, seg = 12, o = {}) { return this.add(new T.LatheGeometry(pts.map(p => new T.Vector2(p[0], p[1])), seg), c, x, y, z, o); }
  gable(w, h, d, x, y, z, c, o = {}) { // nóc chạy theo trục x
    const g = G('gable', () => { const g = new T.BufferGeometry(), t = [];
      const A = [-.5, 0, .5], B1 = [.5, 0, .5], C = [.5, 0, -.5], D = [-.5, 0, -.5], E = [-.5, 1, 0], F = [.5, 1, 0];
      for (const f of [[A, B1, F], [A, F, E], [C, D, E], [C, E, F], [B1, C, F], [D, A, E], [A, C, B1], [A, D, C]]) for (const p of f) t.push(...p);
      g.setAttribute('position', new T.Float32BufferAttribute(t, 3)); return g; });
    return this.add(g, c, x, y, z, { ...o, sx: w, sy: h, sz: d });
  }
  beam(p, q, t, c, t2 = t) {
    const d = V().subVectors(q, p), len = d.length(), o = this.m;
    this.m = o.clone().multiply(new T.Matrix4().compose(V().addVectors(p, q).multiplyScalar(.5), new T.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize()), V(1, 1, 1)));
    this.box(t, len, t2, 0, -len / 2, 0, c); this.m = o; return this;
  }
  // Mái cong kiểu Á Đông: w×d ở diềm, kw×kd ở nóc, góc hất lên một đoạn curl
  roof(w, d, h, x, y, z, c, o = {}) {
    const kw = o.kw ?? w * .55, kd = o.kd ?? .3, curl = o.curl ?? h * .35, N = 4, ring = [];
    const U = [[-1, 1], [-.5, 1], [0, 1], [.5, 1], [1, 1], [1, .5], [1, 0], [1, -.5], [1, -1], [.5, -1], [0, -1], [-.5, -1], [-1, -1], [-1, -.5], [-1, 0], [-1, .5]];
    for (let i = 0; i <= N; i++) { const t = i / N, hw = (w + (kw - w) * t) / 2, hd = (d + (kd - d) * t) / 2, yy = h * Math.pow(t, 1.45);
      ring.push(U.map(([ux, uz]) => { const cn = Math.pow(Math.abs(ux * uz), 2) * (1 - t) * (1 - t), e = 1 + cn * .06; return V(x + ux * hw * e, y + yy + cn * curl, z + uz * hd * e); })); }
    for (let i = 0; i < N; i++) for (let j = 0; j < 16; j++) { const k = (j + 1) % 16, cc = o.c2 && j % 2 ? o.c2 : c; this.quad(ring[i][j], ring[i][k], ring[i + 1][k], ring[i + 1][j], cc); }
    for (let j = 1; j < 15; j++) { this.tri(ring[0][0], ring[0][j + 1], ring[0][j], o.under || '#6B3A28'); this.tri(ring[N][0], ring[N][j], ring[N][j + 1], c); }
    if (o.ridge) { this.box(kw + .4, .5, kd + .5, x, y + h - .1, z, o.ridge); }
    return this;
  }
  // Ô cửa vòm nhọn / tròn dẹt áp lên tường hướng +z (hoặc xoay bằng ry quanh gốc đã đặt)
  arch(w, h, x, y, z, c, o = {}) {
    const N = 6, r = w / 2, hs = h - r * (o.pt ? 1.3 : 1), pts = [V(x - r, y, z), V(x + r, y, z), V(x + r, y + hs, z)];
    for (let i = 1; i < N; i++) { const t = i / N * Math.PI; pts.push(V(x + Math.cos(t) * r, y + hs + (o.pt ? (1 - Math.abs(Math.cos(t))) * r * 1.3 * (.6 + .4 * Math.sin(t)) : Math.sin(t) * r), z)); }
    pts.push(V(x - r, y + hs, z)); for (let i = 1; i < pts.length - 1; i++) this.tri(pts[0], pts[i], pts[i + 1], c); return this;
  }
  geometry() { const g = new T.BufferGeometry();
    g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(this.c, 3)); return g; }
  get empty() { return !this.p.length; }
}
Object.assign(window.TAU, { B, V, rng, mix, rgb });
})();
