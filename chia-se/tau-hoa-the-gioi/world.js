/* Thế giới: đường ray vòng kín, địa hình, bầu trời, ga, cây cối */
(() => {
'use strict';
const { B, V, rng, mix, rgb, PLACES: P, SKY } = TAU, T = THREE, PI2 = Math.PI * 2, N = P.length, SEG = PI2 / N, R = 1700;
const ss = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, lerp = (a, b, t) => a + (b - a) * t, mod = (a, n) => ((a % n) + n) % n;

// Bẻ cong thế giới: vật càng xa càng chìm xuống, tạo cảm giác quả cầu nhỏ. Bỏ qua camera trực giao (bóng đổ)
const chunk = T.ShaderChunk.project_vertex, target = 'gl_Position = projectionMatrix * mvPosition;';
if (chunk.includes(target)) T.ShaderChunk.project_vertex = chunk.replace(target, 'if (projectionMatrix[2][3] < -0.5) { vec3 wUp = viewMatrix[1].xyz; float vv = dot(mvPosition.xyz, wUp); float hh = dot(mvPosition.xyz, mvPosition.xyz) - vv * vv; mvPosition.xyz -= wUp * hh * 0.00042; }\n' + target);

const rT = th => R + 26 * Math.sin(19 * th) + 9 * Math.sin(31 * th + 1);
const frac = th => { const u = mod(th, PI2) / SEG, i0 = Math.floor(u) % N, f = u - Math.floor(u); return [i0, (i0 + 1) % N, f]; };
const trackY = th => { const f = frac(th)[2], d = Math.min(f, 1 - f); return 6 + ss(.12, .28, d) * (2.3 * Math.sin(23 * th) + 1.7 * Math.sin(41 * th)); };
const seaAt = th => { const [, b, f] = frac(th); return P[b].sea ? ss(.2, .32, f) * (1 - ss(.66, .78, f)) : 0; };
// Bảng độ dài cung: s → θ
const M = 16384, S = new Float64Array(M + 1), pt = th => V(Math.cos(th) * rT(th), trackY(th), Math.sin(th) * rT(th)); { let p = pt(0); for (let i = 1; i <= M; i++) { const q = pt(i / M * PI2); S[i] = S[i - 1] + q.distanceTo(p); p = q; } }
const LEN = S[M], theta = s => { s = mod(s, LEN); let a = 0, b = M; while (b - a > 1) { const m = (a + b) >> 1; S[m] <= s ? a = m : b = m; } return (a + (s - S[a]) / (S[b] - S[a])) / M * PI2; };
const sOf = th => { const x = mod(th, PI2) / PI2 * M, i = Math.min(M - 1, Math.floor(x)); return lerp(S[i], S[i + 1], x - i); };
const at = (s, o = {}) => { const th = theta(s), p = pt(th), q = pt(th + .0004); o.p = p; o.t = q.sub(p).normalize(); o.n = V(o.t.z, 0, -o.t.x).normalize(); o.th = th; return o; };
const stS = P.map((_, i) => sOf(i * SEG)), side = i => i % 2 ? 1 : -1;

const hash = (x, y) => { const h = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return h - Math.floor(h); };
const noise = (x, y) => { const X = Math.floor(x), Y = Math.floor(y), a = x - X, b = y - Y, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b); return lerp(lerp(hash(X, Y), hash(X + 1, Y), u), lerp(hash(X, Y + 1), hash(X + 1, Y + 1), u), v); };
const GAP = LEN / N;
function ground(th, lat) {
  const [a, b, f] = frac(th), k = ss(.3, .7, f), i = f < .5 ? a : b, ds = (f < .5 ? f : f - 1) * GAP, d = Math.abs(lat), r = rT(th) + lat, x = Math.cos(th) * r, z = Math.sin(th) * r;
  const base = trackY(th) - .75, hill = lerp(P[a].hill, P[b].hill, k), n = noise(x / 62, z / 62) * .7 + noise(x / 27 + 9, z / 27) * .3;
  let h = base + (noise(x / 21, z / 21) - .4) * 2.6 * ss(6, 34, d) + n * hill * 1.25 * ss(34, 170, d);
  const sd = side(i), q = lat * sd, D = P[i].dist, flat = ss(105, 78, Math.abs(ds)) * (q > 0 ? ss(D + 85, D + 45, q) : ss(46, 26, d)); h = lerp(h, 5.35, flat);
  let sea = seaAt(th); if (P[i].bay) sea = Math.max(sea, ss(.34, .25, Math.abs(ds) / GAP) * ss(11, 21, q)); return lerp(h, -7, sea);
}
const polar = (x, z) => { const th = Math.atan2(z, x); return [th, Math.hypot(x, z) - rT(th)]; };
const LAT = [-270, -225, -185, -150, -122, -98, -78, -60, -45, -33, -23, -15, -9, -4, 4, 9, 15, 23, 33, 45, 60, 78, 98, 122, 150, 185, 225, 270];

const night = { value: 0 }, mats = {
  solid: new T.MeshLambertMaterial({ vertexColors: true, side: T.DoubleSide }), ground: new T.MeshLambertMaterial({ vertexColors: true }),
  paint: new T.MeshPhongMaterial({ vertexColors: true, color: '#D8342B', shininess: 70, specular: '#555555' }), glow: new T.MeshBasicMaterial({ vertexColors: true, side: T.DoubleSide }), lamp: new T.MeshBasicMaterial({ color: '#FFF3C4' }),
};
const mesh = (b, mt, cast = true) => { const m = new T.Mesh(b.geometry(), mt); m.castShadow = cast; m.receiveShadow = true; m.matrixAutoUpdate = true; return m; };

function buildChunk(i, scene) {
  const g = new T.Group(), me = P[i], r = rng(i * 991 + 7), tb = new B(), n = 36, th0 = (i - .5) * SEG, vs = [], hs = [];
  for (let a = 0; a <= n; a++) { const th = th0 + a / n * SEG; vs.push(LAT.map(l => { const h = ground(th, l), q = rT(th) + l; return V(Math.cos(th) * q, h, Math.sin(th) * q); })); }
  tb.max = 60; const pv = P[mod(i - 1, N)], nx = P[(i + 1) % N];
  for (let a = 0; a < n; a++) { const f = (a + .5) / n - .5, o = f < 0 ? pv : nx, w = ss(.3, .5, Math.abs(f)) * .5; for (let j = 0; j < LAT.length - 1; j++) { const A = vs[a][j], Bq = vs[a + 1][j], C = vs[a + 1][j + 1], D = vs[a][j + 1]; for (const t of [[A, Bq, C], [A, C, D]]) { const h = (t[0].y + t[1].y + t[2].y) / 3, k = r(); let c = mix(mix(me.g, me.g2, k), mix(o.g, o.g2, k), w); if (h < 1.6) c = mix(c, '#EBD9A6', ss(1.6, .4, h)); if (h > 30) c = mix(c, '#A79F8E', ss(30, 46, h) * .7); tb.tri(t[0], t[1], t[2], c); } } }
  const tm = mesh(tb, mats.ground, false); if (tm.geometry.attributes.normal.array[1] < 0) throw new Error('Mặt đất bị lật'); g.add(tm);
  // ray, tà vẹt, cầu
  const b = new B(), s0 = stS[i] - GAP / 2 - 4, s1 = stS[i] + GAP / 2 + 4, st = 4; let pf = at(s0), dist = 0; const strip = (a, c, l, rr, y, h, cc) => { const w = (f, x, yy) => f.p.clone().addScaledVector(f.n, x).add(V(0, yy, 0)); const p = [w(a, l, y), w(a, rr, y), w(c, rr, y), w(c, l, y)]; b.quad(p[0], p[3], p[2], p[1], cc); if (h) { const q = [w(a, l, y - h), w(a, rr, y - h), w(c, rr, y - h), w(c, l, y - h)]; b.quad(q[0], q[3], p[3], p[0], cc).quad(p[1], p[2], q[2], q[1], cc); } };
  for (let s = s0 + st; s <= s1; s += st) { const f = at(s), over = ground(f.th, 0) < f.p.y - 2.2; if (over) { strip(pf, f, -3.6, 3.6, -.3, 1.3, '#C6A37C'); for (const x of [-3.5, 3.2]) strip(pf, f, x, x + .3, 1, .25, '#D9502F'); const yaw = Math.atan2(f.t.x, f.t.z); b.at(f.p.x, f.p.y, f.p.z, yaw, 1, b => { b.box(.25, 1.3, .25, -3.35, -.3, 0, '#D9502F').box(.25, 1.3, .25, 3.35, -.3, 0, '#D9502F'); }); if (++dist % 5 === 0) b.at(f.p.x, 0, f.p.z, yaw, 1, b => { b.box(6, f.p.y + 5.4, 2, 0, -7, 0, '#B99A78').box(8, 1.2, 2.8, 0, f.p.y - 2.6, 0, '#CDB08C').box(7.4, 2.4, 3.6, 0, -1.4, 0, '#A58763'); }); } else strip(pf, f, -2.9, 2.9, -.28, .9, '#A99C8B');
    for (const x of [-1.42, 1.18]) strip(pf, f, x, x + .24, .12, .3, '#8D93A3'); pf = f; }
  for (let s = s0; s < s1; s += 2.1) { const f = at(s); b.at(f.p.x, f.p.y - .32, f.p.z, Math.atan2(f.t.x, f.t.z), 1, b => b.box(4.1, .26, .75, 0, 0, 0, '#7A5237')); }
  // phong cảnh
  const D = me.dist, sd = side(i); for (let q = 0, tries = 0; q < 105 && tries < 320; tries++) { const ds = (r() - .5) * GAP, l = (r() > .5 ? 1 : -1) * (8.5 + Math.pow(r(), 1.7) * 150), th = i * SEG + ds / GAP * SEG, same = l * sd > 0; if (same && Math.abs(ds) < (me.id === 'fuji' ? 105 : 66) && Math.abs(l) < D + 62) continue; if (!same && ds > -58 && ds < 18 && Math.abs(l) < 25) continue; const h = ground(th, l); if (h < 1.7) continue; const o = Math.abs(ds) / GAP > .42 ? (ds < 0 ? pv : nx) : me; let nm = o.props[Math.floor(r() * o.props.length)]; if ((nm === 'house' || nm === 'tulip') && (Math.abs(l) < 13 || Math.abs(l) > 95)) nm = 'bush'; const rr = rT(th) + l; TAU.prop(b, nm, Math.cos(th) * rr, h - .45, Math.sin(th) * rr, nm === 'house' ? 1 : .85 + r() * .75, r, o); q++; }
  if (me.id === 'ha-long') { for (let q = 0; q < 26; q++) { const ds = (r() - .5) * GAP * .62, l = sd * (30 + r() * 210), th = i * SEG + ds / GAP * SEG, rr = rT(th) + l; if (Math.abs(ds) < 95 && Math.abs(l) < 160) continue; TAU.karst(b, Math.cos(th) * rr, Math.sin(th) * rr, 6 + r() * 7, 14 + r() * 26, r); } }
  // ga
  const F = at(stS[i]), sg = new T.Group(), sb = new B(); TAU.station(sb, me); sg.add(mesh(sb, mats.solid)); if (sb._g) sg.add(mesh(sb._g, mats.glow, false)); sg.position.copy(F.p); sg.rotation.y = Math.atan2(F.t.x, F.t.z); sg.scale.x = -sd; g.add(sg);
  const sign = makeSign(me); sign.position.copy(F.p).addScaledVector(F.n, -sd * 5.2).addScaledVector(F.t, -31).add(V(0, 5.4, 0)); sign.rotation.y = Math.atan2(-F.t.x, -F.t.z) + sd * .5; g.add(sign);
  g.add(mesh(b, mats.solid)); if (b._g) g.add(mesh(b._g, mats.glow, false)); scene.add(g); return { g, F };
}
function makeSign(me) { const c = document.createElement('canvas'); c.width = 768; c.height = 288; const x = c.getContext('2d'); x.fillStyle = '#3A1F86'; x.fillRect(0, 0, 768, 288); x.strokeStyle = '#FFC93C'; x.lineWidth = 12; x.strokeRect(12, 12, 744, 264); x.textAlign = 'center'; const fit = (t, y, z, col) => { x.fillStyle = col; do { x.font = `800 ${z}px "Be Vietnam Pro",system-ui,sans-serif`; z -= 3; } while (x.measureText(t).width > 690 && z > 20); x.fillText(t, 384, y); }; fit(me.nat, 134, 92, '#FFFFFF'); fit(me.en, 226, 62, '#FFC93C');
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; const g = new T.Group(), m = new T.Mesh(new T.PlaneGeometry(9.6, 3.6), new T.MeshBasicMaterial({ map: t })); m.position.z = .2; const b = new B(); b.box(10, 4, .3, 0, -2, 0, '#25135C').cyl(.14, .14, 5, -3.6, -6.5, 0, '#3A4148', 6).cyl(.14, .14, 5, 3.6, -6.5, 0, '#3A4148', 6); g.add(m, mesh(b, mats.solid)); return g; }

function buildLandmark(i, scene) {
  const me = P[i], g = new T.Group(), b = new B(), F = at(stS[i]), k = { group: g, rng: rng(i * 31 + 3), mesh(bb) { const h = new T.Group(); h.add(mesh(bb, mats.solid)); if (bb._g) h.add(mesh(bb._g, mats.glow, false)); g.add(h); return h; } };
  const anim = TAU.LANDMARKS[me.id](b, k); const m = mesh(b, mats.solid); g.add(m); if (b._g) g.add(mesh(b._g, mats.glow, false));
  g.position.copy(F.p).addScaledVector(F.n, side(i) * me.dist).addScaledVector(F.t, 2); g.position.y = me.bay ? 0 : 5.5; const d = F.n.clone().multiplyScalar(-side(i)); g.rotation.y = Math.atan2(d.x, d.z); m.geometry.computeBoundingBox(); const H = m.geometry.boundingBox.max.y; g.traverse(o => { o.frustumCulled = false; }); scene.add(g); return { g, anim, H, front: d };
}

// ---------- Bầu trời ----------
function buildSky(scene) {
  const u = { top: { value: new T.Color() }, bot: { value: new T.Color() }, sun: { value: new T.Color() }, dir: { value: V(0, 1, 0) }, n: night };
  const dome = new T.Mesh(new T.SphereGeometry(900, 24, 16), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, depthTest: false, fog: false, uniforms: u, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 d;uniform vec3 top,bot,sun,dir;uniform float n;void main(){vec3 q=normalize(d);float h=q.y;vec3 c=mix(bot,top,smoothstep(-.02,.55,h));float s=max(dot(q,normalize(dir)),0.);c+=sun*(pow(s,18.)*.22*(1.-n*.6));c=mix(c,mix(sun,vec3(1.),.6),smoothstep(.9975,.9985,s));gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}' })); dome.renderOrder = -10; dome.frustumCulled = false; scene.add(dome);
  const r = rng(5), p = []; for (let i = 0; i < 900; i++) { const a = r() * PI2, h = r() * .95 + .04, q = Math.sqrt(1 - h * h); p.push(Math.cos(a) * q * 700, h * 700, Math.sin(a) * q * 700); } const sg = new T.BufferGeometry(); sg.setAttribute('position', new T.Float32BufferAttribute(p, 3)); const sm = new T.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, uniforms: { n: night }, vertexShader: 'varying float k;void main(){k=fract(position.x*7.31);gl_PointSize=1.5+k*2.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying float k;uniform float n;void main(){gl_FragColor=vec4(1.,1.,1.,smoothstep(.3,1.,n)*(.35+.65*k));}' }); const stars = new T.Points(sg, sm); stars.renderOrder = -9; stars.frustumCulled = false; scene.add(stars);
  // mây
  const cb = new B(); for (const [x, y, z, s] of [[0, 0, 0, 6], [6, -.8, 1, 4.6], [-6, -.8, 0, 4.4], [2, 1.6, -2, 4.6], [11, -1.6, 0, 2.8], [-10.5, -1.6, 1, 2.8]]) cb.ico(s, x, y, z, '#FFFFFF', { d: 1, sy: .62 }); const cm = new T.MeshLambertMaterial({ vertexColors: true, emissive: '#B4B0C4', emissiveIntensity: .5 }), clouds = new T.InstancedMesh(cb.geometry(), cm, 150), o = new T.Object3D(); for (let i = 0; i < 150; i++) { const th = i / 150 * PI2 + r() * .03, q = rT(th) + (r() > .5 ? 1 : -1) * (60 + r() * 210); o.position.set(Math.cos(th) * q, 88 + r() * 46, Math.sin(th) * q); o.rotation.y = r() * 6; o.scale.setScalar(.9 + r() * 1.3); o.updateMatrix(); clouds.setMatrixAt(i, o.matrix); } clouds.frustumCulled = false; scene.add(clouds);
  // nước
  const wm = new T.MeshPhongMaterial({ color: '#2FA3C7', flatShading: true, shininess: 60, specular: '#7FB6C8', transparent: true, opacity: .93 }), wt = { value: 0 }; wm.onBeforeCompile = s => { s.uniforms.wt = wt; s.vertexShader = 'uniform float wt;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvec4 wq=modelMatrix*vec4(position,1.);transformed.y+=sin(wq.x*.11+wt*1.1)*.28+sin(wq.z*.14-wt*.9+wq.x*.05)*.26;'); }; const pg = new T.PlaneGeometry(1000, 1000, 90, 90); pg.rotateX(-Math.PI / 2); const water = new T.Mesh(pg, wm); water.receiveShadow = true; water.frustumCulled = false; scene.add(water);
  return { u, dome, stars, water, wt, cm };
}
const C = h => new T.Color(h), MOOD = P.map(p => { const k = SKY[p.sky]; return { t: C(k.t), b: C(k.b), s: C(k.s), si: k.si, hi: k.hi, n: k.n, alt: k.alt, g: C(p.g) }; });
Object.assign(TAU, { W: { N, SEG, LEN, GAP, at, theta, stS, side, frac, seaAt, ground, polar, trackY, mats, night, mesh, buildChunk, buildLandmark, buildSky, MOOD, ss, lerp, mod } });
})();
