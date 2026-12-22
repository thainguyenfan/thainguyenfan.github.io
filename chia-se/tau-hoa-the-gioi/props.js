/* Cây cối, nhà cửa, thú vật, đoàn tàu và nhà ga */
(() => {
'use strict';
const { B, V, rng, mix } = TAU, T = THREE, PI = Math.PI;
const pick = (r, a) => a[Math.floor(r() * a.length)];

// ---------- Cây cối ----------
const round = (b, r, cs) => { b.cyl(.35, .5, 3, 0, 0, 0, '#7B5536', 5); const c = pick(r, cs); b.ico(2.5, 0, 4.6, 0, c, { d: 1, ry: r() * 6 }).ico(1.7, 1.3, 3.7, .8, mix(c, '#000000', .1), { ry: r() * 6 }).ico(1.6, -1.2, 4, -.7, mix(c, '#FFFFFF', .08), { ry: r() * 6 }); };
const PR = {
  tree: (b, r) => round(b, r, ['#4E9A47', '#5FAE50', '#3F8742']),
  maple: (b, r) => round(b, r, ['#E0692F', '#D9432F', '#F0A33A', '#E88A2E']),
  sakura: (b, r) => { round(b, r, ['#F7B4CB', '#F49DBB', '#FBCBDB']); for (let i = 0; i < 4; i++) b.cyl(.35, .35, .06, r() * 5 - 2.5, .3, r() * 5 - 2.5, '#F7B4CB', 5); },
  eucalyptus: (b, r) => { b.cyl(.3, .45, 6, 0, 0, 0, '#E3D8C6', 6); for (let i = 0; i < 4; i++) b.ico(1.6 + r(), r() * 3 - 1.5, 6 + r() * 2, r() * 3 - 1.5, pick(r, ['#7FA36B', '#8FB07A', '#6D9560']), { sy: .7 }); },
  roundtree: (b, r) => { b.cyl(.25, .3, 2.6, 0, 0, 0, '#7B5536', 5); b.ball(2, 0, 4.2, 0, pick(r, ['#4F9A4B', '#62A955']), { seg: 8 }); },
  olive: (b, r) => { b.cyl(.35, .6, 2, 0, 0, 0, '#8A7358', 5, { rz: .15 }); for (let i = 0; i < 3; i++) b.ico(1.5, r() * 2.4 - 1.2, 2.8 + r(), r() * 2 - 1, pick(r, ['#8DA065', '#9DAE76', '#7D9159']), { sy: .8 }); },
  birch: (b, r) => { b.cyl(.2, .3, 6, 0, 0, 0, '#F1EDE4', 5); for (let i = 0; i < 4; i++) b.box(.5, .15, .5, 0, 1 + i * 1.2, 0, '#4A4642'); for (let i = 0; i < 3; i++) b.ico(1.3, r() * 2 - 1, 5.4 + i * .8, r() * 2 - 1, '#E9F1F6', { sy: .9 }); },
  pine: (b, r) => { b.cyl(.3, .45, 2, 0, 0, 0, '#6D4A31', 5); const c = pick(r, ['#2F7446', '#3B8350', '#2A6840']); for (let i = 0; i < 3; i++) b.cone(2.4 - i * .6, 3.2, 0, 1.5 + i * 1.8, 0, mix(c, '#FFFFFF', i * .05), 7, { ry: i }); },
  pineSnow: (b, r) => { b.cyl(.3, .45, 2, 0, 0, 0, '#6D4A31', 5); for (let i = 0; i < 3; i++) { b.cone(2.4 - i * .6, 3.2, 0, 1.5 + i * 1.8, 0, '#3B7A5B', 7, { ry: i }).cone(1.75 - i * .45, 2.3, 0, 2.5 + i * 1.8, 0, '#F7FBFE', 7, { ry: i }); } },
  cypress: (b, r) => { b.cyl(.2, .25, 1, 0, 0, 0, '#6D4A31', 5).ball(1.1, 0, 4.4, 0, pick(r, ['#2F6B3D', '#3A7746']), { sy: 3.7, seg: 7 }); },
  stonepine: (b, r) => { b.cyl(.25, .45, 6, 0, 0, 0, '#8A6143', 5); for (let i = 0; i < 4; i++) b.ico(1.9, Math.cos(i * 1.6) * 1.6, 6.7 + r() * .5, Math.sin(i * 1.6) * 1.6, pick(r, ['#4A8A48', '#5B9A52']), { sy: .5 }); },
  acacia: (b, r) => { b.cyl(.25, .4, 4.4, 0, 0, 0, '#7D5B3C', 5); b.beam(V(0, 3, 0), V(2, 5.4, 0), .3, '#7D5B3C').beam(V(0, 3, 0), V(-1.6, 5.2, .6), .3, '#7D5B3C'); b.ico(3.2, .6, 5.8, 0, '#7E9A42', { sy: .28, d: 1 }).ico(2.1, -1.4, 5.3, .8, '#90AA4C', { sy: .3 }); },
  palm: (b, r) => { const a = r() * 6, k = .5 + r() * .8; let p = V(0, 0, 0); for (let i = 0; i < 5; i++) { const q = V(Math.cos(a) * k * (i + 1) * (i + 1) * .08, (i + 1) * 1.5, Math.sin(a) * k * (i + 1) * (i + 1) * .08); b.beam(p, q, .5 - i * .04, i % 2 ? '#9A7650' : '#87643F'); p = q; } for (let i = 0; i < 7; i++) { const t = i / 7 * PI * 2, u = V(Math.cos(t), 0, Math.sin(t)), s = V(-u.z, 0, u.x), c = i % 2 ? '#4FA046' : '#3E8C40', m = p.clone().addScaledVector(u, 1.9).add(V(0, .7, 0)), e = p.clone().addScaledVector(u, 3.7).add(V(0, -.9, 0)); b.tri(p, m.clone().addScaledVector(s, .55), m.clone().addScaledVector(s, -.55), c).tri(m.clone().addScaledVector(s, .55), e, m.clone().addScaledVector(s, -.55), c); } if (r() > .5) b.ico(.35, p.x + .3, p.y - .3, p.z, '#8A5A34').ico(.35, p.x - .3, p.y - .3, p.z + .2, '#8A5A34'); },
  bamboo: (b, r) => { for (let i = 0; i < 7; i++) { const x = r() * 2.4 - 1.2, z = r() * 2.4 - 1.2, h = 5 + r() * 3.5; b.cyl(.13, .16, h, x, 0, z, pick(r, ['#8DB84B', '#6FA23F']), 5, { rx: r() * .2 - .1, rz: r() * .2 - .1 }); b.ico(.9, x, h * .92, z, pick(r, ['#77B04A', '#5E9A40']), { sy: 1.1 }); } },
  cactus: (b, r) => { const c = '#4F8F4B'; b.cyl(.5, .55, 5, 0, 0, 0, c, 7).ball(.5, 0, 5, 0, c, { seg: 6 }).cyl(.3, .3, 1.6, 1.3, 2.6, 0, c, 6).box(1.2, .55, .55, .7, 2.3, 0, c).cyl(.3, .3, 1.4, -1.2, 3.2, 0, c, 6).box(1.1, .5, .5, -.6, 3, 0, c).ico(.35, 0, 5.6, 0, '#F06C9B'); },
  bush: (b, r) => { const c = pick(r, ['#5AA24C', '#6DB057', '#4B9145']); b.ico(1.1, 0, .6, 0, c, { sy: .8 }).ico(.8, 1, .5, .3, c, { sy: .8 }); if (r() > .5) for (let i = 0; i < 4; i++) b.ico(.18, r() * 1.8 - .7, 1.25, r() * 1.2 - .5, pick(r, ['#FF7FA0', '#FFD84A', '#FFFFFF'])); },
  rock: (b, r) => { b.ico(1 + r() * .8, 0, .4, 0, pick(r, ['#9A958A', '#87837A', '#ABA598']), { ry: r() * 6, sy: .7 }); if (r() > .5) b.ico(.6, 1.3, .2, .5, '#8E897E', { ry: r() * 6 }); },
  tulip: (b, r) => { const C = ['#E8413C', '#F7C948', '#F58FB3', '#8C5BD6', '#FF8A3D']; for (let j = 0; j < 4; j++) { const c = pick(r, C); b.box(9, .35, .9, 0, .1, j * 1.5 - 2, '#4E8F3E'); for (let i = 0; i < 8; i++) b.cone(.36, .8, i * 1.1 - 3.9, .7, j * 1.5 - 2, c, 4, { rx: PI }); } },
  house: (b, r, P) => { const [w, f] = P.house, W = 5 + r() * 2, c = mix(w, pick(r, ['#FFFFFF', '#E7B98F', '#C9DDE8']), r() * .3); b.box(W, 3.4, 4.6, 0, -.6, 0, c); if (f === '#CDA873' || f === '#C79B62') b.box(W + .4, .5, 5, 0, 2.8, 0, f).box(W * .4, 1.8, 2.6, W * .2, 3.2, 0, c).dome(1.1, W * .2, 5, 0, f, { seg: 8 }); else { b.gable(W + .9, 2.4, 5.8, 0, 2.8, 0, f); b.box(.7, 1.8, .7, W * .28, 3.6, -.9, '#8A6A58'); } b.box(1.1, 1.9, .1, -.4, -.4, 2.33, '#6B4630'); for (const x of [-W * .34, W * .3]) b.g.box(.9, .9, .12, x, 1, 2.3, '#FFF'); for (const z of [-1, 1]) b.g.box(W + .1, .9, .8, 0, 1, z * 1.1, '#FFF'); },
};
TAU.prop = (b, name, x, y, z, s, r, P) => b.at(x, y, z, r() * PI * 2, s, b => PR[name](b, r, P));

// ---------- Thú vật (mặt nhìn về +z) ----------
const Q = { // thân [rộng,cao,dài], chân, cổ [dài, nghiêng], đầu [rộng,cao,dài], màu, màu phụ
  buffalo: [[2, 2, 3.8], 1.5, [.6, .9], [1.1, 1.1, 1.7], '#5B5A62', '#3F3E46', 'horns'], elephant: [[3, 3, 4.4], 2, [.4, .7], [2, 2.1, 1.9], '#9AA0A9', '#7F858F', 'elephant'],
  cat: [[.9, .9, 2], .9, [.4, .5], [1.1, 1, 1], '#EADCC6', '#5A4438', 'cat'], cat2: [[.9, .9, 2], .9, [.4, .5], [1.1, 1, 1], '#F09A4A', '#FFFFFF', 'cat'], goat: [[1.1, 1.2, 2.2], 1.3, [.8, .5], [.8, .8, 1.3], '#F3EDE2', '#6E5A48', 'goat'],
  deer: [[1.1, 1.2, 2.4], 1.8, [1.3, .4], [.8, .8, 1.2], '#C98B52', '#F6E7D0', 'antler'], rabbit: [[1.1, 1.1, 1.6], .5, [.2, .4], [1, 1, 1], '#FFFFFF', '#F7B9C8', 'rabbit'], panda: [[2.2, 2.1, 2.8], .9, [.2, .5], [1.9, 1.7, 1.5], '#FFFFFF', '#2B2B30', 'panda'],
  tiger: [[1.4, 1.5, 3], 1.2, [.5, .7], [1.4, 1.3, 1.3], '#F2913A', '#3A2A20', 'stripe'], camel: [[1.4, 1.5, 3], 2.2, [1.9, .55], [.8, .8, 1.5], '#D3A262', '#B5854B', 'hump'], donkey: [[1.2, 1.3, 2.6], 1.5, [1, .7], [.8, .9, 1.6], '#9B9390', '#EFEAE4', 'long'],
  giraffe: [[1.4, 1.6, 2.6], 2.8, [4.2, .22], [.9, .9, 1.6], '#F0BD5B', '#A5682E', 'giraffe'], bear: [[2, 2, 3], 1, [.3, .7], [1.6, 1.5, 1.6], '#7A4E30', '#C99A6C', 'bear'], boar: [[1.4, 1.5, 2.6], .8, [.2, 1], [1.1, 1.1, 1.7], '#6B5142', '#3E2F27', 'tusk'],
  lion: [[1.4, 1.5, 3], 1.2, [.5, .7], [1.3, 1.3, 1.3], '#E5AE58', '#9C5A28', 'mane'], bull: [[1.9, 2, 3.6], 1.4, [.5, .9], [1.1, 1.1, 1.5], '#3A2C2A', '#1F1817', 'horns'], dog: [[1, 1, 2.2], 1, [.6, .5], [1, 1, 1.3], '#C78B4F', '#FFFFFF', 'dog'],
  cow: [[1.8, 1.8, 3.4], 1.3, [.6, .7], [1.1, 1.1, 1.6], '#FFFFFF', '#2F2D33', 'cow'], sheep: [[1.8, 1.7, 2.6], .9, [.3, .7], [.8, .9, 1.2], '#FAF7F0', '#3A3638', 'wool'], fox: [[.9, .9, 2], .8, [.3, .6], [1, .9, 1.2], '#FFFFFF', '#DDE7EF', 'fox'],
  bison: [[2, 2.3, 3.6], 1.2, [.3, 1.1], [1.4, 1.5, 1.5], '#6B4429', '#40281A', 'bison'], jaguar: [[1.3, 1.4, 3], 1.1, [.5, .7], [1.2, 1.1, 1.3], '#EDB04C', '#3A2A20', 'spots'], llama: [[1.3, 1.4, 2.4], 1.6, [1.9, .15], [.8, .8, 1.2], '#F6EBD8', '#D8475A', 'llama'],
  capybara: [[1.5, 1.4, 2.6], .6, [.2, .5], [1.1, 1.1, 1.6], '#A8703F', '#6E4527', 'capy'], horse: [[1.3, 1.5, 2.8], 1.9, [1.6, .6], [.8, .9, 1.7], '#9A5B34', '#3B2417', 'mane2'],
};
TAU.beast = (b, type) => {
  if (type === 'duck') { b.ball(1.1, 0, 1.1, 0, '#FFFFFF', { sz: 1.4, sy: .8 }).cone(.5, 1, 0, 1.2, -1.6, '#FFFFFF', 5, { rx: -1 }).cyl(.35, .45, 1.2, 0, 1.5, .9, '#FFFFFF', 7).ball(.65, 0, 3, 1, '#2F8A57').box(.6, .2, .8, 0, 2.7, 1.8, '#F59E2E').box(.14, .2, .2, .4, 3.1, 1.5, '#1F1F24').box(.14, .2, .2, -.4, 3.1, 1.5, '#1F1F24'); for (const s of [-1, 1]) b.box(.2, .5, .2, .4 * s, 0, 0, '#F59E2E').box(.5, .12, .7, .4 * s, 0, .2, '#F59E2E'); return b; }
  if (type === 'kangaroo') { const c = '#B97B4E'; b.ball(1.3, 0, 2.5, -.2, c, { sy: 1.25, seg: 8 }).ball(.8, 0, 2.3, .5, '#EBCDA9', { sy: 1.3 }).ball(.75, 0, 4.2, .4, c, { sy: 1.2 }).box(.9, .9, 1.4, 0, 4.9, .9, c).box(.5, .4, .3, 0, 5, 1.7, '#3A2A24').beam(V(0, 1.6, -1), V(0, .3, -3.6), .5, c); for (const s of [-1, 1]) b.box(.3, 1.3, .2, .3 * s, 5.7, .6, c, { rz: -s * .15 }).box(.6, .3, 2, .8 * s, 0, .3, c).box(.7, 1.6, 1, .8 * s, .5, -.3, c).beam(V(.6 * s, 3.9, .7), V(.5 * s, 3, 1.5), .3, c).box(.12, .2, .2, .46 * s, 5.45, 1.2, '#1F1F24'); return b; }
  const [bd, leg, nk, hd, c, c2, x] = Q[type], [w, h, l] = bd, y = leg + h / 2; const pan = x === 'panda', wool = x === 'wool';
  b.box(w, h, l, 0, leg, 0, c); if (wool) for (let i = 0; i < 9; i++) b.ico(.85, (i % 3 - 1) * .75, leg + h * (.6 + (i % 2) * .3), (Math.floor(i / 3) - 1) * .95, c);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(w * .28, leg + .2, w * .3, sx * w * .34, 0, sz * l * .38, pan || wool || x === 'cat' && type === 'cat' ? c2 : c);
  const base = V(0, leg + h * .75, l * .42), e = base.clone().add(V(0, Math.cos(nk[1]) * nk[0], Math.sin(nk[1]) * nk[0])); b.beam(base.clone().add(V(0, -.3, -.2)), e, w * .5, c);
  const H = V(e.x, e.y - .1, e.z + hd[2] * .3), hy = H.y; b.box(hd[0], hd[1], hd[2], 0, hy - hd[1] * .3, H.z, type === 'cat' ? c : wool ? c2 : c);
  const f = H.z + hd[2] / 2, top = hy + hd[1] * .7, eye = (s, cc = '#1C1B20') => b.box(.12, .28, .28, s * (hd[0] / 2 + .02), hy + hd[1] * .18, H.z + hd[2] * .2, cc); eye(1, wool ? '#FFFFFF' : undefined); eye(-1, wool ? '#FFFFFF' : undefined);
  b.box(hd[0] * .7, hd[1] * .4, .3, 0, hy - hd[1] * .25, f, ['capy', 'horns', 'mane2', 'long', 'bison'].includes(x) ? c2 : x === 'elephant' ? c : '#F2DCC0').box(hd[0] * .3, .18, .1, 0, hy + hd[1] * .02, f + .16, '#2A2024');
  const ears = (ew, eh, cc = c, out = .35) => { for (const s of [-1, 1]) b.box(ew, eh, .22, s * hd[0] * out, top - .1, H.z - hd[2] * .25, cc, { rz: -s * .2 }); }; const tail = (len, cc = c, t = .22) => b.beam(V(0, leg + h * .8, -l / 2), V(0, leg + h * .8 - len * .7, -l / 2 - len * .7), t, cc);
  switch (x) {
    case 'horns': case 'bison': ears(.5, .4, c, .6); tail(1.6); for (const s of [-1, 1]) { b.beam(V(s * .4, top, H.z - .3), V(s * 1.4, top + .3, H.z - .5), .3, '#E9DFC9').beam(V(s * 1.4, top + .3, H.z - .5), V(s * 1.6, top + 1.1, H.z - .3), .2, '#F6F0E0'); } if (x === 'bison') b.ico(1.6, 0, leg + h, l * .25, c2, { sy: .9 }).ico(.6, 0, hy - hd[1] * .6, f - .3, c2); break;
    case 'elephant': tail(1.4); for (const s of [-1, 1]) b.box(1.9, 2.3, .3, s * 1.7, hy - 1, H.z - .7, c2, { ry: s * .5 }).beam(V(s * .6, hy - .6, f - .1), V(s * .7, hy - 1, f + 1.2), .25, '#FFF8E6'); b.beam(V(0, hy - .1, f), V(0, hy - 1.8, f + .7), .7, c).beam(V(0, hy - 1.7, f + .65), V(0, hy - 2.7, f + 1.2), .5, c); b.box(w + .1, .3, 2.2, 0, leg + h, 0, '#D8392B').box(w + .15, 1.2, 2, 0, leg + h - 1.1, 0, '#E9B949'); break;
    case 'cat': for (const s of [-1, 1]) b.cone(.3, .6, s * .35, top - .05, H.z, c2 === '#FFFFFF' ? c : c2, 4); b.beam(V(0, leg + h * .8, -l / 2), V(0, leg + h + 1.4, -l / 2 - .7), .25, c2 === '#FFFFFF' ? c : c2); if (type === 'cat') b.box(.8, .6, .1, 0, hy - .2, f + .02, c2); break;
    case 'goat': ears(.3, .5, c2, .55); tail(.5); for (const s of [-1, 1]) b.beam(V(s * .25, top, H.z - .2), V(s * .4, top + 1, H.z - .8), .18, c2); b.cone(.2, .7, 0, hy - hd[1] * .9, f - .2, c2, 4, { rx: PI }); break;
    case 'antler': ears(.3, .6, c, .55); b.box(.4, .5, .3, 0, leg + h * .6, -l / 2 - .1, c2); for (const s of [-1, 1]) { b.beam(V(s * .2, top, H.z - .3), V(s * .9, top + 1.5, H.z - .5), .15, '#8A6543').beam(V(s * .55, top + .8, H.z - .4), V(s * .4, top + 1.5, H.z), .12, '#8A6543'); } for (let i = 0; i < 6; i++) b.box(w + .04, .2, .2, 0, leg + h * .55 + (i % 2) * .35, -l * .35 + i * .3, c2); break;
    case 'rabbit': for (const s of [-1, 1]) b.box(.32, 1.6, .22, s * .28, top - .1, H.z - .2, c).box(.18, 1.2, .1, s * .28, top + .1, H.z - .06, c2); b.ico(.4, 0, leg + h * .5, -l / 2 - .2, c); break;
    case 'panda': for (const s of [-1, 1]) b.ico(.42, s * .75, top, H.z - .2, c2).box(.5, .6, .1, s * .45, hy + .1, f + .02, c2).box(.16, .2, .12, s * .45, hy + .3, f + .06, '#FFFFFF'); b.box(w + .06, h * .95, l * .28, 0, leg, l * .3, c2); break;
    case 'stripe': ears(.4, .4); tail(1.8, c, .25); for (let i = 0; i < 5; i++) b.box(w + .05, h * .7, .2, 0, leg + h * .33, -l * .4 + i * .6, c2); b.box(hd[0] + .04, .15, .6, 0, top - .25, H.z, c2); break;
    case 'spots': ears(.4, .4); tail(1.8, c, .25); for (let i = 0; i < 12; i++) b.box(w + .05, .28, .3, 0, leg + h * (.25 + (i % 3) * .26), -l * .42 + i * .24, c2); break;
    case 'hump': ears(.25, .4); tail(1); b.ico(.95, 0, leg + h + .1, -.1, c2, { sy: 1.1 }).box(w + .1, .8, 1.6, 0, leg + h * .45, -.1, '#C8413A').box(w + .14, .2, 1.65, 0, leg + h * .45, -.1, '#F2C14E'); break;
    case 'long': ears(.28, 1.2, c, .4); tail(1.2); break;
    case 'giraffe': ears(.3, .4, c, .6); tail(1.4, c2, .15); for (const s of [-1, 1]) b.cyl(.09, .09, .6, s * .22, top - .05, H.z - .3, c2, 4); for (let i = 0; i < 7; i++) b.box(w + .05, .45, .4, 0, leg + .3 + (i % 2) * .7, -l * .4 + i * .36, c2); for (let i = 0; i < 4; i++) { const p = base.clone().lerp(e, .2 + i * .2); b.box(w * .5 + .06, .4, w * .5 + .06, p.x, p.y, p.z, c2); } break;
    case 'bear': for (const s of [-1, 1]) b.ico(.35, s * .6, top, H.z - .2, c); break;
    case 'tusk': ears(.35, .45); tail(.6); b.box(.3, .5, l * .9, 0, leg + h - .1, 0, c2); for (const s of [-1, 1]) b.cone(.12, .5, s * .4, hy - .3, f + .1, '#FFF8E6', 4); break;
    case 'mane': b.ico(1.35, 0, hy + .15, H.z - .55, c2, { d: 1 }); ears(.35, .35); tail(1.8, c, .2); b.ico(.3, 0, leg + h * .8 - 1.3, -l / 2 - 1.3, c2); break;
    case 'dog': for (const s of [-1, 1]) b.box(.25, .8, .5, s * .6, hy - .1, H.z - .2, '#8A5A30'); b.beam(V(0, leg + h * .8, -l / 2), V(0, leg + h + .8, -l / 2 - .5), .25, c).box(w + .06, h * .5, .7, 0, leg, .5, c2); b.box(w * .6, .25, w * .6, e.x, e.y - .35, e.z, '#D8392B'); break;
    case 'cow': ears(.6, .35, c2, .65); tail(1.6); b.box(w + .05, h * .6, 1, 0, leg + h * .35, -.9, c2).box(w * .6, h * .5, .8, w * .22, leg + h * .4 + .2, .8, c2).box(.8, .4, .8, 0, leg - .3, -.8, '#F5B5B8'); for (const s of [-1, 1]) b.cone(.12, .5, s * .35, top, H.z - .3, '#E9DFC9', 4); break;
    case 'wool': ears(.5, .25, c2, .7); b.ico(.55, 0, top + .1, H.z - .3, c); break;
    case 'fox': for (const s of [-1, 1]) b.cone(.32, .7, s * .33, top - .05, H.z - .1, c, 4); b.ico(.6, 0, leg + .5, -l / 2 - .8, c, { sz: 1.9 }).cone(.35, .8, 0, hy - .5, f + .3, c, 4, { rx: PI / 2 }).box(.2, .2, .2, 0, hy - .2, f + .75, '#1F1F24'); break;
    case 'llama': ears(.22, .7, c, .3); b.ico(.5, 0, leg + h, -l / 2, c).box(w + .1, .8, 1.4, 0, leg + h * .5, 0, c2).box(w + .14, .22, 1.45, 0, leg + h * .72, 0, '#F2C14E').box(w * .62, .25, w * .62, 0, base.y + .9, base.z, '#3E9FB0'); break;
    case 'capy': ears(.25, .25, c2); b.ball(.45, 0, top + .4, H.z, '#F59E2E', { seg: 7 }).box(.15, .15, .3, 0, top + .8, H.z, '#4F9A4B'); break;
    case 'mane2': ears(.25, .5); b.beam(base.clone().add(V(0, .2, -.6)), e.clone().add(V(0, .7, -.5)), .3, c2); b.beam(V(0, leg + h * .9, -l / 2), V(0, leg - .1, -l / 2 - .6), .4, c2); break;
  }
  return b;
};

// ---------- Đoàn tàu ----------
const wheel = (r, c = '#2C2B36', c2 = '#F2C14E') => { const b = new B(); b.cyl(r, r, .45, 0, -.225, 0, c, 16).cyl(r * .72, r * .72, .5, 0, -.25, 0, '#C9393A', 16); for (let i = 0; i < 4; i++) b.box(r * 1.35, .56, .16, 0, -.28, 0, c2, { ry: i * PI / 4 }); b.cyl(r * .22, r * .22, .64, 0, -.32, 0, c2, 8); return b; };
TAU.makeTrain = (mats) => { // mats: {solid, paint, glow}
  const cars = [], M = (b, mt) => { const m = new T.Mesh(b.geometry(), mt); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; return m; };
  const wheels = (g, r, zs, list) => { const geo = wheel(r).geometry(); for (const z of zs) for (const s of [-1, 1]) { const h = new T.Group(), m = new T.Mesh(geo, mats.solid); m.castShadow = true; m.frustumCulled = false; h.rotation.z = PI / 2; h.position.set(1.32 * s, r, z); h.add(m); g.add(h); list.push([m, r]); } };
  { // đầu máy, dài 10, mũi ở z=+5
    const g = new T.Group(), s = new B(), p = new B(), w = []; s.box(2.6, .7, 9.4, 0, 1.15, -.1, '#2C2B36').box(3.1, .4, 9.7, 0, 1.75, -.1, '#C9393A');
    p.add(new T.CylinderGeometry(1.35, 1.35, 5.4, 18), '#FFFFFF', 0, 3.45, 1.7, { rx: PI / 2 });
    for (const z of [-.6, 1.5, 3.4]) s.add(new T.CylinderGeometry(1.41, 1.41, .22, 18), '#F2C14E', 0, 3.45, z, { rx: PI / 2 });
    s.add(new T.CylinderGeometry(1.25, 1.4, .5, 18), '#34333F', 0, 3.45, 4.6, { rx: PI / 2 }).add(new T.CylinderGeometry(.95, .95, .2, 18), '#4A4958', 0, 3.45, 4.9, { rx: PI / 2 });
    s.cyl(.5, .42, 1.5, 0, 4.6, 3.6, '#34333F', 12).cyl(.85, .5, .7, 0, 6, 3.6, '#34333F', 12).cyl(.9, .9, .2, 0, 6.65, 3.6, '#F2C14E', 12); p.dome(.62, 0, 4.7, 1.9, '#FFFFFF', { sy: 1.2 }); s.cyl(.66, .66, .2, 0, 4.62, 1.9, '#F2C14E', 12).dome(.42, 0, 4.75, .4, '#F2C14E', { sy: 1.3, seg: 10 });
    p.box(3.1, 2.1, 3.2, 0, 2.1, -3, '#FFFFFF'); for (const x of [-1.42, 1.42]) for (const z of [-4.45, -1.55]) p.box(.26, 1.7, .26, x, 4.2, z, '#FFFFFF'); p.box(3.1, .3, 3.2, 0, 5.8, -3, '#FFFFFF');
    const roof = new B(); roof.box(3.7, .28, 4, 0, 6.05, -3, '#34333F').box(2.6, .3, 4, 0, 6.3, -3, '#3F3E4B').box(1.3, .25, 4, 0, 6.55, -3, '#4A4958');
    s.cyl(.42, .5, .75, .5, 4.1, -3.3, '#2F6FB5', 8).ball(.42, .5, 5.2, -3.3, '#F3C9A5').cyl(.45, .45, .25, .5, 5.45, -3.3, '#2B3E63', 10); // bác lái tàu
    s.add(new T.CylinderGeometry(.42, .42, .5, 14), '#F2C14E', 0, 5.05, 4.55, { rx: PI / 2 }); const gl = new B(); gl.add(new T.CylinderGeometry(.33, .33, .1, 14), '#FFFFFF', 0, 5.05, 4.84, { rx: PI / 2 });
    s.box(3.2, .6, .4, 0, 1.3, 4.9, '#C9393A'); for (const x of [-1, 1]) s.add(new T.CylinderGeometry(.34, .34, .35, 10), '#8D8C99', x, 1.6, 5.25, { rx: PI / 2 }); for (let i = -3; i <= 3; i++) s.beam(V(i * .42, 1.4, 5), V(i * .3, .25, 5.9 - Math.abs(i) * .12), .16, '#F2C14E');
    g.add(M(s, mats.solid), M(p, mats.paint), M(roof, mats.solid), M(gl, mats.lamp)); wheels(g, .95, [-2.9, -.7, 1.5], w); wheels(g, .55, [3.7], w);
    const rods = []; const rb = new B(); rb.box(.16, .24, 4.7, 0, -.12, 0, '#D5D8DF'); const rg = rb.geometry(); for (const sd of [-1, 1]) { const m = new T.Mesh(rg, mats.solid); m.position.set(1.68 * sd, .95, -.7); g.add(m); rods.push([m, sd]); } cars.push({ g, w, rods, half: 5, wb: 3 });
  }
  const people = [], skin = ['#F3C9A5', '#D9A273', '#A86F47', '#7A4B30', '#F7D9BE'], cl = ['#EF6F6C', '#4BA3C7', '#F2C14E', '#62B36F', '#9B7BD8', '#F58FB3', '#FF9F43'], CP = ['#2F7FB8', '#3E9A62', '#E08A2C', '#8A5BC2'];
  for (let i = 0; i < 4; i++) { const g = new T.Group(), s = new B(), w = [], c = CP[i]; s.box(2.6, .5, 7.6, 0, 1.15, 0, '#2C2B36').box(3.1, .3, 7.9, 0, 1.6, 0, '#4A3A34'); for (const x of [-1.45, 1.45]) s.box(.2, 1.5, 7.8, x, 1.9, 0, c).box(.32, .2, 7.9, x, 3.35, 0, '#F2C14E').box(.24, .25, 7.82, x, 2.4, 0, mix(c, '#FFFFFF', .55)); for (const z of [-3.8, 3.8]) s.box(3.1, 1.5, .2, 0, 1.9, z, c).box(3.2, .2, .32, 0, 3.35, z, '#F2C14E');
    for (const x of [-1.4, 1.4]) for (const z of [-3.7, 3.7]) s.box(.16, 3, .16, x, 3.4, z, '#F2C14E'); for (let j = 0; j < 8; j++) s.box(3.7, .22, 1.02, 0, 6.35, -3.57 + j * 1.02, j % 2 ? '#FFFFFF' : c); s.box(2.3, .22, 7.7, 0, 6.55, 0, mix(c, '#FFFFFF', .2)); for (let j = 0; j < 8; j++) for (const x of [-1.86, 1.86]) s.box(.08, .5, .9, x, 5.95, -3.57 + j * 1.02, j % 2 ? '#FFFFFF' : c); s.box(.5, .3, 1.6, 0, 1.2, 4.4, '#2C2B36');
    g.add(M(s, mats.solid)); wheels(g, .62, [-2.6, 2.6], w);
    for (let q = 0; q < 7; q++) { const pb = new B(), n = i * 7 + q, k = cl[(n * 3) % 7]; pb.cyl(.32, .42, 1.1, 0, 0, 0, k, 8).ball(.4, 0, 1.5, 0, skin[n % 5]).box(.09, .1, .1, -.15, 1.5, .37, '#22222A').box(.09, .1, .1, .15, 1.5, .37, '#22222A'); if (n % 3 === 0) pb.cyl(.62, .62, .08, 0, 1.75, 0, '#F2E3B3', 10).cone(.6, .45, 0, 1.8, 0, '#F2E3B3', 10); else if (n % 3 === 1) pb.dome(.44, 0, 1.55, -.05, ['#3A2A24', '#7A4A2A', '#22222A'][n % 3 | 0], { seg: 8 }); else pb.cyl(.42, .42, .3, 0, 1.7, 0, cl[(n + 2) % 7], 8).box(.5, .08, .4, 0, 1.72, .5, cl[(n + 2) % 7]); const m = new T.Mesh(pb.geometry(), mats.solid); m.castShadow = true; m.frustumCulled = false; m.position.set(q % 2 ? .72 : -.72, 2, 3 - Math.floor(q / 2) * 1.9); if (q === 6) m.position.x = 0; m.rotation.y = (n * 1.7) % 1.2 - .6; g.add(m); people.push(m); }
    cars.push({ g, w, half: 4.2, wb: 2.6 }); }
  return { cars, people };
};

// Nhà ga: gốc tại vạch dừng, +z theo hướng tàu chạy, sân ga nằm phía x dương (đã xoay sẵn)
TAU.station = (b, P) => { const [w, f] = P.house; b.box(6, 1.5, 50, 6.2, -.9, -17, '#D8CFC0').box(.6, .12, 50, 3.5, .6, -17, '#F2C14E'); b.box(4, 4.4, 14, 7.6, .6, -20, w).gable(16, 2.6, 7.4, 7.2, 5, -20, f, { ry: PI / 2 }); for (let i = -2; i <= 2; i++) { b.box(.3, 4.4, .3, 4.4, .6, -20 + i * 3.6, f); if (i % 2) b.g.box(.2, 1.7, 1.8, 5.55, 2.2, -20 + i * 2.6, '#FFF'); } b.box(.2, 3, 1.7, 5.55, .6, -20, '#6B4630');
  for (const z of [-38, -4, 5]) b.cyl(.1, .14, 4.6, 8, .6, z, '#3A4148', 6).g.ball(.5, 8, 5.4, z, '#FFF', { seg: 7 }); for (const z of [-32, -9]) { b.box(.9, .15, 3, 7.6, 1.3, z, '#8A5A34').box(.15, .9, 3, 8, 1.4, z, '#8A5A34').box(.7, .7, .2, 7.6, .6, z - 1, '#3A4148').box(.7, .7, .2, 7.6, .6, z + 1, '#3A4148'); }
  const F = ['#EF6F6C', '#F2C14E', '#4BA3C7', '#62B36F', '#F58FB3']; for (let i = 0; i < 26; i++) { const t = i / 26, y = 5.2 - Math.sin((t * 3 % 1) * PI) * .8; b.tri(V(4.2, y, -40 + i * 1.8), V(4.2, y, -39 + i * 1.8), V(4.2, y - .9, -39.5 + i * 1.8), F[i % 5]); }
  // vạch dừng
  b.cyl(.14, .14, 5.6, 3.9, .6, 0, '#F4F1EA', 8); for (let i = 0; i < 5; i++) b.cyl(.17, .17, .55, 3.9, .7 + i * 1.1, 0, '#D8392B', 8); b.add(new T.CylinderGeometry(1, 1, .16, 8), '#D8392B', 3.9, 6.6, 0, { rx: PI / 2 }).box(1.2, .35, .3, 3.9, 6.42, 0, '#FFFFFF'); };
})();
