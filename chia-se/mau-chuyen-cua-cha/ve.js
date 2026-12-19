/* Mẩu chuyện của cha — bộ vẽ (phát triển từ Mẩu chuyện của mẹ).
   Cha: to lớn, vai rộng, hàm vuông; các nét mặt stern/hard/held/onetear/broken/gentle dành cho người hay giấu lòng.
   Người theo tỉ lệ thật (đơn vị cm), mặt có hướng nhìn, mí mắt, nước mắt, nếp nhăn theo tuổi;
   bối cảnh có nguồn sáng, hậu cảnh mờ dần khi máy quay lại gần. Khung: 400 × 300.
   Hình học đầu (H, HH, drop) phải khớp với _src/build.py để bóng thoại né mặt. */
(() => {
  'use strict';
  const INK = '#33222A';
  let uid = 0;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const mix = (a, b, t) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(lerp(v, B[i], t)).toString(16).padStart(2, '0')).join(''); };
  const dark = (c, t) => mix(c, '#2A1430', t), light = (c, t) => mix(c, '#FFF6E6', t);
  const n = v => +v.toFixed(2);

  /* ---------- Vóc dáng theo tuổi (cm) ---------- */
  const HT = [[0, 52], [1, 76], [2, 88], [4, 103], [7, 122], [11, 143], [15, 164], [18, 170], [99, 170]];
  function height(age, f, big) {
    let h = 170;
    for (let i = 1; i < HT.length; i++) if (age <= HT[i][0]) { const [a, x] = HT[i - 1], [b, y] = HT[i]; h = lerp(x, y, (age - a) / (b - a)); break; }
    if (f && age > 12) h = Math.min(h, 160);
    if (age > 58) h -= (age - 58) * .28;
    if (big) h += 9 - Math.max(0, age - 58) * .22;
    return h;
  }
  const headH = age => 18 + 8.8 * (1 - Math.exp(-age / 4.5));
  const DROP = { stand: 0, sit: .44, kneel: .25, chair: .18 };

  /* ---------- Nhân vật ---------- */
  const WHO = {
    me:    { f: 1, top: '#E9A79B', cloth: 'bo', bottom: '#5D4A63' },
    cha:   { f: 0, top: '#5F7C93', cloth: 'shirt', bottom: '#3A3F4C', big: 1 },
    ban:   { f: 0, top: '#FFFFFF', cloth: 'school', bottom: '#3F5E8C', style: 'boy' },
    tu:    { f: 0, top: '#8E9C6B', cloth: 'work', bottom: '#4A4A46', style: 'short' },
    ngoai: { f: 1, top: '#6E9E96', cloth: 'bo', bottom: '#2E2A38', style: 'lowbun', scarf: 1 },
    bin:   { f: 0, top: '#F0C45C', cloth: 'tee', bottom: '#4B6E98' },
    na:    { f: 1, top: '#B5D3A0', cloth: 'tee', bottom: '#D98BA0' },
    vy:    { f: 1, top: '#B9A7D8', cloth: 'tee', bottom: '#4A4660', style: 'long' },
    mit:   { f: 1, top: '#F3A7B5', cloth: 'tee', bottom: '#7FA6C9', style: 'pig' },
    nurse: { f: 1, top: '#CFE6EC', cloth: 'scrub', bottom: '#CFE6EC', style: 'bunup' },
    lan:   { f: 1, top: '#D9A35E', cloth: 'bo', bottom: '#4D4038', style: 'lowbun' },
  };
  const AGE = { me: 30, cha: 32, ban: 9, tu: 48, ngoai: 62, bin: 8, na: 4, vy: 26, mit: 4, nurse: 34, lan: 45 };
  function look(c) {
    const b = WHO[c.who], age = c.age == null ? AGE[c.who] : +c.age;
    const g = clamp((age - 40) / 30, 0, 1);
    let hair = c.hair || (age < 2 ? '#4A342E' : g < .5 ? mix('#2B1C1E', '#77696D', g * 2) : mix('#77696D', '#DAD5DA', (g - .5) * 2));
    const big = b.big || 0;
    if (big && !c.hair) hair = age < 40 ? '#221619' : age < 56 ? mix('#221619', '#6E6468', (age - 40) / 16) : age < 64 ? mix('#6E6468', '#CFCBD0', (age - 56) / 8) : mix('#CFCBD0', '#FBF9FB', clamp((age - 64) / 5, 0, 1));
    let style = c.style || b.style;
    if (!style && big) style = age < 35 ? 'slick' : age < 56 ? 'short' : 'thin';
    if (!style) {
      if (c.who === 'me') style = age < 44 ? 'tail' : age < 57 ? 'bob' : 'lowbun';
      else if (b.f) style = age < 9 ? 'pig' : 'long';
      else style = age < 13 ? 'boy' : 'man';
    }
    if (age < 1.6 && !c.walk) style = 'fuzz';
    let skin = mix(c.who === 'bin' && age > 14 ? '#EFC3A1' : '#F8D5BC', '#E6BE9F', g * .6);
    if (big) skin = age < 33 ? '#F0C3A0' : age < 40 ? mix('#F0C3A0', '#D39C77', (age - 33) / 7) : mix('#D39C77', '#DDB095', clamp((age - 52) / 14, 0, 1));
    if (c.who === 'tu') skin = '#D6A27E';
    const stub = c.stub != null ? +c.stub : (big && age >= 35) || c.who === 'tu' ? 1 : 0;
    return { ...b, age, hair, style, skin, stub, man: big || c.who === 'tu' ? 1 : 0, top: c.top || b.top, cloth: c.cloth || b.cloth, h: height(age, b.f, big), hh: headH(age) * (c.walk && age < 2 ? 1.2 : 1), k: clamp((14 - age) / 13, 0, 1), w: clamp((age - (big ? 35 : 38)) / (big ? 30 : 32), 0, 1) };
  }

  /* ---------- Nét mặt ----------
     o: độ mở mắt · gx,gy: hướng nhìn · bi/bo: đầu mày trong/ngoài (âm = nhướng) · mw,mc,mo: miệng rộng, cong, mở
     sq: mí dưới nâng (cười thật) · t: 1 rưng rưng, 2 lăn dài · cl: mắt nhắm (s ngủ, l cười) · bag: quầng mắt */
  const X = {
    calm:   { o: .85, mc: 1.5, mw: 9 },
    soft:   { o: .62, gy: .35, mc: 4, mw: 10, bi: -1, sq: .25, bl: .5 },
    tender: { o: .5, gy: .6, mc: 5, mw: 10.5, bi: -2, sq: .3, bl: .7, nod: .45 },
    smile:  { o: .85, mc: 6, mw: 12, bi: -1, sq: .3, bl: .5 },
    laugh:  { cl: 'l', mc: 7, mw: 14, mo: .8, bi: -3, bo: -2, bl: .8 },
    joy:    { cl: 'l', mc: 7, mw: 13, mo: .45, bi: -4, bl: .9, t: 2 },
    proud:  { o: .8, gy: -.25, mc: 5, mw: 11, bi: -3, sq: .35, bl: .5, t: 1 },
    bitter: { o: .72, mc: 4, mw: 10, bi: -5, bo: 2, sq: .35, bl: .5, t: 1 },
    worried:{ o: .95, mc: -2, mw: 8, bi: -5, bo: 2 },
    sad:    { o: .6, gy: .45, mc: -3.5, mw: 8, bi: -5, bo: 3, bl: .2 },
    tears:  { o: .72, mc: -3, mw: 8.5, bi: -6, bo: 3, t: 2, bl: .6 },
    cry:    { cl: 's', mc: -4, mw: 10, mo: .35, bi: -7, bo: 3, t: 2, bl: .9 },
    wail:   { cl: 's', mc: -4, mw: 12, mo: .9, bi: -7, bo: 2, t: 2, bl: 1 },
    pain:   { cl: 's', mc: -3, mw: 12, mo: .5, bi: 4, bo: -1, teeth: 1, bl: .8, sweat: 1 },
    tired:  { o: .42, gy: .3, mc: -.8, mw: 8, bi: -2, bo: 2, bag: 1 },
    sleep:  { cl: 's', mc: 1.5, mw: 7.5, bi: -1, bl: .4 },
    peace:  { cl: 's', mc: 4, mw: 9.5, bi: -2, bl: .6 },
    shock:  { o: 1.18, mc: -1, mw: 7, mo: .6, bi: -6, bo: -4 },
    talk:   { o: .85, mc: 3, mw: 10, mo: .4, bi: -1 },
    ask:    { o: 1, mc: 1, mw: 8, mo: .4, bi: -4, bo: -1 },
    angry:  { o: .85, mc: -3, mw: 11, mo: .55, bi: 4, bo: -2, teeth: 1 },
    cold:   { o: .6, gx: .6, mc: -2, mw: 8, bi: 2, bo: 0 },
    // người cha: cảm xúc bị giữ lại
    stern:  { o: .68, mc: -1.2, mw: 10, bi: 3.4, bo: -1.4, fur: 1 },
    hard:   { o: .8, mc: -3, mw: 11, bi: 5.4, bo: -2.4, fur: 1.5, jaw: 1 },
    grin:   { o: .66, mc: 7, mw: 13.5, bi: -1, bo: -2.5, sq: .45, bl: .25 },
    half:   { o: .6, gy: .3, mc: 2.8, mw: 9.5, bi: .6, bo: -.4, sq: .3 },
    gentle: { o: .5, gy: .7, mc: 3, mw: 10, bi: -2.6, bo: 1, sq: .3, nod: .45, red: .3 },
    awk:    { o: .8, gx: -.9, gy: .2, mc: -.8, mw: 7, bi: -3, bo: 0, bl: .5, sweat: 1 },
    held:   { o: .6, gy: -.1, mc: -2.6, mw: 8.5, bi: -4.6, bo: 2, t: 1, red: 1, jaw: 1, fur: .7, quiver: 1 },
    onetear:{ o: .56, gy: .25, mc: -1.4, mw: 8.8, bi: -5, bo: 2.4, t: 3, red: 1, jaw: 1, fur: .6, quiver: 1 },
    moved:  { o: .5, gy: .4, mc: 4, mw: 10.5, bi: -5.4, bo: 2, t: 3, red: 1, sq: .35, quiver: 1 },
    broken: { cl: 's', mc: -4.6, mw: 12.5, mo: .38, bi: -7.5, bo: 2.4, t: 2, red: 1, teeth: 1, fur: 1, jaw: 1 },
    spent:  { o: .36, gy: .45, mc: -1.6, mw: 8.5, bi: -2.4, bo: 2.4, bag: 1, red: .6, fur: .4 },
    think:  { o: .8, gx: .5, gy: -.5, mc: -.5, mw: 8, bi: -2, bo: 0 },
  };

  /* ---------- Đầu: đỉnh sọ −50, cằm +50 ---------- */
  function eye(x, y, w, h, E, side, t, L, lw) {
    const id = 'e' + (++uid), far = side * t > 0 ? 1 - .26 * Math.abs(t) : 1;   // mắt phía xa hẹp lại
    w *= far;
    const cr = side; // góc ngoài
    const lashC = mix(L.hair, INK, .6);
    if (E.cl) {
      const up = E.cl === 'l' ? -h * .95 : h * .75;
      const a = `M${n(x - w)} ${n(y + (up < 0 ? 2 : -.5))} Q${n(x)} ${n(y + up * 1.5)} ${n(x + w)} ${n(y + (up < 0 ? 2 : -.5))}`;
      return `<path d="${a}" fill="none" stroke="${lashC}" stroke-width="${n(lw * 2)}" stroke-linecap="round"/>` +
        (up > 0 ? [.45, .72, .95].map(q => `<path d="M${n(x + cr * w * q)} ${n(y + h * .55 * (1.15 - q))} l${n(cr * 1.8)} ${n(2.2)}" stroke="${lashC}" stroke-width="${n(lw * .9)}" stroke-linecap="round"/>`).join('') : '') +
        `<path d="M${n(x - w * .8)} ${n(y - h * 1.15)} Q${n(x)} ${n(y - h * 1.6)} ${n(x + w * .8)} ${n(y - h * 1.1)}" fill="none" stroke="${dark(L.skin, .35)}" stroke-width="${n(lw * .7)}" opacity=".55"/>`;
    }
    const o = E.o == null ? .85 : E.o, sq = E.sq || 0;
    const uy = y - h * 1.75 * o + h * .2, ly = y + h * (1.25 - sq * .9), ix = cr * -1;
    const L0 = `${n(x - w)} ${n(y + (ix < 0 ? .8 : -.6))}`, R0 = `${n(x + w)} ${n(y + (ix > 0 ? .8 : -.6))}`;
    const shape = `M${L0} Q${n(x - w * .15 * cr * -1)} ${n(uy - h * .35)} ${R0} Q${n(x)} ${n(ly)} ${L0}Z`;
    const ir = h * 1.06, px = x + clamp((E.gx || 0) + t * .35, -1, 1) * w * .42, py = y - h * .12 + (E.gy || 0) * h * .5;
    const iris = L.age > 60 ? '#6A5046' : '#5A3526';
    return `<clipPath id="${id}"><path d="${shape}"/></clipPath><path d="${shape}" fill="#FFFBF6"/>
      <g class="blk" clip-path="url(#${id})"><circle cx="${n(px)}" cy="${n(py)}" r="${n(ir)}" fill="${dark(iris, .35)}"/><circle cx="${n(px)}" cy="${n(py + ir * .18)}" r="${n(ir * .78)}" fill="${iris}"/><ellipse cx="${n(px)}" cy="${n(py + ir * .5)}" rx="${n(ir * .6)}" ry="${n(ir * .36)}" fill="#B9794F" opacity=".85"/>
        <circle cx="${n(px)}" cy="${n(py)}" r="${n(ir * .42)}" fill="#1B0F12"/><path d="M${n(x - w - 1)} ${n(uy - 3)} H${n(x + w + 1)} V${n(uy + h * .8)} Q${n(x)} ${n(uy + h * .1)} ${n(x - w - 1)} ${n(uy + h * .9)}Z" fill="#4A2A3A" opacity=".24"/>
        <circle cx="${n(px - ir * .34)}" cy="${n(py - ir * .38)}" r="${n(ir * .28)}" fill="#fff"/><circle cx="${n(px + ir * .36)}" cy="${n(py + ir * .34)}" r="${n(ir * .13)}" fill="#fff" opacity=".9"/>
        ${E.red ? `<path d="M${n(x - w)} ${n(y - h * 2)} H${n(x + w)} V${n(y + h * 2)} H${n(x - w)}Z" fill="#E04A42" opacity="${n(.13 * E.red)}"/>` : ''}${E.t ? `<path d="M${n(x - w)} ${n(ly - h * .62)} Q${n(x)} ${n(ly - h * .25)} ${n(x + w)} ${n(ly - h * .62)} V${n(ly + 3)} H${n(x - w)}Z" fill="#DDF3FF" opacity=".85"/><ellipse cx="${n(px + ir * .2)}" cy="${n(ly - h * .5)}" rx="${n(ir * .3)}" ry="${n(ir * .14)}" fill="#fff"/>` : ''}</g>
      <path d="M${L0} Q${n(x - w * .15 * cr * -1)} ${n(uy - h * .35)} ${R0} l${n(cr > 0 ? 1.6 : 0)} ${cr > 0 ? -1.4 : 0} Q${n(x - w * .15 * cr * -1)} ${n(uy - h * .35 - lw * 2.4)} ${n(x - w - (cr < 0 ? 1.6 : 0))} ${n(y + (cr < 0 ? -2 : .8))}Z" fill="${lashC}" stroke="${lashC}" stroke-width="${n(lw * .5)}" stroke-linejoin="round"/>
      <path d="M${n(x - w * .78)} ${n(y + (ly - y) * .42)} Q${n(x)} ${n((ly + y + (ly - y) * .25) / 2 + .6)} ${n(x + w * .78)} ${n(y + (ly - y) * .42)}" fill="none" stroke="${dark(L.skin, .5)}" stroke-width="${n(lw * .65)}" opacity=".7"/>
      <path d="M${n(x - w * .85)} ${n(uy + h * .18)} Q${n(x)} ${n(uy - h * .75)} ${n(x + w * .88)} ${n(uy + h * .18)}" fill="none" stroke="${dark(L.skin, .42)}" stroke-width="${n(lw * .7)}" opacity=".75"/>`;
  }
  function hairBack(L, t, lw, part) {
    const H = L.hair, D = dark(H, .35), st = `fill="${D}" stroke="${INK}" stroke-width="${n(lw)}"`;
    switch (L.style) {
      case 'tail': return (part === 'front' ? '' : `<path d="M-30 -10 Q-46 34 -30 46 L30 46 Q46 34 34 -14Z" ${st}/>`) + (part === 'back' ? '' : `<path d="M${n(24 - t * 8)} 22 C52 30 50 62 40 88 C37 98 30 104 25 108 C28 92 24 76 20 62 C16 48 18 34 ${n(24 - t * 8)} 22Z" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M34 36 Q44 60 32 94M28 40 Q36 62 29 88" fill="none" stroke="${light(H, .3)}" stroke-width="${n(lw)}" opacity=".5"/>`);
      case 'bob': return `<path d="M-36 -20 C-54 10 -50 44 -42 54 C-30 60 -20 52 -18 40 L18 40 C20 52 30 60 42 54 C50 44 54 10 36 -20Z" ${st}/>`;
      case 'long': return `<path d="M-36 -20 C-54 20 -50 80 -44 104 C-30 112 30 112 44 104 C50 80 54 20 36 -20Z" ${st}/>`;
      case 'messy': case 'bunup': return `<path d="M-16 -50 C-28 -70 -12 -86 4 -84 C24 -84 28 -62 14 -50Z" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-12 -56 Q0 -80 14 -62M-6 -54 Q8 -70 18 -70" fill="none" stroke="${light(H, .35)}" stroke-width="${n(lw)}" opacity=".55"/>${L.style === 'messy' ? `<path d="M-14 -72 q-8 -8 -13 -5M14 -78 q8 -8 13 -2M20 -62 q8 0 11 6" fill="none" stroke="${H}" stroke-width="${n(lw * 1.3)}" stroke-linecap="round"/>` : ''}`;
      case 'lowbun': return `<path d="M-36 -14 Q-44 26 -28 38 H28 Q44 26 36 -14Z" ${st}/><ellipse cx="${n(-t * 30 + (t ? 0 : 26))}" cy="32" rx="17" ry="15" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-t * 30 + (t ? 0 : 26) - 10)} 30 q10 -12 20 0 q-8 10 -16 4" fill="none" stroke="${light(H, .3)}" stroke-width="${n(lw)}" opacity=".7"/>`;
      case 'pig': return [-1, 1].map(d => `<path d="M${d * 34} -8 C${d * 60} -14 ${d * 64} 18 ${d * 52} 40 C${d * 46} 34 ${d * 38} 22 ${d * 34} 10Z" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${d * 42} 0 Q${d * 56} 8 ${d * 52} 28" fill="none" stroke="${light(H, .3)}" stroke-width="${n(lw)}" opacity=".5"/><circle cx="${d * 37}" cy="-4" r="5" fill="#E8776F" stroke="${INK}" stroke-width="${n(lw)}"/>`).join('');
      default: return '';
    }
  }
  function strands(pts, col, lw, op) { return `<g fill="none" stroke="${col}" stroke-width="${n(lw)}" stroke-linecap="round" opacity="${op}">${pts.map(d => `<path d="${d}"/>`).join('')}</g>`; }
  function hairFront(L, t, lw) {
    const H = L.hair, st = `fill="url(#${L.hg})" stroke="${INK}" stroke-width="${n(lw)}" stroke-linejoin="round"`, hi = light(H, L.age > 55 ? .6 : .38), lo = dark(H, .5);
    const p = -9 + t * 13, s = t * 5;      // ngôi tóc xoay theo hướng mặt
    const w = 39 + L.k * 4;
    if (L.style === 'fuzz') return `<path d="M${-w + 4} -14 C${-w + 2} -50 ${w - 2} -50 ${w - 4} -14 C22 -33 8 -36 ${n(s)} -34 C-10 -36 -22 -32 ${-w + 4} -14Z" fill="${H}" opacity=".55"/>` + strands([`M${n(s)} -48 q-6 -9 2 -13`, `M${n(s + 3)} -48 q4 -8 9 -6`, `M-18 -44 Q-12 -38 -14 -32`, `M18 -44 Q12 -38 15 -32`, `M0 -47 Q2 -40 0 -34`], H, lw * 1.2, .9);
    const cap = `M${-w} 14 C${-w - 7} -22 -36 -60 ${n(s * .6)} -60 C36 -60 ${w + 7} -22 ${w} 14`;
    const radial = (fx, fy, ends) => ends.map(([x, y, cx, cy]) => `M${n(fx)} ${fy} Q${n(cx)} ${cy} ${x} ${y}`);
    if (L.style === 'slick') {   // vuốt sáp, phồng trước trán
      return `<path d="M${-w} 12 C${-w - 5} -14 -42 -44 ${n(-26 + s)} -56 C${n(-12 + s)} -76 ${n(26 + s)} -80 ${n(40 + s * .6)} -58 C${w + 6} -40 ${w + 3} -12 ${w} 12 L${w - 5} 14 C${w - 3} 0 ${w - 4} -12 ${w - 7} -21 C${n(26 + s)} -33 ${n(6 + s)} -37 ${n(-14 + s)} -31 C-25 -28 -31 -22 ${-w + 7} -13 C${-w + 4} -4 ${-w + 4} 4 ${-w + 5} 14Z" ${st}/>` +
        strands([`M${n(-20 + s)} -36 C${n(-16 + s)} -56 ${n(4 + s)} -68 ${n(28 + s)} -62`, `M${n(-8 + s)} -35 C${n(-4 + s)} -52 ${n(12 + s)} -60 ${n(33 + s)} -52`, `M${n(6 + s)} -37 C${n(12 + s)} -48 ${n(22 + s)} -50 ${n(35 + s)} -42`, `M${n(-27 + s)} -30 C${n(-30 + s)} -44 ${n(-20 + s)} -54 ${n(-10 + s)} -60`], '#8FA3C4', lw * 1.2, .6) + strands([`M${n(-25 + s)} -54 Q${n(-30 + s)} -42 ${n(-29 + s)} -28`, `M${n(16 + s)} -37 C${n(22 + s)} -42 30 -40 34 -32`], lo, lw * 1.2, .7);
    }
    if (L.style === 'short') {   // tóc lính, thái dương lùi dần
      const q = clamp((L.age - 34) / 20, 0, 1) * 5;
      return `<path d="M${-w} 12 C${-w - 5} -22 -35 -59 ${n(s * .6)} -59 C35 -59 ${w + 5} -22 ${w} 12 L${w - 4} 12 C${w - 3} 0 ${w - 4} -10 ${w - 6} -15 L${n(27 + s * .5)} ${n(-21 - q)} C${n(20 + s)} ${n(-33 - q)} ${n(10 + s)} ${n(-31 - q * .4)} ${n(s)} ${n(-30 - q * .3)} C${n(-10 + s)} ${n(-31 - q * .4)} ${n(-20 + s)} ${n(-33 - q)} ${n(-27 + s * .5)} ${n(-21 - q)} L${-w + 6} -15 C${-w + 4} -10 ${-w + 3} 0 ${-w + 4} 12Z" ${st}/>` +
        strands([-30, -24, -18, -12, -6, 0, 6, 12, 18, 24, 30].map((x, i) => `M${n(x + s)} ${-36 - (i % 2) * 5 - (1 - Math.abs(x) / 30) * 4} l${n(x * .05)} -8`), hi, lw, .5) + strands([-35, -33, 33, 35].map(x => `M${x} -12 l${x > 0 ? -.4 : .4} 12`), hi, lw, .45);
    }
    if (L.style === 'thin') {   // tóc bạc chải ngược, trán cao
      return `<path d="M${-w + 1} 8 C${-w - 6} -16 -40 -58 ${n(-6 + s * .6)} -65 C30 -70 ${w + 8} -28 ${w - 1} 8 L${w - 6} 2 C${w - 4} -8 ${w - 7} -18 ${w - 11} -25 C${n(22 + s * .6)} -37 ${n(12 + s)} -40 ${n(2 + s)} -38 C${n(-8 + s)} -37 ${n(-20 + s * .6)} -34 -28 -23 C${-w + 7} -16 ${-w + 4} -8 ${-w + 6} 2Z" ${st}/>` +
        strands([`M${n(-20 + s)} -34 Q-22 -54 -6 -62`, `M${n(-12 + s)} -37 Q-10 -55 6 -64`, `M${n(-3 + s)} -38 Q2 -56 16 -63`, `M${n(6 + s)} -39 Q14 -54 25 -57`, `M${n(16 + s)} -37 Q26 -46 33 -47`, `M-34 -14 Q-40 -30 -32 -44`, `M34 -14 Q41 -28 35 -40`, `M-37 4 Q-42 -8 -38 -18`, `M37 4 Q42 -8 39 -18`], '#A79FAE', lw, .75) + strands([`M${n(2 + s)} -64 q-3 -5 3 -8`, `M-31 -47 q-5 -1 -7 -5`], H, lw * 1.3, .9);
    }
    if (L.style === 'man') {
      return `<path d="${cap} C${w - 1} 2 ${w - 3} -8 ${w - 7} -18 C20 -24 12 -22 ${n(6 + s)} -30 C0 -20 -14 -18 -22 -26 C-28 -20 ${-w + 3} -8 ${-w} 14Z" ${st}/>` +
        strands([`M${n(8 + s)} -55 Q-8 -44 -20 -28`, `M${n(8 + s)} -55 Q2 -42 2 -28`, `M${n(8 + s)} -55 Q24 -44 30 -22`, `M0 -58 Q-28 -50 -36 -14`, `M14 -57 Q36 -46 38 -10`], hi, lw * .9, .42) + strands([`M${n(4 + s)} -52 Q-16 -40 -27 -24`, `M16 -52 Q30 -38 34 -16`], lo, lw, .5);
    }
    if (L.style === 'boy') {
      return `<path d="${cap} C${w - 1} 2 ${w - 3} -6 ${w - 6} -12 L27 -22 L21 -8 L12 -23 L${n(4 + s)} -7 L-6 -22 L-15 -8 L-22 -21 L-30 -8 C${-w + 4} -4 ${-w + 1} 4 ${-w} 14Z" ${st}/>` +
        strands([`M2 -56 Q-12 -40 -16 -12`, `M2 -56 Q4 -36 4 -12`, `M2 -56 Q20 -42 22 -13`, `M0 -58 Q-30 -46 -34 -8`, `M6 -58 Q34 -44 36 -8`], hi, lw * .9, .38) + `<path d="M-4 -58 q-8 -11 2 -13 q0 6 9 11" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/>`;
    }
    if (L.style === 'pig') {
      return `<path d="${cap} C${w - 1} 4 ${w - 3} -4 ${w - 6} -8 C26 -14 14 -15 ${n(s)} -14 C-14 -15 -26 -14 ${-w + 6} -8 C${-w + 3} -4 ${-w + 1} 4 ${-w} 14Z" ${st}/>` +
        strands([-28, -18, -8, 2, 12, 22, 31].map(x => `M${n(x * .35 + s)} -54 Q${x * .95} -36 ${x} -13`), hi, lw * .9, .36) + strands([`M${n(s * .6)} -60 L${n(s)} -40`], lo, lw, .7);
    }
    // rẽ ngôi, hai mái vén sang bên: mẹ, bà ngoại, vy
    const long = L.style === 'long' || L.style === 'bob' ? 34 : 14;
    const loose = L.style === 'tail' || L.style === 'messy' ? `<path d="M-31 -14 C-38 4 -33 18 -37 34M33 -12 C40 6 35 20 38 30M${n(p + 4)} -40 C${n(p + 22)} -30 27 -14 25 2" fill="none" stroke="${H}" stroke-width="${n(lw * 1.5)}" stroke-linecap="round"/>` : '';
    return `<path d="M${-w} ${long} C${-w - 8} -22 -36 -60 ${n(s * .6)} -60 C36 -60 ${w + 8} -22 ${w} ${long} C${w - 3} 8 ${w - 3} -8 ${w - 9} -19 C22 -30 ${n(p + 16)} -36 ${n(p)} -47 C${n(p - 6)} -36 -22 -30 ${-w + 9} -17 C${-w + 3} -7 ${-w + 3} 8 ${-w} ${long}Z" ${st}/>` +
      strands(radial(p, -55, [[-37, 2, -34, -44], [-34, -12, -26, -42], [-28, -21, -18, -42], [36, 2, 34, -46], [33, -14, 24, -44], [26, -24, 16, -44], [14, -33, 8, -45]]), hi, lw * .85, .4) +
      strands(radial(p, -57, [[-40, -6, -36, -50], [-31, -17, -22, -42], [38, -6, 38, -50], [30, -19, 20, -44]]), lo, lw, .5) + strands([`M${n(p)} -58 L${n(p)} -47`], lo, lw * 1.2, .8) + loose;
  }
  function helmet(c, t, lw) {
    if (!c.helmet) return '';
    const H = c.helmet, s = t * 4, b = -20;
    return `<path d="M-46 ${b} C-50 -58 -26 -80 0 -80 C26 -80 50 -58 46 ${b} Q0 ${b - 12} -46 ${b}Z" fill="${H}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-9 + s)} -79 C${n(-12 + s)} -60 ${n(-12 + s)} -46 ${n(-10 + s)} ${b - 6} H${n(10 + s)} C${n(12 + s)} -46 ${n(12 + s)} -60 ${n(9 + s)} -79Z" fill="${light(H, .3)}" stroke="${dark(H, .35)}" stroke-width="${n(lw * .8)}"/><path d="M-50 ${b + 1} Q0 ${b - 16} 50 ${b + 1} Q${n(48 + s)} ${b + 8} ${n(34 + s)} ${b + 4} Q0 ${b - 6} ${n(-34 + s)} ${b + 4} Q${n(-48 + s)} ${b + 8} -50 ${b + 1}Z" fill="${dark(H, .14)}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-34 -52 Q-28 -68 -16 -72" fill="none" stroke="#fff" stroke-width="${n(lw * 2.4)}" opacity=".6" stroke-linecap="round"/><path d="M-41 ${b + 4} C-40 12 -30 40 -14 50M41 ${b + 4} C40 12 30 40 14 50" fill="none" stroke="#3A3038" stroke-width="${n(lw * 1.6)}" opacity=".75"/>`;
  }
  function head(c, L, lw) {       // lw: bề dày nét trong hệ đầu
    const E = { ...(X[c.expr] || X.calm) };
    if (c.gx != null) E.gx = +c.gx; if (c.gy != null) E.gy = +c.gy; if (c.tear != null) E.t = +c.tear; if (c.bag) E.bag = 1;
    const t = clamp(c.turn || 0, -1, 1), k = L.k, nod = c.nod != null ? +c.nod : (E.nod || 0);
    const W = 37 + k * 4.5, ch = t * 7, id = 'f' + (++uid), S = L.skin, lx = c.lx || -1;
    L.hg = 'h' + uid;
    const J = L.man ? 1 : 0, fj = 41 - k * 3 + J * 2;   // hàm: trẻ con bầu hơn
    const face = `M${-W} -12 C${-W - 1} 12 ${n(-W + 5 - J * 3.6 + ch * .5 + (t < 0 ? 0 : 1))} ${27 + J * 4} ${n(-20 - J * 4.5 - k * 4 + ch)} ${fj} C${n(-11 - J * 3 + ch)} ${50 - k + J * 2} ${n(-5 - J * 3 + ch)} ${51 + J * 2} ${n(ch)} ${51 + J * 2} C${n(5 + J * 3 + ch)} ${51 + J * 2} ${n(11 + J * 3 + ch)} ${50 - k + J * 2} ${n(20 + J * 4.5 + k * 4 + ch)} ${fj} C${n(W - 5 + J * 3.6 + ch * .5)} ${27 + J * 4} ${W + 1} 12 ${W} -12 C${W} -50 ${-W} -50 ${-W} -12Z`;
    const fx = v => t * 13 + v * (1 - .14 * Math.abs(t)), dy = nod * 7;
    const ey = 4 + k * 8 + dy, ex = 17.6 + k * 1.4, ew = 8.9 + k * 1.4, eh = (5.6 + k * 1.7) * (J ? .86 : 1);
    const ny = ey + 17 - k * 5, my = ey + 28.5 - k * 7 - Math.max(0, nod) * 1.5, mx = t * 15;
    const line = dark(S, .55), sh = '#9A4A58';
    const brow = sd => {
      const bx = fx(sd * ex), y = ey - 12.5 - k * 1.5 + J * 1.8, bi = E.bi || 0, bo = E.bo || 0, f = sd * t > 0 ? 1 - .22 * Math.abs(t) : 1;
      const inx = bx - sd * 7.5 * f, oux = bx + sd * (9.5 + J * 1.6) * f, th = (L.f ? 1.5 : J ? 3.7 : 2.5) * (k > .6 ? .85 : 1);
      return `<path d="M${n(inx)} ${n(y + bi + th * .5)} Q${n(bx)} ${n(y - 3 + (bi + bo) * .35 - th)} ${n(oux)} ${n(y + 1 + bo)} Q${n(bx)} ${n(y - 2 + (bi + bo) * .35 + th * .6)} ${n(inx)} ${n(y + bi + th * 1.4)}Z" fill="${mix(L.hair, INK, J && L.age > 60 ? .12 : .25)}" ${J && L.age > 60 ? `stroke="#9A8F9B" stroke-width="${n(lw * .6)}"` : ''} opacity="${L.age < 2 ? .4 : .92}"/>` + (bi > 2 || bi < -4 ? `<path d="M${n(inx - sd * 2)} ${n(y + bi * .6 + 1)} q${n(-sd * 1)} 2 ${n(-sd * .4)} 4" fill="none" stroke="${line}" stroke-width="${n(lw * .7)}" opacity=".45"/>` : '');
    };
    const mw = (E.mw || 9) * (1 - .12 * Math.abs(t)) * (1 - k * .1), mc = E.mc || 0, mo = E.mo || 0;
    const lip = L.f && L.age > 14 ? mix('#CF6F6E', S, L.w * .45) : mix('#C97F72', S, .35);
    let mouth;
    if (mo) {
      const oh = 4 + mo * 10, cy = my - mc * .35;
      const d = mc < -1.5 ? `M${n(mx - mw)} ${n(cy + oh * .62)} C${n(mx - mw * .6)} ${n(cy - oh * .5)} ${n(mx + mw * .6)} ${n(cy - oh * .5)} ${n(mx + mw)} ${n(cy + oh * .62)} Q${n(mx)} ${n(cy + oh * 1.15)} ${n(mx - mw)} ${n(cy + oh * .62)}Z` : `M${n(mx - mw)} ${n(cy)} Q${n(mx)} ${n(cy + mc * .5)} ${n(mx + mw)} ${n(cy)} Q${n(mx + mw * .7)} ${n(cy + oh)} ${n(mx)} ${n(cy + oh)} Q${n(mx - mw * .7)} ${n(cy + oh)} ${n(mx - mw)} ${n(cy)}Z`;
      mouth = `<g class="mouth"><clipPath id="${id}m"><path d="${d}"/></clipPath><path d="${d}" fill="#702B38"/><g clip-path="url(#${id}m)"><rect x="${n(mx - mw)}" y="${n(cy - 4)}" width="${n(mw * 2)}" height="${n(4 + mc * .3 + 2.6)}" fill="#FFF9F2"/>${E.teeth ? `<rect x="${n(mx - mw)}" y="${n(cy + oh - 2.5)}" width="${n(mw * 2)}" height="4" fill="#FFF9F2"/>` : `<ellipse cx="${n(mx)}" cy="${n(cy + oh)}" rx="${n(mw * .6)}" ry="${n(oh * .4)}" fill="#D9747B"/>`}</g><path d="${d}" fill="none" stroke="${mix(lip, INK, .45)}" stroke-width="${n(lw * 1.2)}"/></g>`;
    } else {
      const a = `M${n(mx - mw)} ${n(my - mc * .45)} Q${n(mx)} ${n(my + mc)} ${n(mx + mw)} ${n(my - mc * .45)}`;
      mouth = `<g class="mouth"><path d="M${n(mx - mw * .82)} ${n(my - mc * .3)} Q${n(mx - mw * .3)} ${n(my - 3 + mc * .1)} ${n(mx)} ${n(my - 1.4 + mc * .25)} Q${n(mx + mw * .3)} ${n(my - 3 + mc * .1)} ${n(mx + mw * .82)} ${n(my - mc * .3)} Q${n(mx)} ${n(my + 5.6 + mc * .7)} ${n(mx - mw * .82)} ${n(my - mc * .3)}Z" fill="${lip}" opacity="${L.f ? .8 : .45}"/><path d="${a}" fill="none" stroke="${mix(lip, INK, .6)}" stroke-width="${n(lw * 1.35)}" stroke-linecap="round"/><path d="M${n(mx - mw * .35)} ${n(my + 6.6 + mc * .4)} q${n(mw * .35)} 1.6 ${n(mw * .7)} 0" fill="none" stroke="${line}" stroke-width="${n(lw * .7)}" opacity=".4"/></g>`;
      if (mc > 3) mouth += `<path d="M${n(mx - mw - 1.4)} ${n(my - mc * .45 - 1.6)} q-1 1.8 .3 3.2M${n(mx + mw + 1.4)} ${n(my - mc * .45 - 1.6)} q1 1.8 -.3 3.2" fill="none" stroke="${line}" stroke-width="${n(lw * .7)}" opacity=".5"/>`;
    }
    const nd = t >= 0 ? 1 : -1, nx = t * 17;
    const nose = `<path d="M${n(nx - nd * 1.5)} ${n(ey + 3)} Q${n(nx + nd * (1.5 + Math.abs(t) * 2))} ${n(ny - 6)} ${n(nx + nd * (2.4 + Math.abs(t) * 2.4))} ${n(ny - 1)} Q${n(nx + nd * 1.5)} ${n(ny + 2)} ${n(nx - nd * 2.2)} ${n(ny + 1.2)}" fill="none" stroke="${line}" stroke-width="${n(lw * .9)}" opacity="${J ? .85 : .62 - k * .2}" stroke-linecap="round"/>${J ? `<path d="M${n(nx - nd * 5.4)} ${n(ny - .5)} q${n(-nd * 1.4)} 2.4 ${n(nd * 1.2)} 3M${n(nx + nd * 6)} ${n(ny - 1)} q${n(nd * 1.2)} 2.2 ${n(-nd * 1)} 3" fill="none" stroke="${line}" stroke-width="${n(lw * .8)}" opacity=".6" stroke-linecap="round"/>` : ''}<ellipse cx="${n(nx - nd * .5)}" cy="${n(ny + 2.4)}" rx="4.6" ry="1.5" fill="${sh}" opacity=".2"/><ellipse cx="${n(nx + nd * .4)}" cy="${n(ny - 3.5)}" rx="1.3" ry="1.9" fill="#fff" opacity=".55"/>`;
    const w = L.w, tired = E.bag || 0;
    let wr = '';
    if (w > .08 || tired) {
      const op = clamp(w * 1.1, 0, .75);
      wr = `<g fill="none" stroke="${line}" stroke-width="${n(lw * .8)}" stroke-linecap="round">` + [-1, 1].map(d => {
        const bx = fx(d * ex);
        return `<path d="M${n(bx - ew * .7)} ${n(ey + eh * 1.75)} Q${n(bx)} ${n(ey + eh * 2.35)} ${n(bx + ew * .75)} ${n(ey + eh * 1.6)}" opacity="${n(Math.max(op * .75, tired * .6))}"/>` +
          (w > .08 ? `<path d="M${n(bx + d * (ew + 2.5))} ${n(ey - 1)} l${d * 4.5} -2.2M${n(bx + d * (ew + 2.5))} ${n(ey + 1.6)} l${d * 5} .6M${n(bx + d * (ew + 2))} ${n(ey + 4)} l${d * 4} 2.6" opacity="${n(op * .85)}"/><path d="M${n(nx + d * 6)} ${n(ny - .5)} Q${n(mx + d * (mw + 6))} ${n(my - 6)} ${n(mx + d * (mw + 4.5))} ${n(my + 3)}" opacity="${n(op * .8)}"/>` : '');
      }).join('') + (w > .35 ? `<path d="M${n(fx(-15))} -24 Q${n(fx(0))} -27 ${n(fx(15))} -24M${n(fx(-12))} -18.5 Q${n(fx(0))} -21 ${n(fx(13))} -18.5" opacity="${n(op * .5)}"/><path d="M${n(mx - 5)} ${n(my + 9)} q5 2 10 0" opacity="${n(op * .5)}"/>` : '') + '</g>';
      if (tired) wr += [-1, 1].map(d => `<ellipse cx="${n(fx(d * ex))}" cy="${n(ey + eh * 1.6)}" rx="${n(ew * .95)}" ry="${n(eh * .62)}" fill="#8A5A7A" opacity=".24"/>`).join('');
    }
    // râu, hàm siết, nếp cau mày, viền mắt đỏ: những chỗ cảm xúc rò ra
    let grit = '';
    if (L.stub) {
      const wh = L.age > 60;
      grit += `<g clip-path="url(#${id})"><path d="M${n(-W)} 14 C${n(-30 + ch)} 24 ${n(-22 + mx * .5)} ${n(my - 9)} ${n(mx)} ${n(my - 8)} C${n(22 + mx * .5)} ${n(my - 9)} ${n(30 + ch)} 24 ${W} 14 V58 H${-W}Z M${n(mx - mw - 2)} ${n(my + 1)} Q${n(mx)} ${n(my + 8)} ${n(mx + mw + 2)} ${n(my + 1)} Q${n(mx)} ${n(my - 6)} ${n(mx - mw - 2)} ${n(my + 1)}Z" fill="${wh ? '#F4F0F2' : mix(L.hair, '#4C4A5C', .4)}" fill-rule="evenodd" opacity="${wh ? .34 : .2}"/>${Array.from({ length: 46 }, (_, i) => { const a = (i * 37) % 61 - 30, b = 26 + (i * 23) % 25; return Math.abs(a - mx) < mw + 2 && Math.abs(b - my - 1) < 6 ? '' : `<path d="M${n(a + ch * .7)} ${b} l${n(a * .03)} 1.9"/>`; }).join('').replace(/^/, `<g stroke="${wh ? '#fff' : mix(L.hair, INK, .4)}" stroke-width="${n(Math.max(.7, lw * .7))}" opacity="${wh ? .85 : .5}" stroke-linecap="round">`)}</g></g>`;
      if (wh) grit += `<path d="M${n(mx - mw - 3)} ${n(my - 1)} C${n(mx - mw * .6)} ${n(my - 9)} ${n(mx - 2)} ${n(my - 8.4)} ${n(mx)} ${n(my - 6.4)} C${n(mx + 2)} ${n(my - 8.4)} ${n(mx + mw * .6)} ${n(my - 9)} ${n(mx + mw + 3)} ${n(my - 1)} C${n(mx + mw * .5)} ${n(my - 4)} ${n(mx + 3)} ${n(my - 2.6)} ${n(mx)} ${n(my - 3.2)} C${n(mx - 3)} ${n(my - 2.6)} ${n(mx - mw * .5)} ${n(my - 4)} ${n(mx - mw - 3)} ${n(my - 1)}Z" fill="${L.hair}" stroke="#8E8490" stroke-width="${n(lw * .7)}"/>`;
    }
    if (E.fur) grit += `<path d="M${n(fx(-2.6))} ${n(ey - 15)} q1 3.4 -.4 6.6M${n(fx(2.8))} ${n(ey - 15.4)} q-1 3.6 .5 7" fill="none" stroke="${line}" stroke-width="${n(lw)}" stroke-linecap="round" opacity="${n(Math.min(.85, E.fur * .55))}"/>`;
    if (E.jaw) grit += `<path d="M${n(-W + 7 + ch * .6)} 25 q3.4 5 1 10M${n(W - 7 + ch * .6)} 25 q-3.4 5 -1 10M${n(mx - 4)} ${n(my + 9.5)} q4 -1.8 8 0M${n(mx - 3)} ${n(my + 12.5)} q3 1.4 6 0" fill="none" stroke="${line}" stroke-width="${n(lw * .95)}" stroke-linecap="round" opacity=".55"/>`;
    if (E.red) grit += [-1, 1].map(d => `<ellipse cx="${n(fx(d * ex))}" cy="${n(ey + eh * .9)}" rx="${n(ew * 1.25)}" ry="${n(eh * 1.05)}" fill="#D2413F" opacity="${n(.24 * E.red)}"/>`).join('') + `<ellipse cx="${n(nx)}" cy="${n(ny)}" rx="6.4" ry="4.4" fill="#D8483F" opacity="${n(.24 * E.red)}"/>`;
    if (c.dust) grit += `<g clip-path="url(#${id})" fill="#EFE9E0" opacity=".6"><path d="M${n(-W + 4)} 12 q9 -5 13 2 q-4 6 -13 5zM${n(18 + ch)} 30 q8 -4 11 1 q-5 5 -11 3zM10 -24 q9 -4 13 1 q-6 4 -13 2z"/></g>`;
    let tears = '';
    if (E.t >= 2) tears = (E.t === 3 ? [t > .05 ? -1 : 1] : [-1, 1]).map((d, i) => {
      const bx = fx(d * (ex + 1.5)), y0 = ey + eh * 1.15, y1 = my + 4 + i * 5;
      return `<path d="M${n(bx - 1)} ${n(y0)} C${n(bx + d * 2.5)} ${n(y0 + 9)} ${n(bx + d * 1)} ${n(y1 - 8)} ${n(bx - d * 1.4)} ${n(y1)}" fill="none" stroke="#CDEBFA" stroke-width="2.1" stroke-linecap="round" opacity=".55"/><path d="M${n(bx - .7)} ${n(y0 + 1)} C${n(bx + d * 2.8)} ${n(y0 + 9)} ${n(bx + d * 1.4)} ${n(y1 - 8)} ${n(bx - d)} ${n(y1 - 1)}" fill="none" stroke="#fff" stroke-width=".7" stroke-linecap="round" opacity=".85"/><g class="tear" style="--i:${i}"><path d="M${n(bx - d * 1.4)} ${n(y1 - 2.5)} q2.9 4.8 0 6.6 q-2.9 -1.8 0 -6.6z" fill="#D8F1FD" stroke="#7FB3CF" stroke-width="${n(lw * .6)}"/></g>`;
    }).join('');
    const sweat = E.sweat || c.sweat ? `<g fill="#D8F1FD" stroke="#7FB3CF" stroke-width="${n(lw * .6)}"><path d="M-27 -14 q2.8 5 0 6.6 q-2.8 -1.6 0 -6.6zM24 -20 q2.6 4.6 0 6 q-2.6 -1.4 0 -6zM31 4 q2.6 4.6 0 6 q-2.6 -1.4 0 -6z"/></g>` : '';
    const ear = d => Math.abs(t) > .3 && d * t > 0 ? '' : `<path d="M${d * (W - 2)} ${n(-1 + dy * .5)} C${d * (W + 8)} -5 ${d * (W + 8)} 13 ${d * (W - 3)} 17Z" fill="${mix(S, '#D98A78', .25)}" stroke="${line}" stroke-width="${n(lw)}"/>`;
    const glasses = c.glasses ? `<g fill="#fff" fill-opacity=".16" stroke="#5B4038" stroke-width="${n(lw * 1.5)}">${[-1, 1].map(d => `<rect x="${n(fx(d * ex) - 10.5)}" y="${n(ey - 7.5)}" width="21" height="16" rx="7"/>`).join('')}<path d="M${n(fx(-ex) + 10.5)} ${n(ey - 1)} Q${n(fx(0))} ${n(ey - 4)} ${n(fx(ex) - 10.5)} ${n(ey - 1)}" fill="none"/></g>` : '';
    const hood = c.coat ? `<path d="M-46 46 C-62 -20 -42 -72 0 -72 C42 -72 62 -20 46 46 C42 30 41 4 34 -20 C20 -40 -20 -40 -34 -20 C-41 4 -42 30 -46 46Z" fill="${c.coat}" fill-opacity=".93" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-40 -10 C-40 -44 -20 -62 2 -64" fill="none" stroke="#fff" stroke-width="${n(lw * 2)}" opacity=".5"/>` : '';
    if (c.back) {   // nhìn từ sau lưng
      const D = L.hair;
      return `<linearGradient id="${L.hg}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${light(D, .16)}"/><stop offset="1" stop-color="${dark(D, .35)}"/></linearGradient>` +
        (/pig|long|tail|bob|lowbun/.test(L.style) && L.style !== 'lowbun' && L.style !== 'tail' ? hairBack(L, 0, lw) : '') + `<path d="M-38 6 C-38 30 -20 46 0 46 C20 46 38 30 38 6Z" fill="${S}" stroke="${line}" stroke-width="${n(lw)}"/>${ear(-1)}${ear(1)}` +
        `<path d="M${-W - 2} 10 C${-W - 9} -24 -36 -60 0 -60 C36 -60 ${W + 9} -24 ${W + 2} 10 C${W - 3} 32 18 ${L.f ? 44 : 36} 0 ${L.f ? 44 : 36} C-18 ${L.f ? 44 : 36} ${-W + 3} 32 ${-W - 2} 10Z" fill="url(#${L.hg})" stroke="${INK}" stroke-width="${n(lw)}"/>` +
        strands([-30, -20, -10, 0, 10, 20, 30].map(x => `M0 -52 Q${n(x * 1.35)} -30 ${x} 30`), light(D, .4), lw * .9, .32) + helmet(c, 0, lw) + (L.style === 'lowbun' ? `<circle cx="0" cy="26" r="17" fill="${D}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-10 24 q10 -12 20 2 q-8 12 -18 4" fill="none" stroke="${light(D, .35)}" stroke-width="${n(lw)}"/>` : L.style === 'tail' ? `<path d="M-9 26 C-16 60 -10 92 0 108 C12 92 16 60 9 26Z" fill="${D}" stroke="${INK}" stroke-width="${n(lw)}"/><rect x="-10" y="22" width="20" height="8" rx="4" fill="#E8776F"/>` : '') + hood;
    }
    return `<linearGradient id="${L.hg}" x1="${lx < 0 ? 0 : 1}" y1="0" x2="${lx < 0 ? 1 : 0}" y2="1"><stop offset="0" stop-color="${light(L.hair, .2)}"/><stop offset=".45" stop-color="${L.hair}"/><stop offset="1" stop-color="${dark(L.hair, .4)}"/></linearGradient>
      <linearGradient id="${id}g" x1="${lx < 0 ? 0 : 1}" y1=".1" x2="${lx < 0 ? 1 : 0}" y2=".9"><stop offset="0" stop-color="${light(S, .45)}"/><stop offset=".5" stop-color="${S}"/><stop offset="1" stop-color="${mix(S, '#C4746A', .42)}"/></linearGradient>
      ${c._nb ? (L.style === 'tail' ? hairBack(L, t, lw, 'front') : '') : hairBack(L, t, lw)}${ear(-1)}${ear(1)}<clipPath id="${id}"><path d="${face}"/></clipPath><path d="${face}" fill="url(#${id}g)" stroke="${line}" stroke-width="${n(lw * 1.1)}"/>
      <g clip-path="url(#${id})"><path d="M${-lx * W * 1.2} -50 C${-lx * W * .55} -10 ${n(-lx * W * .75 + ch)} 20 ${n(-lx * 4 + ch)} 56 H${-lx * W * 1.3}Z" fill="${sh}" opacity=".13"/><g transform="translate(0 3)" opacity=".13"><path d="M${-W - 4} 20 C-46 -22 -36 -60 0 -60 C36 -60 46 -22 ${W + 4} 20 C${W - 2} 0 ${W - 4} -10 ${W - 9} -17 C20 -27 -20 -27 ${-W + 9} -15 C${-W + 4} -8 ${-W + 2} 0 ${-W - 4} 20Z" fill="${sh}"/></g>
        <radialGradient id="${id}k"><stop offset="0" stop-color="#F0645F"/><stop offset="1" stop-color="#F0736F" stop-opacity="0"/></radialGradient>${[-1, 1].map(d => `<ellipse cx="${n(fx(d * (ex + 5)))}" cy="${n(ey + 13 - k * 1)}" rx="${13 + k * 2}" ry="${9 + k * 1.5}" fill="url(#${id}k)" opacity="${n(.2 + (E.bl || 0) * .36 + k * .12)}"/>`).join('')}</g>
      ${brow(-1)}${brow(1)}<g class="eyes">${eye(fx(-ex), ey, ew, eh, E, -1, t, L, lw)}${eye(fx(ex), ey, ew, eh, E, 1, t, L, lw)}</g>${nose}${wr}${grit}${E.quiver ? mouth.replace('class="mouth"', 'class="mouth quiver"') : mouth}${tears}${sweat}${glasses}${hairFront(L, t, lw)}${hood}${helmet(c, t, lw)}`;
  }

  /* ---------- Tay: hai đốt, tự gập khuỷu ---------- */
  function ik(sx, sy, tx, ty, a, b, bend) {
    let dx = tx - sx, dy = ty - sy, d = Math.hypot(dx, dy) || .01;
    const m = (a + b) * .995; if (d > m) { tx = sx + dx / d * m; ty = sy + dy / d * m; dx = tx - sx; dy = ty - sy; d = m; }
    const q = clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1), g = Math.atan2(dy, dx) + bend * Math.acos(q);
    return { ex: sx + Math.cos(g) * a, ey: sy + Math.sin(g) * a, tx, ty };
  }
  function limb(p, w, fill, st, lw) {
    const [A, B, C] = p, u = (P, Q) => { const l = Math.hypot(Q[0] - P[0], Q[1] - P[1]) || 1; return [-(Q[1] - P[1]) / l, (Q[0] - P[0]) / l]; };
    const n1 = u(A, B), n2 = u(B, C), m0 = [(n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2], ml = Math.hypot(...m0) || 1, m = [m0[0] / ml, m0[1] / ml];
    const P = (q, v, s) => `${n(q[0] + v[0] * s)} ${n(q[1] + v[1] * s)}`;
    return `<path d="M${P(A, n1, w[0])} L${P([(A[0] + B[0] * 2) / 3, (A[1] + B[1] * 2) / 3], n1, w[1] * 1.04)} Q${P(B, m, w[1] * 1.08)} ${P([(C[0] + B[0] * 2) / 3, (C[1] + B[1] * 2) / 3], n2, w[1] * .98)} L${P(C, n2, w[2])} L${P(C, n2, -w[2])} L${P([(C[0] + B[0] * 2) / 3, (C[1] + B[1] * 2) / 3], n2, -w[1] * .98)} Q${P(B, m, -w[1] * 1.08)} ${P([(A[0] + B[0] * 2) / 3, (A[1] + B[1] * 2) / 3], n1, -w[1] * 1.04)} L${P(A, n1, -w[0])}Z" fill="${fill}" stroke="${st}" stroke-width="${n(lw)}" stroke-linejoin="round"/>`;
  }
  /* bàn tay: gốc cổ tay, chỉ về +x, dài ~16 đơn vị */
  function hand(x, y, ang, sc, skin, lw, kind, flip, w = 0) {
    const ln = dark(skin, .55), l = lw / sc;
    const F = kind === 'curl' ? [[6.5, -3.2, 9, -2.6], [7, -1, 9.8, -.5], [6.8, 1.1, 9.4, 1.5], [6, 3, 8.2, 3.2]] : kind === 'open' ? [[7, -3, 13.8, -4.5], [7.6, -1, 15.4, -1.4], [7.4, 1.1, 14.8, 1.8], [6.6, 3, 12.2, 4.4]] : [[7, -2.9, 13.6, -2.6], [7.6, -1, 15, -.4], [7.4, 1, 14.2, 1.7], [6.6, 2.8, 11.8, 3.6]];
    const T = kind === 'curl' ? [2.5, -3.2, 7.5, -4.6] : kind === 'open' ? [2, -3, 7.8, -7.6] : [2.2, -3, 8.6, -5.6];
    const cap = (q, ww) => `M${q[0]} ${q[1]} L${q[2]} ${q[3]}`;
    const fw = 2.5;
    return `<g transform="translate(${n(x)} ${n(y)}) rotate(${n(ang)}) scale(${n(sc)} ${n(flip ? -sc : sc)})" stroke-linecap="round" fill="none"><g stroke="${ln}"><path d="${cap(T)}" stroke-width="${n(2.9 + l * 2)}"/>${F.map(f => `<path d="${cap(f)}" stroke-width="${n(fw + l * 2)}"/>`).join('')}<path d="M0 0 L6 0" stroke-width="${n(7.6 + l * 2)}"/></g><g stroke="${skin}"><path d="${cap(T)}" stroke-width="2.9"/><path d="M0 0 L6 0" stroke-width="7.6"/><path d="M-1 0 L3 0" stroke-width="5"/></g>${F.map(f => `<path d="${cap(f)}" stroke="${ln}" stroke-width="${n(fw + l * 1.1)}"/><path d="${cap([f[0] - 1.6, f[1], f[2], f[3]])}" stroke="${skin}" stroke-width="${fw}"/>`).join('')}
      <path d="M2 2.4 Q5 3.6 7 2.6" stroke="#B5605E" stroke-width="1.6" opacity=".2"/>${w > .25 ? `<path d="M1 -1.6 L6 -2M1.4 .4 L6.4 .6M1 2 L5.6 2.6M7.6 -3.6 l0 1.4M8.4 -1.6 l0 1.4" stroke="${ln}" stroke-width="${n(l * .8)}" opacity="${n(w * .7)}"/>` : ''}</g>`;
  }
  /* tư thế: đích hai bàn tay, tính theo chiều cao h, gốc ở vai: [x, y, góc, kiểu, khuỷu] */
  const POSE = {
    down:   { l: [-.118, .325, 93], r: [.118, .325, 87] },
    heavy:  { l: [-.146, .358, 92, 'curl'], r: [.146, .358, 88, 'curl'] },
    strum:  { l: [-.2, .085, -150, 'curl', 1], r: [.05, .235, 195, 'curl', -1], front: 1 },
    brow:   { l: [-.146, .358, 92, 'curl'], r: [.028, -.075, -118, , 0, [.17, .16]] },
    neck:   { l: [-.146, .358, 92, 'curl'], r: [.06, .0, -150, , 0, [.2, .06]] },
    bcheek: { l: [-.146, .358, 92, 'curl'], r: [.084, .03, -98, , 0, [.175, .2]] },
    belly:  { l: [-.035, .285, 12, , 1], r: [.05, .20, 168, , -1], front: 1 },
    heart:  { l: [-.118, .325, 93], r: [.02, .10, 195] },
    hearts: { l: [-.02, .115, -25], r: [.03, .10, 200] },
    cheek:  { l: [-.118, .325, 93], r: [.066, .004, -102, , 0, [.135, .18]] },
    cheeks: { l: [-.066, .004, -78, , 0, [-.135, .18]], r: [.066, .004, -102, , 0, [.135, .18]] },
    cover:  { l: [-.045, .05, -52, , 0, [-.125, .2]], r: [.05, .042, -126, , 0, [.13, .2]] },
    wave:   { l: [-.118, .325, 93], r: [.2, -.1, -80, 'open', 1] },
    reach:  { l: [-.118, .325, 93], r: [.29, .13, 8, 'open'] },
    offer:  { l: [-.02, .17, 20], r: [.2, .15, 0, 'open'] },
    hold:   { l: [-.055, .18, 10, 'curl'], r: [.055, .18, 170, 'curl'], front: 1 },
    fold:   { l: [.075, .165, 10, 'curl'], r: [-.06, .15, 172, 'curl'] },
    phone:  { l: [-.118, .325, 93], r: [.082, -.03, -98, 'curl', 0, [.15, .165]] },
    text:   { l: [-.03, .13, -35, 'curl'], r: [.035, .13, 215, 'curl'], front: 1 },
    cradle: { l: [.1, .215, -14, , 1], r: [-.012, .262, 184, , -1], front: 1 },
    hug:    { l: [.05, .2, 20, 'open', 1], r: [-.05, .155, 165, 'open', -1], front: 1 },
    hip:    { l: [-.1, .24, 60, 'curl', 1], r: [.1, .24, 120, 'curl', -1] },
    lap:    { l: [-.02, .31, 25], r: [.03, .30, 160], front: 1 },
    bed:    { l: [-.02, .2, 15], r: [.04, .19, 170], front: 1 },
  };

  const mirror = p => { const m = q => [-q[0], q[1], 180 - q[2], q[3], q[4] ? -q[4] : 0]; return { ...p, l: m(p.r), r: m(p.l) }; };

  /* em bé quấn khăn, dài ~ 46 cm, đầu bên trái */
  function bundle(c, lw) {
    const L = look({ who: c.who || 'bin', age: .2 }), wrap = c.wrap || '#DCE8F2', hs = .165;
    return `<g><path d="M-18 -3 C-19 -15 -4 -17 8 -14 C22 -12 31 -5 31 2 C31 10 18 13 4 12 C-9 12 -17 8 -18 -3Z" fill="${wrap}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-6 -15 C2 -6 2 4 -6 12M4 -14 C14 -6 22 2 30 3M0 4 C10 6 20 6 28 5M10 -13 C10 -4 6 6 0 12" fill="none" stroke="${dark(wrap, .3)}" stroke-width="${n(lw * .8)}" opacity=".55"/><path d="M2 12 C16 13 31 10 31 2 C24 8 12 9 -4 8Z" fill="#5B3B66" opacity=".16"/>
      <path d="M-30 -3 C-31 -17 -10 -18 -8 -4 C-7 8 -14 12 -20 10 C-27 9 -30 4 -30 -3Z" fill="${light(wrap, .3)}" stroke="${INK}" stroke-width="${n(lw)}"/><g transform="translate(-18.5 -2.5) rotate(${c.brot == null ? -24 : c.brot}) scale(${hs})">${head({ expr: c.bexpr || 'sleep', turn: .25, lx: -1 }, L, lw / hs)}</g></g>`;
  }

  function cloth(c, L, d, g, lw) {    // thân áo + chi tiết
    const C = L.top, K = dark(C, .38), { sy, sw, ww, hw, hip, hem, h } = d;
    const path = `M${n(-sw * .34)} ${n(sy - 1.6)} C${n(-sw * .7)} ${n(sy - .4)} ${n(-sw)} ${n(sy + .6)} ${n(-sw - .4)} ${n(sy + 6)} C${n(-sw * .98)} ${n(sy + h * .13)} ${n(-ww - .6)} ${n(sy + h * .17)} ${n(-ww)} ${n(sy + h * .23)} C${n(-ww - .4)} ${n(hip - h * .05)} ${n(-hw - .6)} ${n(hip)} ${n(-hw - .8)} ${n(hem)} Q0 ${n(hem + 2.6)} ${n(hw + .8)} ${n(hem)} C${n(hw + .6)} ${n(hip)} ${n(ww + .4)} ${n(hip - h * .05)} ${n(ww)} ${n(sy + h * .23)} C${n(ww + .6)} ${n(sy + h * .17)} ${n(sw * .98)} ${n(sy + h * .13)} ${n(sw + .4)} ${n(sy + 6)} C${n(sw)} ${n(sy + .6)} ${n(sw * .7)} ${n(sy - .4)} ${n(sw * .34)} ${n(sy - 1.6)} Q0 ${n(sy + 4)} ${n(-sw * .34)} ${n(sy - 1.6)}Z`;
    const id = 'c' + (++uid), lx = c.lx || -1;
    let o = `<clipPath id="${id}"><path d="${path}"/></clipPath><path d="${path}" fill="url(#${g})" stroke="${INK}" stroke-width="${n(lw * 1.1)}"/><g clip-path="url(#${id})">`;
    if (L.cloth === 'bo' && !c.back) { // đồ bộ hoa nhí
      const pt = []; for (let r = 0; r < 9; r++) for (let q = -3; q <= 3; q++) pt.push([q * 6.4 + (r % 2 ? 3.2 : 0), sy + 4 + r * 8.2]);
      o += `<g opacity=".75">${pt.map(([x, y]) => `<circle cx="${n(x)}" cy="${n(y)}" r="1.25" fill="${light(C, .65)}"/><circle cx="${n(x + 1.5)}" cy="${n(y + .9)}" r=".8" fill="${dark(C, .18)}"/><circle cx="${n(x)}" cy="${n(y)}" r=".45" fill="#F5C95F"/>`).join('')}</g>`;
    }
    // nếp vải + bóng đổ
    o += `<path d="M${n(-lx * sw * 1.3)} ${n(sy - 4)} C${n(-lx * sw * .35)} ${n(sy + h * .1)} ${n(-lx * ww * .45)} ${n(sy + h * .24)} ${n(-lx * hw * .5)} ${n(hem + 5)} H${n(-lx * sw * 1.5)}Z" fill="#45204A" opacity=".17"/>
      <g fill="none" stroke="${K}" stroke-width="${n(lw * .85)}" stroke-linecap="round" opacity=".55"><path d="M${n(-sw * .78)} ${n(sy + h * .115)} Q${n(-sw * .45)} ${n(sy + h * .13)} ${n(-sw * .3)} ${n(sy + h * .1)}M${n(sw * .8)} ${n(sy + h * .11)} Q${n(sw * .5)} ${n(sy + h * .135)} ${n(sw * .28)} ${n(sy + h * .12)}M${n(-ww)} ${n(sy + h * .22)} Q${n(-ww * .5)} ${n(sy + h * .245)} ${n(-ww * .1)} ${n(sy + h * .235)}M${n(ww)} ${n(sy + h * .24)} Q${n(ww * .5)} ${n(sy + h * .27)} ${n(ww * .2)} ${n(sy + h * .255)}M${n(-hw * .6)} ${n(hem)} Q${n(-hw * .55)} ${n(hem - h * .05)} ${n(-hw * .35)} ${n(hem - h * .08)}M${n(hw * .5)} ${n(hem)} Q${n(hw * .55)} ${n(hem - h * .04)} ${n(hw * .4)} ${n(hem - h * .07)}"/></g></g>`;
    if (L.cloth === 'work') {   // áo thợ: vá, bụi xi măng, mồ hôi
      o = o.replace(/<\/g>$/, '') + `<g fill="#F1ECE2" opacity=".42"><path d="M${n(-sw * .7)} ${n(sy + h * .06)} q8 -5 13 1 q-3 7 -12 5zM${n(sw * .1)} ${n(sy + h * .2)} q9 -4 14 2 q-5 6 -13 4zM${n(-sw * .5)} ${n(sy + h * .29)} q10 -4 12 3 q-6 4 -12 2z"/></g><path d="M${n(-sw * .42)} ${n(sy)} Q0 ${n(sy + h * .17)} ${n(sw * .42)} ${n(sy)}Z" fill="${dark(C, .4)}" opacity=".3"/></g>`;
    }
    if (L.cloth === 'tank') o += `<g clip-path="url(#${id})"><path d="M${n(-sw * 1.3)} ${n(sy - 8)} H${n(sw * 1.3)} V${n(hem + 8)} H${n(-sw * 1.3)}Z" fill="url(#${g}s)"/><path d="M${n(-sw * .5)} ${n(sy + h * .07)} Q${n(-sw * .2)} ${n(sy + h * .095)} 0 ${n(sy + h * .075)} Q${n(sw * .2)} ${n(sy + h * .095)} ${n(sw * .5)} ${n(sy + h * .07)}" fill="none" stroke="${dark(L.skin, .5)}" stroke-width="${n(lw)}" opacity=".5"/><path d="M${n(-sw * .62)} ${n(sy - 4)} C${n(-sw * .6)} ${n(sy + h * .06)} ${n(-sw * .66)} ${n(sy + h * .1)} ${n(-sw * 1.1)} ${n(sy + h * .14)} V${n(hem + 5)} H${n(sw * 1.1)} V${n(sy + h * .14)} C${n(sw * .66)} ${n(sy + h * .1)} ${n(sw * .6)} ${n(sy + h * .06)} ${n(sw * .62)} ${n(sy - 4)} L${n(sw * .4)} ${n(sy - 4)} Q${n(sw * .3)} ${n(sy + h * .085)} 0 ${n(sy + h * .09)} Q${n(-sw * .3)} ${n(sy + h * .085)} ${n(-sw * .4)} ${n(sy - 4)}Z" fill="#F3EEE6" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-sw * .5)} ${n(sy + h * .16)} q6 10 3 24M${n(sw * .45)} ${n(sy + h * .17)} q-5 10 -2 22M${n(-sw * .1)} ${n(sy + h * .2)} q3 8 1 18" fill="none" stroke="#B9AFA8" stroke-width="${n(lw)}" opacity=".7"/></g><path d="${path}" fill="none" stroke="${INK}" stroke-width="${n(lw)}"/>`;
    if (c.back) return o;
    const nk = sw * .34;
    if (L.cloth === 'work') o += `<path d="M${n(-nk)} ${n(sy - 2)} L0 ${n(sy + h * .075)} L${n(nk)} ${n(sy - 2)} Q0 ${n(sy + 4)} ${n(-nk)} ${n(sy - 2)}Z" fill="${mix(L.skin, '#C4746A', .12)}" stroke="${dark(C, .4)}" stroke-width="${n(lw)}"/><path d="M0 ${n(sy + h * .075)} V${n(hem + 1.5)}" stroke="${K}" stroke-width="${n(lw * .8)}"/><path d="M${n(-nk)} ${n(sy - 2.6)} L${n(-nk - 3.4)} ${n(sy + 4)} L${n(-nk * .3)} ${n(sy + h * .055)}ZM${n(nk)} ${n(sy - 2.6)} L${n(nk + 3.4)} ${n(sy + 4)} L${n(nk * .3)} ${n(sy + h * .055)}Z" fill="${light(C, .22)}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(sw * .24)} ${n(sy + h * .11)} h${n(sw * .42)} v${n(h * .05)} q${n(-sw * .2)} 3 ${n(-sw * .42)} 0z" fill="none" stroke="${K}" stroke-width="${n(lw)}"/>`;
    if (L.cloth === 'jacket') o += `<path d="M${n(-nk)} ${n(sy - 2)} Q0 ${n(sy + 7)} ${n(nk)} ${n(sy - 2)} L${n(nk * .9)} ${n(hem + 1)} H${n(-nk * .7)}Z" fill="#FBF7F0" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-nk)} ${n(sy - 3)} L${n(-nk - 7)} ${n(sy + 5)} L${n(-nk - 1)} ${n(sy + 12)} L${n(-nk * .4)} ${n(sy + h * .13)}ZM${n(nk)} ${n(sy - 3)} L${n(nk + 7)} ${n(sy + 5)} L${n(nk + 1)} ${n(sy + 12)} L${n(nk * .5)} ${n(sy + h * .13)}Z" fill="${light(C, .14)}" stroke="${INK}" stroke-width="${n(lw)}" stroke-linejoin="round"/><path d="M${n(-nk * .6)} ${n(sy + h * .12)} L${n(-nk * .7)} ${n(hem)}M${n(nk * .7)} ${n(sy + h * .12)} L${n(nk * .9)} ${n(hem)}" stroke="#D8C9A8" stroke-width="${n(lw * 1.6)}" stroke-dasharray="1.2 1"/><path d="M${n(-sw * .86)} ${n(sy + 7)} Q${n(-sw * .7)} ${n(sy + h * .12)} ${n(-sw * .8)} ${n(sy + h * .2)}" fill="none" stroke="#fff" stroke-width="${n(lw * 2)}" opacity=".28"/>`;
    if (c.towel) o += `<path d="M${n(-sw * .5)} ${n(sy - 2)} Q0 ${n(sy + 9)} ${n(sw * .5)} ${n(sy - 2)} L${n(sw * .56)} ${n(sy + h * .16)} H${n(sw * .24)} L${n(sw * .22)} ${n(sy + 7)} Q0 ${n(sy + 13)} ${n(-sw * .24)} ${n(sy + 7)} L${n(-sw * .26)} ${n(sy + h * .13)} H${n(-sw * .58)}Z" fill="#E9DFCF" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(sw * .26)} ${n(sy + h * .14)} h${n(sw * .3)}M${n(-sw * .56)} ${n(sy + h * .11)} h${n(sw * .3)}" stroke="#B4534A" stroke-width="${n(lw * 1.4)}"/>`;
    if (L.cloth === 'shirt' || L.cloth === 'school') o += `<path d="M0 ${n(sy + 2.6)} V${n(hem + 1.5)}" stroke="${K}" stroke-width="${n(lw * .8)}" opacity=".7"/>${[.07, .13, .19, .25].map(q => `<circle cx="0" cy="${n(sy + h * q)}" r=".7" fill="#fff" stroke="${K}" stroke-width="${n(lw * .5)}"/>`).join('')}<path d="M${n(-nk)} ${n(sy - 2.4)} L${n(-nk - 2.4)} ${n(sy + 2.4)} L${n(-nk * .35)} ${n(sy + 6)} L0 ${n(sy + 2.4)}ZM${n(nk)} ${n(sy - 2.4)} L${n(nk + 2.4)} ${n(sy + 2.4)} L${n(nk * .35)} ${n(sy + 6)} L0 ${n(sy + 2.4)}Z" fill="${light(C, .45)}" stroke="${INK}" stroke-width="${n(lw * .9)}" stroke-linejoin="round"/>`;
    if (L.cloth === 'school') o += `<path d="M${n(-nk)} ${n(sy + 1)} L0 ${n(sy + 6)} L${n(nk)} ${n(sy + 1)} L1.6 ${n(sy + 8)} L4 ${n(sy + 17)} L0 ${n(sy + 14)} L-4 ${n(sy + 17)} L-1.6 ${n(sy + 8)}Z" fill="#D63A3F" stroke="${INK}" stroke-width="${n(lw * .8)}" stroke-linejoin="round"/>`;
    if (L.cloth === 'bo') o += `<path d="M${n(-nk)} ${n(sy - 1.6)} Q0 ${n(sy + 5.4)} ${n(nk)} ${n(sy - 1.6)}" fill="none" stroke="${light(C, .55)}" stroke-width="1.5"/><path d="M0 ${n(sy + 3)} V${n(hem + 1.5)}" stroke="${K}" stroke-width="${n(lw * .8)}" opacity=".6"/>${[.06, .12, .18, .24].map(q => `<circle cx="0" cy="${n(sy + h * q)}" r=".8" fill="#FFF6E8" stroke="${K}" stroke-width="${n(lw * .5)}"/>`).join('')}`;
    if (L.cloth === 'tee') o += `<path d="M${n(-nk)} ${n(sy - 1.6)} Q0 ${n(sy + 5.2)} ${n(nk)} ${n(sy - 1.6)}" fill="none" stroke="${dark(C, .2)}" stroke-width="1.5"/>`;
    if (L.cloth === 'scrub' || L.cloth === 'gown') o += `<path d="M${n(-nk)} ${n(sy - 1.8)} L0 ${n(sy + 8)} L${n(nk)} ${n(sy - 1.8)}" fill="${L.skin}" stroke="${dark(C, .3)}" stroke-width="1.2" stroke-linejoin="round"/>`;
    if (L.cloth === 'suit') o += `<path d="M${n(-nk)} ${n(sy - 2)} L0 ${n(sy + h * .15)} L${n(nk)} ${n(sy - 2)} L0 ${n(sy + 2)}Z" fill="#fff" stroke="${INK}" stroke-width="${n(lw * .8)}"/><path d="M-1.8 ${n(sy + 2)} H1.8 L2.6 ${n(sy + h * .11)} L0 ${n(sy + h * .135)} L-2.6 ${n(sy + h * .11)}Z" fill="#B4434E" stroke="${INK}" stroke-width="${n(lw * .7)}"/><path d="M${n(-nk - 1)} ${n(sy - 2)} L${n(-nk - 5)} ${n(sy + 8)} L${n(-nk - 1)} ${n(sy + 9)} L0 ${n(sy + h * .155)}M${n(nk + 1)} ${n(sy - 2)} L${n(nk + 5)} ${n(sy + 8)} L${n(nk + 1)} ${n(sy + 9)} L0 ${n(sy + h * .155)} V${n(hem)}" fill="none" stroke="${light(C, .28)}" stroke-width="${n(lw)}"/>`;
    if (L.cloth === 'aodai') o += `<path d="M${n(-nk)} ${n(sy - 5)} Q0 ${n(sy - 1)} ${n(nk)} ${n(sy - 5)} L${n(nk)} ${n(sy + 1)} Q0 ${n(sy + 5)} ${n(-nk)} ${n(sy + 1)}Z" fill="${C}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M0 ${n(sy + 3)} Q${n(sw * .5)} ${n(sy + 8)} ${n(sw * .85)} ${n(sy + h * .1)}" fill="none" stroke="${K}" stroke-width="${n(lw)}"/><g fill="#F6D77A" opacity=".95">${[[-7, .14], [-3, .2], [-9, .24], [5, .23], [1, .28]].map(([x, q]) => `<g transform="translate(${x} ${n(sy + h * q)})">${[0, 72, 144, 216, 288].map(a => `<circle cx="${n(Math.cos(a / 57.3) * 1.7)}" cy="${n(Math.sin(a / 57.3) * 1.7)}" r="1.25"/>`).join('')}<circle r=".9" fill="#C6533F"/></g>`).join('')}</g>`;
    if (L.scarf && !c.noscarf) o += `<path d="M${n(-sw * .55)} ${n(sy - .5)} Q0 ${n(sy + 8)} ${n(sw * .55)} ${n(sy - .5)} L${n(sw * .5)} ${n(sy + 4)} Q2 ${n(sy + 12)} ${n(-sw * .5)} ${n(sy + 4)}Z" fill="#F7F2EA" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-sw * .48)} ${n(sy + 4)} L${n(-sw * .55)} ${n(sy + h * .2)} H${n(-sw * .2)} L${n(-sw * .15)} ${n(sy + 8)}Z" fill="#F7F2EA" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-sw * .4)} ${n(sy + 2)} l1 5M${n(-sw * .2)} ${n(sy + 5)} l.6 5M${n(sw * .05)} ${n(sy + 5.4)} l0 5M${n(sw * .28)} ${n(sy + 3)} l-.8 5M${n(-sw * .53)} ${n(sy + h * .1)} h${n(sw * .34)}M${n(-sw * .54)} ${n(sy + h * .14)} h${n(sw * .34)}M${n(-sw * .55)} ${n(sy + h * .18)} h${n(sw * .34)}M${n(-sw * .38)} ${n(sy + 8)} L${n(-sw * .4)} ${n(sy + h * .2)}" fill="none" stroke="#3A2E3C" stroke-width="${n(lw * .8)}" opacity=".75"/>`;
    if (c.apron) o += `<path d="M${n(-sw * .5)} ${n(sy + h * .07)} H${n(sw * .5)} L${n(ww * .98)} ${n(sy + h * .2)} L${n(hw)} ${n(hem + 5)} Q0 ${n(hem + 8)} ${n(-hw)} ${n(hem + 5)} L${n(-ww * .98)} ${n(sy + h * .2)}Z" fill="#F4EBDD" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(-sw * .5)} ${n(sy + h * .07)} L${n(-nk)} ${n(sy - 1)}M${n(sw * .5)} ${n(sy + h * .07)} L${n(nk)} ${n(sy - 1)}" stroke="#F4EBDD" stroke-width="1.8"/><path d="M${n(-hw * .5)} ${n(hip)} H${n(hw * .5)} V${n(hip + 8)} Q0 ${n(hip + 11)} ${n(-hw * .5)} ${n(hip + 8)}Z" fill="none" stroke="#C4AC8D" stroke-width="${n(lw)}"/>`;
    return o;
  }

  /* ---------- Cả người. Trả về [thân, tay trước] ---------- */
  function figure(c, s) {
    const L = look(c), lw = 1.15 / s, h = L.h, hh = L.hh, k = L.k, big = L.man ? 1 : 0, bw = big ? 1.25 - Math.max(0, L.age - 56) * .008 : 1, pose = big && c.pose === 'cheek' ? POSE.bcheek : /offer|reach/.test(c.pose || '') && c.turn < 0 ? mirror(POSE[c.pose]) : POSE[c.pose] || (big ? POSE.heavy : POSE.down);
    if (L.age < 1.6 && !c.walk) return [`<g transform="translate(0 -14)">${bundle(c, lw)}</g>`, ''];
    const chin = -h + hh, sy = chin + h * (.022 - k * .006), sw = h * (L.f ? .108 : .126) * (1 - k * .02) * (L.f || k > 0 ? 1 : 1.02) * bw;
    const d = { h, sy, sw, ww: h * (L.f ? .083 : .1) * (big ? 1.14 : 1) + k * 2 + L.w * 2.2, hw: h * (L.f ? .102 : .1) * (big ? 1.06 : 1) + L.w * 1.6, hip: -h * .5, hem: -h * (L.cloth === 'aodai' ? .16 : c.out === 0 ? .5 : .435) };
    const g = 'b' + (++uid), lx = c.lx || -1, S = L.skin, st = dark(S, .55), seat = c.sit ? 'sit' : c.kneel ? 'kneel' : c.chair ? 'chair' : '';
    const ride = seat === 'sit' && +c.up > 100, bc = L.bottom, shoe = c.bare ? S : '#7A4E42';
    let o = `<linearGradient id="${g}" gradientUnits="userSpaceOnUse" x1="${n(lx * sw * 1.5)}" y1="${n(sy)}" x2="${n(-lx * sw * 1.4)}" y2="${n(-h * .45)}"><stop offset="0" stop-color="${light(L.top, .34)}"/><stop offset=".5" stop-color="${L.top}"/><stop offset="1" stop-color="${dark(L.top, .26)}"/></linearGradient><linearGradient id="${g}s" gradientUnits="userSpaceOnUse" x1="${n(lx * sw * 1.5)}" y1="${n(sy)}" x2="${n(-lx * sw * 1.4)}" y2="${n(-h * .5)}"><stop offset="0" stop-color="${light(S, .35)}"/><stop offset=".5" stop-color="${S}"/><stop offset="1" stop-color="${mix(S, '#A45A4E', .5)}"/></linearGradient><linearGradient id="${g}p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${light(bc, .14)}"/><stop offset="1" stop-color="${dark(bc, .32)}"/></linearGradient>`;
    const pf = `fill="url(#${g}p)" stroke="${INK}" stroke-width="${n(lw * 1.1)}" stroke-linejoin="round"`;
    if (ride) o += '';   // ngồi trên vai: chân do người kiệu vẽ
    else if (seat === 'sit') {
      const y = -h * .44, w = h * .25;
      o += `<ellipse cx="0" cy="${n(y + 1)}" rx="${n(w * 1.25)}" ry="4" fill="#20101E" opacity=".22"/><path d="M${n(-d.hw * .9)} ${n(-h * .56)} C${n(-w * .7)} ${n(-h * .575)} ${n(-w * 1.5)} ${n(y - 15)} ${n(-w * 1.34)} ${n(y - 5)} C${n(-w * 1.22)} ${n(y + 1.5)} ${n(-w * .5)} ${n(y + 1.6)} 0 ${n(y + 1.2)} C${n(w * .5)} ${n(y + 1.6)} ${n(w * 1.22)} ${n(y + 1.5)} ${n(w * 1.34)} ${n(y - 5)} C${n(w * 1.5)} ${n(y - 15)} ${n(w * .7)} ${n(-h * .575)} ${n(d.hw * .9)} ${n(-h * .56)}Z" ${pf}/><path d="M${n(-w * 1.12)} ${n(y - 4)} C${n(-w * .6)} ${n(y - 9)} ${n(w * .1)} ${n(y - 7)} ${n(w * .6)} ${n(y - 1)}M${n(w * 1.12)} ${n(y - 5)} C${n(w * .7)} ${n(y - 10)} ${n(w * .3)} ${n(y - 10)} ${n(w * .02)} ${n(y - 7)}M${n(-w * .8)} ${n(y - 13)} q${n(w * .2)} -2 ${n(w * .36)} 1M${n(w * .8)} ${n(y - 13)} q${n(-w * .2)} -2 ${n(-w * .36)} 1" fill="none" stroke="${dark(bc, .62)}" stroke-width="${n(lw)}" opacity=".7"/>`;
      d.hem = Math.min(d.hem, -h * .47);
    } else if (seat === 'kneel') {
      const y = -h * .25;
      o += `<ellipse cx="0" cy="${n(y)}" rx="${n(h * .17)}" ry="3.4" fill="#20101E" opacity=".24"/><path d="M${n(-d.hw)} ${n(-h * .5)} C${n(-h * .135)} ${n(-h * .4)} ${n(-h * .13)} ${n(y - 3)} ${n(-h * .105)} ${n(y)} H${n(h * .105)} C${n(h * .13)} ${n(y - 3)} ${n(h * .135)} ${n(-h * .4)} ${n(d.hw)} ${n(-h * .5)}Z" ${pf}/><path d="M0 ${n(-h * .42)} V${n(y)}" stroke="${dark(bc, .6)}" stroke-width="${n(lw)}" opacity=".6"/>`;
    } else if (seat === 'chair') {
      const y = -h * .18, wd = 'fill="#A9744C"', ws = `stroke="${INK}" stroke-width="${n(lw)}"`;
      o += `<path d="M-22 ${n(y)} V${n(-h * .5)} M22 ${n(y)} V${n(-h * .5)}" stroke="${INK}" stroke-width="${n(4.4 + lw * 2)}"/><path d="M-22 ${n(y)} V${n(-h * .5)} M22 ${n(y)} V${n(-h * .5)}" stroke="#8B5A3C" stroke-width="4.4"/><path d="M-25 ${n(-h * .5)} V${n(-h * .82)} Q0 ${n(-h * .87)} 25 ${n(-h * .82)} V${n(-h * .5)}Z" ${wd} ${ws}/><path d="M-19 ${n(-h * .5)} V${n(-h * .79)}M19 ${n(-h * .5)} V${n(-h * .79)}" stroke="#7B4A30" stroke-width="1.4"/><rect x="-27" y="${n(-h * .5)}" width="54" height="5" rx="2" ${wd} ${ws}/><path d="M${n(-d.hw)} ${n(-h * .5)} C${n(-h * .15)} ${n(-h * .46)} ${n(-h * .13)} ${n(-h * .4)} ${n(-h * .1)} ${n(y)} H${n(-h * .025)} L${n(-h * .012)} ${n(-h * .38)} H${n(h * .012)} L${n(h * .025)} ${n(y)} H${n(h * .1)} C${n(h * .13)} ${n(-h * .4)} ${n(h * .15)} ${n(-h * .46)} ${n(d.hw)} ${n(-h * .5)}Z" ${pf}/>${[-1, 1].map(q => `<ellipse cx="${n(q * h * .065)}" cy="${n(y + 1.5)}" rx="5.4" ry="3" fill="${shoe}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(q * h * .11)} ${n(-h * .42)} Q${n(q * h * .07)} ${n(-h * .455)} ${n(q * h * .02)} ${n(-h * .42)}" fill="none" stroke="${dark(bc, .6)}" stroke-width="${n(lw)}" opacity=".6"/>`).join('')}`;
    } else {
      const short = k > .25 && !c.longp, kn = -h * (short ? .27 : .02);
      o += `<ellipse cx="0" cy="0" rx="${n(h * .13)}" ry="3" fill="#20101E" opacity=".25"/>` + [-1, 1].map(q => (short ? `<path d="M${n(q * h * .028)} ${n(kn - 3)} L${n(q * h * .032)} -2 H${n(q * h * .068)} L${n(q * h * .08)} ${n(kn - 3)}Z" fill="${S}" stroke="${st}" stroke-width="${n(lw)}"/>` : '') + `<path d="M${n(q * h * .048 - 4.6)} -1 Q${n(q * h * .05)} -6 ${n(q * h * .05 + 4.6)} -1 Q${n(q * h * .05)} 1.6 ${n(q * h * .048 - 4.6)} -1Z" fill="${shoe}" stroke="${INK}" stroke-width="${n(lw)}"/>`).join('') +
        `<path d="M${n(-d.hw)} ${n(-h * .52)} C${n(-d.hw - 1)} ${n(-h * .4)} ${n(-h * .1)} ${n(-h * .25)} ${n(-h * .088)} ${n(kn)} H${n(-h * .014)} L0 ${n(-h * .43)} L${n(h * .014)} ${n(kn)} H${n(h * .088)} C${n(h * .1)} ${n(-h * .25)} ${n(d.hw + 1)} ${n(-h * .4)} ${n(d.hw)} ${n(-h * .52)}Z" ${pf}/>`;
    }
    const hs = hh / 101, hy = -h + hh * .5, tilt = +c.tilt || 0, t = c.turn || 0, nkw = h * (L.f ? .026 : big ? .045 : .035) + k * .4;
    const hd = (inner) => `<g transform="translate(${n(t * 1.2)} ${n(hy)}) rotate(${tilt} 0 ${n(hh * .42)}) scale(${n(hs * 1000) / 1000})">${inner}</g>`;
    // cổ
    const neck = `<path d="M${n(-nkw)} ${n(chin - 5)} L${n(-nkw - .4)} ${n(sy)} Q0 ${n(sy + 6.4)} ${n(nkw + .4)} ${n(sy)} L${n(nkw)} ${n(chin - 5)}Z" fill="${mix(S, '#C4746A', .22)}" stroke="${st}" stroke-width="${n(lw)}"/><path d="M${n(-nkw)} ${n(chin - 2)} Q0 ${n(chin + 5)} ${n(nkw)} ${n(chin - 2)} V${n(chin - 5)} H${n(-nkw)}Z" fill="#8A3F4E" opacity=".26"/>`;
    if (!c.back) { o += hd(hairBack(L, t, lw / hs, 'back')); c._nb = 1; }
    o += neck + cloth(c, L, d, g, lw);
    if (c.preg) {
      const r = h * .112 * c.preg, by = sy + h * .262;
      o += `<radialGradient id="${g}r" cx="${lx < 0 ? .34 : .66}" cy=".3" r=".8"><stop offset="0" stop-color="${light(L.top, .5)}"/><stop offset=".55" stop-color="${L.top}"/><stop offset="1" stop-color="${dark(L.top, .36)}"/></radialGradient><path d="M${n(-r * .98)} ${n(by - r * .5)} C${n(-r * 1.25)} ${n(by + r * .5)} ${n(-r * .7)} ${n(by + r * 1.06)} ${n(t * 3)} ${n(by + r * 1.08)} C${n(r * .8)} ${n(by + r * 1.06)} ${n(r * 1.25)} ${n(by + r * .5)} ${n(r * .98)} ${n(by - r * .5)} C${n(r * .6)} ${n(by - r * 1.05)} ${n(-r * .6)} ${n(by - r * 1.05)} ${n(-r * .98)} ${n(by - r * .5)}Z" fill="url(#${g}r)"/><path d="M${n(-r * 1.04)} ${n(by - r * .2)} C${n(-r * 1.2)} ${n(by + r * .55)} ${n(-r * .7)} ${n(by + r * 1.06)} ${n(t * 3)} ${n(by + r * 1.08)} C${n(r * .8)} ${n(by + r * 1.06)} ${n(r * 1.2)} ${n(by + r * .55)} ${n(r * 1.04)} ${n(by - r * .2)}" fill="none" stroke="${INK}" stroke-width="${n(lw * 1.1)}"/><path d="M${n(-r * .7)} ${n(by - r * .95)} Q${n(-r * .3)} ${n(by - r * 1.1)} 0 ${n(by - r * .9)}M${n(r * .75)} ${n(by - r * .9)} Q${n(r * .4)} ${n(by - r * 1.15)} ${n(r * .1)} ${n(by - r)}" fill="none" stroke="${dark(L.top, .4)}" stroke-width="${n(lw)}" opacity=".6"/>`;
    }
    // tay
    const a = h * .168, b = h * .148, am = big ? 1.28 - Math.max(0, L.age - 56) * .016 : 1, aw = [(h * .031 + k * .8) * am, (h * .025 + k * .7) * am, (h * .019 + k * .5) * am], slv = L.cloth === 'tank' ? 0 : L.cloth === 'tee' || L.cloth === 'bo' || L.cloth === 'scrub' || L.cloth === 'work' ? .62 : 1;
    const armOf = (side, q, abs) => {
      const sx = side * (sw - h * (big ? .036 : .026)), sY = sy + h * (big ? .052 : .037);
      let tx = q[0] * h, ty = sy + q[1] * h, ang = q[2], bend = q[4] || (side < 0 ? 1 : -1);
      if (abs) { tx = abs[0]; ty = abs[1]; if (abs[2] != null) ang = abs[2]; else ang = Math.atan2(ty - sY - h * .05, tx - sx) * 57.3; }
      let I = q[5] && !abs ? { ex: q[5][0] * h, ey: sy + q[5][1] * h, tx, ty } : ik(sx, sY, tx, ty, a, b, bend);
      if (abs) { const J = ik(sx, sY, tx, ty, a, b, -bend); if (J.ey > I.ey) I = J; }   // khuỷu luôn rũ xuống
      const E = [I.ex, I.ey], T = [I.tx, I.ty], sk = limb([[sx, sY], E, T], aw, S, st, lw);
      const ha = hand(I.tx, I.ty, ang, hh * .0345 * (1 - k * .06) * (big ? 1.2 : 1), S, lw, q[3], side > 0, big ? Math.max(.35, L.w) : L.w);
      const sg = `url(#${g})`;
      if (!slv) return ha + sk + `<circle cx="${n(sx)}" cy="${n(sY)}" r="${n(aw[0] + .9)}" fill="${S}"/><path d="M${n(sx + side * (aw[0] + .7))} ${n(sY + 1)} q${n(-side * .6)} ${n(aw[0] * .9)} ${n(-side * aw[0] * .9)} ${n(aw[0] * 1.3)}" fill="none" stroke="${st}" stroke-width="${n(lw)}" opacity=".7"/>`;
      let sl;
      if (slv === 1) { const w2 = [E[0] + (T[0] - E[0]) * .93, E[1] + (T[1] - E[1]) * .93]; sl = limb([[sx, sY], E, w2], [aw[0] + .5, aw[1] + 1, aw[2] + 1.1], sg, INK, lw); }
      else { const e = [sx + (E[0] - sx) * .72, sY + (E[1] - sY) * .72], m = [(sx + e[0]) / 2, (sY + e[1]) / 2]; sl = limb([[sx, sY], m, e], [aw[0] + .5, aw[0] + .9, aw[1] + 1.9], sg, INK, lw); }
      return ha + sk + sl + `<circle cx="${n(sx)}" cy="${n(sY)}" r="${n(aw[0] + .35)}" fill="${sg}"/><path d="M${n(sx - side * 1.5)} ${n(sY + aw[0] + 2.5)} q${n(side * 2.4)} -2.4 ${n(side * 2)} -5.5" fill="none" stroke="${dark(L.top, .4)}" stroke-width="${n(lw * .8)}" opacity=".5"/>`;
    };
    const P2 = v => v ? String(v).split(':').map(Number) : null;
    const toLocal = v => { const q = P2(v); if (!q) return null; return [(q[0] - c._x) / s, (q[1] - c._y) / s, q[2]]; };
    const ql = pose.l, qr = pose.r;
    let arms = c.noarm ? '' : armOf(-1, ql, toLocal(c.lh)) + armOf(1, qr, toLocal(c.rh));
    const H0 = hd(head(c, L, lw / hs));
    const ph = c.pose === 'phone' ? `<g transform="translate(${n(h * .075)} ${n(sy - h * .075)}) rotate(8)"><rect x="-2.4" y="-7" width="4.8" height="13" rx="1.2" fill="#2B2330" stroke="${INK}" stroke-width="${n(lw)}"/></g>` : '';
    if (c.back) return [(L.style === 'long' ? '' : '') + arms + o + H0, ''];
    let mid = '';
    if (c.pose === 'cradle') mid = `<g transform="translate(${n(c.bx || -1)} ${n(sy + h * .148)}) rotate(${c.brot2 == null ? -10 : c.brot2}) scale(.98)">${bundle({ who: c.baby || 'bin', wrap: c.wrap, bexpr: c.bexpr }, lw)}</g>`;
    if (c.pose === 'strum') mid = `<g transform="translate(${n(h * .035)} ${n(sy + h * .2)}) rotate(16) scale(${n(h * .0052)})">${GUITAR}</g>`;
    if (c.pose === 'text') mid = `<g transform="translate(0 ${n(sy + h * .1)})"><rect x="-3.6" y="-7" width="7.2" height="14" rx="1.3" fill="#2B2330"/><rect x="-3" y="-6" width="6" height="12" rx=".6" fill="#BFE6FF"/></g>`;
    const coat = c.coat ? `<path d="M${n(-sw * .5)} ${n(sy - 2)} C${n(-sw * 1.5)} ${n(sy + 5)} ${n(-sw * 1.9)} ${n(sy + h * .3)} ${n(-sw * 1.8)} ${n(-h * .28)} Q0 ${n(-h * .23)} ${n(sw * 1.8)} ${n(-h * .28)} C${n(sw * 1.9)} ${n(sy + h * .3)} ${n(sw * 1.5)} ${n(sy + 5)} ${n(sw * .5)} ${n(sy - 2)}Z" fill="${c.coat}" fill-opacity=".9" stroke="${INK}" stroke-width="${n(lw * 1.1)}"/><path d="M0 ${n(sy + 2)} V${n(-h * .25)}M${n(-sw * .9)} ${n(sy + 12)} Q${n(-sw * 1.2)} ${n(sy + h * .2)} ${n(-sw * 1.1)} ${n(-h * .28)}M${n(sw * .9)} ${n(sy + 12)} Q${n(sw * 1.1)} ${n(sy + h * .2)} ${n(sw)} ${n(-h * .28)}" fill="none" stroke="#fff" stroke-width="${n(lw * 1.3)}" opacity=".5"/>` : '';
    let ov = '';
    if (c.rider) {   // hai chân con thòng trước ngực, tay cha giữ cổ chân
      const ly = sy + h * .2;
      ov = [-1, 1].map(q => `<path d="M${n(q * nkw * 1.5)} ${n(sy - 2)} C${n(q * sw * .72)} ${n(sy + 2)} ${n(q * sw * .66)} ${n(sy + h * .06)} ${n(q * sw * .6)} ${n(sy + h * .1)} L${n(q * sw * .3)} ${n(sy + h * .1)} Q${n(q * sw * .26)} ${n(sy + h * .03)} ${n(q * nkw * .8)} ${n(sy + 1)}Z" fill="${c.rider}" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M${n(q * sw * .57)} ${n(sy + h * .098)} L${n(q * sw * .5)} ${n(ly)} H${n(q * sw * .3)} L${n(q * sw * .33)} ${n(sy + h * .098)}Z" fill="#F8D5BC" stroke="${dark('#F8D5BC', .55)}" stroke-width="${n(lw)}"/><path d="M${n(q * sw * .56)} ${n(ly - 2)} q${n(q * 3)} 7 ${n(-q * 1)} 7 h${n(-q * 6)} q${n(-q * 1.6)} -4 ${n(q * .6)} -7z" fill="#C2544A" stroke="${INK}" stroke-width="${n(lw)}"/>`).join('');
      arms = armOf(-1, pose.l, [-sw * .42, sy + h * .15, 10]) + armOf(1, pose.r, [sw * .42, sy + h * .15, 170]);
      return [o + ov + H0 + arms, ''];
    }
    if (c.carry) {   // cõng người già trên lưng: hai tay ông vòng trước ngực, chân ông hai bên hông
      const C2 = c.carry, SK = '#DDB095';
      const legs = [-1, 1].map(q => limb([[q * sw * .9, -h * .56], [q * sw * 1.62, -h * .43], [q * sw * 1.3, -h * .24]], [7.2, 6.2, 4.4], '#4A4F5C', INK, lw) + `<path d="M${n(q * sw * 1.3 - 5)} ${n(-h * .235)} q5 -4 10 0 q2 6 -4 6 h-5 q-3 -2 -1 -6z" fill="#7A4E42" stroke="${INK}" stroke-width="${n(lw)}"/>`).join('');
      const hug = [-1, 1].map(q => limb([[q * sw * .82, sy + 1], [q * sw * .62, sy + h * .1], [-q * sw * .16, sy + h * .155]], [5.4, 4.8, 3.9], C2, INK, lw) + hand(-q * sw * .16, sy + h * .155, q > 0 ? 160 : 20, hh * .04, SK, lw, 'curl', q < 0, 1)).join('');
      arms = armOf(-1, pose.l, [-sw * 1.25, -h * .46, 20]) + armOf(1, pose.r, [sw * 1.25, -h * .46, 160]);
      return [legs + o + arms + H0 + hug, ''];
    }
    const raised = /cheek|cover|phone|brow/.test(c.pose || '');
    if (c.coat) return [o + arms + coat + H0, ''];
    if (c.over) return [o + H0, arms];
    if (raised) return [o + H0 + ph + arms, ''];
    return [o + (pose.front ? H0 + mid + arms : arms + H0), ''];
  }

  /* nằm ngủ: gối, mặt nghiêng, mền. (x, y) là tâm đầu */
  function lying(c, s) {
    const L = look(c), lw = 1.15 / s, hs = L.hh / 101, len = L.h * .86, b = c.blanket || '#8FA9C9', id = 'q' + (++uid), fat = 13 + L.h * .07;
    const arm = limb([[L.hh * .95, fat * .1], [L.hh * 1.7, fat * .55], [L.hh * 1.15, fat * .62]], [3.2, 2.8, 2.2], L.top, INK, lw);
    return `<path d="M-19 -2 C-21 -13 -8 -15 4 -14 C17 -15 22 -8 20 4 C21 14 10 16 -2 15 C-15 16 -21 10 -19 -2Z" transform="translate(-3 4) scale(${n(Math.max(.8, L.hh / 22))})" fill="#FBF6EF" stroke="${INK}" stroke-width="${n(lw)}"/><path d="M-14 10 Q0 16 14 9" fill="none" stroke="#B9A9B5" stroke-width="${n(lw)}"/>
      <path d="M${n(L.hh * .42)} ${n(-fat * .3)} Q${n(L.hh)} ${n(-fat * .75)} ${n(L.hh * 1.6)} ${n(-fat * .6)} V${n(fat * .9)} H${n(L.hh * .42)}Z" fill="${L.top}" stroke="${INK}" stroke-width="${n(lw)}"/>
      <g transform="rotate(${c.tilt == null ? -64 : c.tilt}) scale(${n(hs * 1000) / 1000})">${head({ expr: 'sleep', turn: .55, ...c, tilt: 0 }, L, lw / hs)}</g>
      <linearGradient id="${id}" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="${light(b, .4)}"/><stop offset=".5" stop-color="${b}"/><stop offset="1" stop-color="${dark(b, .36)}"/></linearGradient>
      <path d="M${n(L.hh * .95)} ${n(-fat * .62)} C${n(L.hh * 1.6)} ${n(-fat * 1.25)} ${n(len * .5)} ${n(-fat * 1.1)} ${n(len * .66)} ${n(-fat * .8)} C${n(len * .85)} ${n(-fat * .55)} ${n(len * 1.02)} ${n(-fat * .5)} ${n(len * 1.06)} ${n(fat * .5)} L${n(len * 1.08)} ${n(fat * 1.15)} H${n(L.hh * .7)} C${n(L.hh * 1.05)} ${n(fat * .4)} ${n(L.hh * .72)} 0 ${n(L.hh * .95)} ${n(-fat * .62)}Z" fill="url(#${id})" stroke="${INK}" stroke-width="${n(lw * 1.1)}"/>
      <path d="M${n(L.hh * 1.15)} ${n(-fat * .6)} Q${n(L.hh * 1.5)} ${n(fat * .1)} ${n(L.hh * 1.2)} ${n(fat * 1.1)}M${n(len * .5)} ${n(-fat * .95)} Q${n(len * .42)} 0 ${n(len * .54)} ${n(fat * 1.1)}M${n(len * .7)} ${n(-fat * .7)} Q${n(len * .66)} ${n(fat * .2)} ${n(len * .78)} ${n(fat * 1.1)}M${n(len * .9)} ${n(-fat * .4)} Q${n(len * .84)} ${n(fat * .3)} ${n(len * .95)} ${n(fat)}" fill="none" stroke="${dark(b, .5)}" stroke-width="${n(lw)}" opacity=".5"/>
      ${c.noarm ? '' : hand(L.hh * 1.15, fat * .35, 195, L.hh * .04, L.skin, lw, 'curl', 0, L.w)}`;
  }

  /* ---------- Đạo cụ (đơn vị px khung hình) ---------- */
  const ln = `stroke="${INK}" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"`;
  const bowl = (c, rice) => `<path d="M-17 -14 H17 C16 -3 9 0 6 0 H-6 C-9 0 -16 -3 -17 -14Z" fill="${c}" ${ln}/><path d="M-15 -9 Q0 -5 15 -9" fill="none" stroke="#4E7FB0" stroke-width="1.6"/><ellipse cx="0" cy="-14" rx="17" ry="4.4" fill="${light(c, .5)}" ${ln}/>${rice ? `<path d="M-14 -14 Q-8 -24 1 -23 Q10 -23 14 -14 Q0 -10 -14 -14Z" fill="#FFFDF7" ${ln}/>` : ''}`;
  const steam = (x, y) => `<g class="steam" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".75"><path d="M${x - 6} ${y} q-4 -7 0 -13 q4 -7 0 -13M${x + 5} ${y - 2} q-4 -7 0 -13 q4 -7 0 -12"/></g>`;
  const GUITAR = `<g stroke="#33222A" stroke-width="1" stroke-linejoin="round"><path d="M-12 -3.4 H-58 V3 H-12Z" fill="#5B3524"/><path d="M-58 -4.6 L-74 -6 V5.6 L-58 4.2Z" fill="#3E2418"/><path d="M-14 -12 C-6 -19 4 -13 10 -13 C20 -21 38 -16 38 0 C38 16 20 21 10 13 C4 13 -6 19 -14 12 C-19 6 -19 -6 -14 -12Z" fill="#C97F3D"/><path d="M-12 -9 C-5 -15 3 -10 10 -10 C19 -17 34 -13 34 0" fill="none" stroke="#F3C687" stroke-width="1.6" opacity=".8"/><circle cx="3" cy="0" r="6" fill="#2A1712"/><circle cx="3" cy="0" r="8" fill="none" stroke="#7A4322"/><path d="M21 -7 V7" stroke-width="3" stroke="#3E2418"/></g><path d="M-72 -2 H21M-72 0 H21M-72 2 H21" stroke="#F6EBD2" stroke-width=".55" opacity=".9"/><g fill="#E8DCC0"><circle cx="-62" cy="-7" r="1.6"/><circle cx="-68" cy="-7.6" r="1.6"/><circle cx="-62" cy="6.4" r="1.6"/><circle cx="-68" cy="7.2" r="1.6"/></g>`;
  const paperArt = (inner, w = 40, h = 54) => `<path d="M${-w} ${-h} L${w - 2} ${-h - 3} L${w} -2 L${-w + 2} 0Z" fill="#FFFDF4" ${ln}/>${inner}`;
  const PROP = {
    guitar: () => `<g transform="rotate(-72) scale(1.6)">${GUITAR}</g>`,
    lunch: () => `<path d="M-15 -44 Q0 -62 15 -44" fill="none" stroke="#7D8794" stroke-width="3.4"/>${[[0, '#C9D2DA'], [-15, '#DCE3E8'], [-30, '#C9D2DA']].map(([y, c]) => `<rect x="-19" y="${y - 15}" width="38" height="15" rx="3" fill="${c}" ${ln}/>`).join('')}<path d="M-13 -42 V-4" stroke="#fff" stroke-width="3" opacity=".7"/><path d="M-21 -46 V0M21 -46 V0" stroke="#7D8794" stroke-width="2.6"/>`,
    ricefish: () => `<g transform="translate(-30 0)">${bowl('#F2F5F7', 1)}</g><path d="M14 -10 H44 C43 -2 36 0 29 0 C22 0 15 -2 14 -10Z" fill="#E6ECEF" ${ln}/><ellipse cx="29" cy="-10" rx="15" ry="3.6" fill="#9C4A22" ${ln}/>`,
    fish: () => `<ellipse cx="0" cy="0" rx="44" ry="10" fill="#F5F7FA" ${ln}/><path d="M-26 -4 C-14 -18 12 -16 22 -6 L34 -13 V4 L22 -2 C10 8 -16 6 -26 -4Z" fill="#B4733A" ${ln}/><path d="M-8 -11 q4 6 0 12M2 -12 q4 6 0 13M12 -10 q3 5 0 9" fill="none" stroke="#7A4322" stroke-width="1.6"/><circle cx="-18" cy="-6" r="1.6" fill="#fff"/>` + steam(0, -20),
    bones: () => `<ellipse cx="0" cy="0" rx="44" ry="10" fill="#F5F7FA" ${ln}/><path d="M-26 -5 q-8 -7 4 -10 q8 2 6 8 q-4 5 -10 2zM-16 -6 H22M22 -6 L33 -13 M22 -6 L33 2M-8 -12 L-5 -1M0 -13 L3 -1M8 -12 L11 -1M15 -11 L17 -2" fill="#F3E6D2" stroke="#8A6A52" stroke-width="2" stroke-linecap="round"/>`,
    cement: () => `<path d="M-46 -4 C-52 -16 -50 -32 -42 -36 C-14 -42 18 -42 44 -36 C52 -28 52 -12 46 -4 C16 2 -18 2 -46 -4Z" fill="#CFC4B2" ${ln}/><path d="M-30 -30 H28V-12H-30Z" fill="#5F7C93" opacity=".85"/><text x="-1" y="-16" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#fff">XI MĂNG</text><path d="M-42 -34 q6 12 -2 28M42 -34 q-6 14 2 28" fill="none" stroke="#8F8371" stroke-width="1.6"/>`,
    rice: () => PROP.cement().replace('XI MĂNG', 'GẠO').replace('#5F7C93', '#4F8A5B').replace('#CFC4B2', '#F0E7D2'),
    moto: () => `<g ${ln}><circle cx="-62" cy="-24" r="23" fill="#2A242D"/><circle cx="-62" cy="-24" r="13" fill="#B9B6C0"/><circle cx="62" cy="-24" r="23" fill="#2A242D"/><circle cx="62" cy="-24" r="13" fill="#B9B6C0"/><path d="M-62 -24 L-40 -52 L-8 -44 L14 -28 L62 -24" fill="none" stroke="#4A4450" stroke-width="6"/><path d="M62 -24 L46 -78 L36 -84" fill="none" stroke="#8D8A96" stroke-width="5"/><path d="M-30 -22 H20 L26 -42 H-28Z" fill="#7D7A86"/><path d="M34 -80 C44 -66 44 -50 34 -34 C28 -24 20 -28 18 -38 C14 -50 -4 -52 -14 -52 L-66 -56 C-70 -66 -54 -70 -42 -70 H-6 C10 -68 18 -72 24 -80Z" fill="#A43A35"/><path d="M-66 -70 C-58 -80 -12 -80 2 -72 L-2 -66 H-62Z" fill="#2B2330"/><path d="M34 -88 L24 -96M34 -88 L46 -94" stroke="#2B2330" stroke-width="4"/><circle cx="46" cy="-74" r="8" fill="#FFF0B8"/><path d="M-58 -30 H-88" stroke="#9A97A3" stroke-width="6"/></g><path d="M36 -70 C40 -58 36 -46 30 -38" fill="none" stroke="#fff" stroke-width="2.4" opacity=".45"/><path d="M-62 -40 a16 16 0 0 1 14 8M62 -40 a16 16 0 0 1 14 8" stroke="#fff" stroke-width="1.6" fill="none" opacity=".5"/>`,
    motof: () => `<g ${ln}><rect x="-9" y="-40" width="18" height="46" rx="8" fill="#2A242D"/><path d="M-26 -46 C-30 -70 -16 -92 0 -92 C16 -92 30 -70 26 -46 C18 -30 -18 -30 -26 -46Z" fill="#A43A35"/><circle cx="0" cy="-74" r="13" fill="#FFF3C4"/><path d="M-60 -104 C-40 -110 -20 -98 0 -98 C20 -98 40 -110 60 -104" fill="none" stroke="#33222A" stroke-width="8"/><path d="M-60 -104 C-40 -110 -20 -98 0 -98 C20 -98 40 -110 60 -104" fill="none" stroke="#8D8A96" stroke-width="5"/><path d="M-44 -108 L-52 -130M44 -108 L52 -130" stroke="#4A4450" stroke-width="3"/><ellipse cx="-56" cy="-136" rx="10" ry="8" fill="#BFD4DE"/><ellipse cx="56" cy="-136" rx="10" ry="8" fill="#BFD4DE"/></g><circle cx="0" cy="-74" r="30" fill="#FFF0B8" opacity=".25"/><path d="M-18 -56 Q0 -46 18 -56" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/>`,
    truck: () => `<g ${ln}><path d="M-40 -10 V-30 H8 V-10Z" fill="#C79155"/><path d="M10 -10 V-42 H30 L40 -26 V-10Z" fill="#B87C42"/><path d="M15 -37 H27 L33 -26 H15Z" fill="#F7E3BC"/><path d="M-44 -12 H42 V-5 H-44Z" fill="#8B5A34"/>${[-26, 24].map(x => `<circle cx="${x}" cy="-4" r="9.5" fill="#9E6A3B"/><path d="M${x - 5} -4 a5 5 0 1 1 5 5" fill="none" stroke="#5F3B20" stroke-width="1.2"/><circle cx="${x}" cy="-4" r="2.2" fill="#4A2D18"/>`).join('')}</g><path d="M-36 -24 q16 -3 40 0M-36 -17 q18 3 40 0" fill="none" stroke="#8B5A34" stroke-width="1.2" opacity=".7"/>`,
    toycar: () => `<g ${ln}><path d="M-34 -8 C-36 -18 -24 -20 -18 -21 C-12 -34 10 -34 18 -21 C30 -20 36 -18 34 -8Z" fill="#D8343A"/><path d="M-12 -22 C-8 -30 8 -30 12 -22Z" fill="#CDE6F7"/><circle cx="-19" cy="-7" r="7" fill="#2B2330"/><circle cx="19" cy="-7" r="7" fill="#2B2330"/><path d="M28 -20 V-42" stroke-width="1.4"/><circle cx="28" cy="-44" r="2.4" fill="#F6C44F"/></g>`,
    cane: () => `<path d="M-60 6 Q0 -10 64 -4" fill="none" stroke="#33222A" stroke-width="6" stroke-linecap="round"/><path d="M-60 6 Q0 -10 64 -4" fill="none" stroke="#B98A4A" stroke-width="3.6" stroke-linecap="round"/><g stroke="#7A5526" stroke-width="1.6"><path d="M-30 -3 l1 5M0 -6 l.6 5M32 -7 l.4 5"/></g>`,
    canebroken: () => `<g transform="translate(-18 0) rotate(14)"><path d="M-46 0 H8 l4 -4 l-2 8z" fill="#B98A4A" ${ln}/></g><g transform="translate(22 -2) rotate(-18)"><path d="M46 0 H-8 l-4 -5 l3 9z" fill="#B98A4A" ${ln}/></g>`,
    paper9: () => paperArt(`<g fill="none" stroke="#8C9AB0" stroke-width="1.3">${[-40, -32, -24, -16, -8].map(y => `<path d="M-32 ${y} H${y === -40 ? 2 : 30}"/>`).join('')}</g><circle cx="22" cy="-42" r="11" fill="none" stroke="#D8343A" stroke-width="2"/><text x="22" y="-37" text-anchor="middle" font-family="Nunito,system-ui" font-weight="800" font-size="15" fill="#D8343A">9</text>`),
    folded9: () => paperArt(`<g stroke="#C9BFA8" stroke-width="1.4"><path d="M0 -56 V-1M-40 -28 H39M-20 -55 V-1M20 -56 V-1M-40 -42 H39M-40 -14 H39" stroke-dasharray="3 1.4"/></g><g fill="none" stroke="#A9B2C0" stroke-width="1.2"><path d="M-32 -36 H8M-32 -22 H30M-32 -8 H26"/></g><circle cx="22" cy="-42" r="11" fill="none" stroke="#C9555A" stroke-width="2"/><text x="22" y="-37" text-anchor="middle" font-family="Nunito,system-ui" font-weight="800" font-size="15" fill="#C9555A">9</text>`),
    letter: () => paperArt(`<path d="M-26 -42 H26" stroke="#A43A35" stroke-width="3"/><g stroke="#8C9AB0" stroke-width="1.3"><path d="M-30 -32 H28M-30 -25 H30M-30 -18 H20"/></g><circle cx="20" cy="-11" r="7" fill="none" stroke="#D8343A" stroke-width="1.6"/><path d="M14 -12 q6 -5 12 2" fill="none" stroke="#3E5C9A" stroke-width="1.5"/>`),
    notebook: () => `<g ${ln}><path d="M-64 -6 L-58 -66 Q-28 -74 0 -62 Q28 -74 58 -66 L64 -6 Q30 -14 0 -2 Q-30 -14 -64 -6Z" fill="#7A4E36"/><path d="M-59 -10 L-54 -66 Q-26 -72 0 -60 V-5 Q-28 -16 -59 -10ZM59 -10 L54 -66 Q26 -72 0 -60 V-5 Q28 -16 59 -10Z" fill="#FBF1DA"/></g><g fill="none" stroke="#4A5F86" stroke-width="1.5" stroke-linecap="round">${[0, 1, 2, 3, 4].map(i => `<path d="M${-49 + i * -.8} ${-57 + i * 9} q10 -5 20 -1 t18 4"/>`).join('')}${[0, 1, 2].map(i => `<path d="M8 ${-53 + i * 9} q10 -6 20 -5 t17 -1"/>`).join('')}</g><circle cx="36" cy="-24" r="8" fill="none" stroke="#A9744C" stroke-width="2" opacity=".5"/>`,
    blankbook: () => `<g ${ln}><path d="M-64 -6 L-58 -66 Q-28 -74 0 -62 Q28 -74 58 -66 L64 -6 Q30 -14 0 -2 Q-30 -14 -64 -6Z" fill="#7A4E36"/><path d="M-59 -10 L-54 -66 Q-26 -72 0 -60 V-5 Q-28 -16 -59 -10ZM59 -10 L54 -66 Q26 -72 0 -60 V-5 Q28 -16 59 -10Z" fill="#FBF1DA"/></g><path d="M8 -54 q10 -6 20 -5 t17 -1" fill="none" stroke="#4A5F86" stroke-width="2" stroke-linecap="round"/><g fill="#CFC3AB" opacity=".55"><ellipse cx="24" cy="-42" rx="14" ry="3.4"/><ellipse cx="32" cy="-32" rx="16" ry="3.6"/><ellipse cx="22" cy="-22" rx="11" ry="3"/></g><g fill="#B9D6E6" stroke="#8FB3C8" stroke-width=".8"><ellipse cx="42" cy="-20" rx="3.4" ry="2.4"/></g>`,
    photo: () => `<g ${ln}><path d="M-34 -84 H34 V0 H-34Z" fill="#FBF4E4"/><rect x="-28" y="-78" width="56" height="62" fill="#B98A5E"/></g><clipPath id="phc"><rect x="-28" y="-78" width="56" height="62"/></clipPath><g clip-path="url(#phc)"><circle cx="0" cy="-54" r="34" fill="#E9BE83" opacity=".8"/><path d="M-30 -10 C-28 -28 -14 -30 0 -30 C14 -30 28 -28 30 -10Z" fill="#4A3328"/><path d="M-8 -30 L0 -18 L8 -30Z" fill="#FBF7F0"/><g transform="translate(0 -50) scale(.46)">${head({ expr: 'grin', turn: .25, tilt: 0 }, look({ who: 'cha', age: 28 }), 2)}</g></g>`,
    tools: () => `<g ${ln}><path d="M-24 -34 V-48 H24 V-34" fill="none" stroke-width="4"/><path d="M-46 0 V-34 H46 V0Z" fill="#B5413A"/><path d="M-46 -34 H46 V-24 H-46Z" fill="#C95A50"/><rect x="-7" y="-29" width="14" height="10" rx="2" fill="#D9D3C4"/></g><path d="M-40 -18 V-5M-30 -10 l12 4" stroke="#fff" stroke-width="2" opacity=".35"/>`,
    wood: () => `<g ${ln}><path d="M-60 0 L-54 -9 H50 L58 0Z" fill="#D6A263"/><path d="M-30 -10 V-24 H6 V-10Z" fill="#C79155"/><path d="M22 -10 a9 9 0 1 1 .1 0" fill="#9E6A3B"/></g><path d="M30 -18 L62 -46" stroke="#33222A" stroke-width="6" stroke-linecap="round"/><path d="M42 -28 L62 -46" stroke="#A43A35" stroke-width="4.4" stroke-linecap="round"/><path d="M30 -18 L43 -29" stroke="#DDE3E8" stroke-width="3.4"/><g fill="none" stroke="#E9C58C" stroke-width="2"><path d="M-48 -11 q4 -8 8 -2M12 -11 q5 -7 8 0"/></g>`,
    tea: () => `<path d="M-13 0 L-17 -40 H17 L13 0Z" fill="#E9F2F4" fill-opacity=".85" ${ln}/><path d="M-12.6 -2 L-15.6 -32 H15.6 L12.6 -2Z" fill="#C77F33" opacity=".85"/><g fill="#fff" opacity=".75" stroke="#fff"><rect x="-9" y="-30" width="9" height="9" rx="2"/><rect x="2" y="-25" width="8" height="8" rx="2"/></g><path d="M5 -38 L12 -58" stroke="#D8343A" stroke-width="2.6"/>`,
    crib: () => `<g ${ln} fill="#C79155"><path d="M-70 -64 H70 V-56 H-70ZM-70 -10 H70 V-2 H-70Z"/>${[-70, -50, -30, -10, 10, 30, 50, 63].map(x => `<rect x="${x}" y="${x === -70 || x === 63 ? -74 : -58}" width="${x === -70 || x === 63 ? 8 : 6}" height="${x === -70 || x === 63 ? 76 : 50}" rx="2"/>`).join('')}</g><path d="M-62 -62 H58" stroke="#F3D9A6" stroke-width="1.6" opacity=".7"/>`,
    buswin: () => `<path d="M-200 -300 H200 V0 H-200ZM-128 -236 Q-140 -236 -140 -222 V-74 Q-140 -60 -128 -60 H128 Q140 -60 140 -74 V-222 Q140 -236 128 -236Z" fill="#D97B4A" fill-rule="evenodd" ${ln}/><path d="M-128 -236 H128 Q140 -236 140 -222 V-74 Q140 -60 128 -60 H-128 Q-140 -60 -140 -74 V-222 Q-140 -236 -128 -236Z" fill="none" stroke="#3A2A33" stroke-width="7"/><path d="M-200 -36 H200 V-14 H-200Z" fill="#FBE7CB"/><path d="M-120 -70 L-40 -228 H-4 L-84 -70ZM-60 -70 L20 -228 H34 L-46 -70Z" fill="#fff" opacity=".17"/>`,
    water: () => `<path d="M-210 0 Q-160 -8 -110 0 T-10 0 T90 0 T210 0 V90 H-210Z" fill="#8FA6B5" opacity=".88"/><g fill="none" stroke="#E3EEF4" stroke-width="2" opacity=".8" stroke-linecap="round"><path d="M-160 12 q20 -5 40 0M-40 18 q26 -6 52 0M90 10 q20 -5 40 0M-110 34 q30 -6 60 0M50 38 q30 -6 60 0"/></g>`,
    bench: () => `<g ${ln} fill="#A9744C"><path d="M-84 -52 H84 V-42 H-84ZM-84 -70 H84 V-60 H-84ZM-90 -26 H90 V-16 H-90Z"/></g><path d="M-72 -70 V4M72 -70 V4" stroke="#4A3F48" stroke-width="6"/>`,
    truckbed: () => `<g ${ln}><path d="M-120 0 V-110 H120 V0Z" fill="#4F6B82"/><path d="M-108 -8 V-100 H108 V-8Z" fill="#2C3A4A"/>${[[-70, -8], [-10, -8], [50, -8], [-40, -38], [20, -38]].map(([x, y]) => `<path d="M${x - 28} ${y} q-4 -26 8 -29 h42 q12 3 8 29z" fill="#C9B894"/>`).join('')}</g>`,
    bowl: () => bowl('#F2F5F7', 1) + steam(0, -26), bowl0: () => bowl('#F2F5F7'),
    test: () => `<rect x="-34" y="-8" width="68" height="14" rx="6" fill="#FFFDFB" ${ln}/><rect x="-16" y="-4.6" width="26" height="7.4" rx="2" fill="#FBEFF0" ${ln}/><path d="M-8 -3.6 v5.4M0 -3.6 v5.4" stroke="#D8415F" stroke-width="2.4"/><rect x="20" y="-8" width="14" height="14" rx="6" fill="#F3A7B5" ${ln}/>`,
    scan: () => `<rect x="-44" y="-66" width="88" height="66" rx="2" fill="#15131C" ${ln}/><path d="M0 -62 L-36 -12 Q0 4 36 -12Z" fill="#3D4152"/><path d="M-5 -46 Q-28 -30 -18 -14 Q2 -4 18 -15 Q22 -30 8 -44Z" fill="#0B0A10"/><path d="M-12 -22 q-2 -10 7 -10 q6 1 5 7 q10 0 11 7 q-3 7 -13 5 q-8 1 -10 -9z" fill="#C9CEDA"/><circle class="beat" cx="2" cy="-19" r="2.4" fill="#FF8FA0"/><g fill="#8A90A6">${[[-22, -24], [16, -36], [24, -18], [-10, -52], [6, -54]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1"/>`).join('')}</g>`,
    lamp: () => `<path d="M0 0 V-40" stroke="#7A5238" stroke-width="4"/><ellipse cx="0" cy="0" rx="15" ry="4" fill="#7A5238" ${ln}/><circle cx="0" cy="-48" r="60" fill="#FFD98A" opacity=".2"/><path d="M-22 -38 L-13 -66 H13 L22 -38Z" fill="#FFE5A6" ${ln}/>`,
    sandal: () => `<path d="M-26 0 C-30 -7 -14 -9 0 -7 C14 -9 30 -8 28 0 C20 4 -20 4 -26 0Z" fill="#B97B5E" ${ln}/><path d="M-6 -6 Q6 -22 18 -7" fill="none" stroke="#7F4632" stroke-width="5"/><path d="M-6 -6 Q6 -22 18 -7" fill="none" stroke="#A86048" stroke-width="3"/>`,
    sandals: () => `<g transform="translate(-24 2) scale(.86)">${PROP.sandal()}</g><g transform="translate(26 -2) scale(.86)">${PROP.sandal()}<path d="M2 -14 l9 -4 l2 7 l-8 3z" fill="#E9DFC9" ${ln}/></g>`,
    shoes: () => [-20, 18].map(x => `<g transform="translate(${x} 0)"><path d="M-18 0 V-17 Q-12 -20 -6 -16 Q2 -9 14 -8 Q20 -6 19 0Z" fill="#FDFDFD" ${ln}/><path d="M-18 -2 H19 V2 H-18Z" fill="#D94C4C" ${ln}/><path d="M-6 -15 l5 -3M-2 -12 l5 -3M2 -9.6 l5 -3" stroke="#4F78A8" stroke-width="1.6"/></g>`).join(''),
    chicken: () => `<ellipse cx="0" cy="0" rx="42" ry="10" fill="#F5F7FA" ${ln}/><ellipse cx="0" cy="-1" rx="31" ry="6" fill="#E3E8EF"/><path d="M-22 -3 C-28 -20 -6 -26 5 -14 C9 -10 14 -8 20 -9 L21 -5 C14 -3 9 -2 5 0 C-6 5 -18 5 -22 -3Z" fill="#C97B3A" ${ln}/><path d="M-16 -8 Q-10 -17 0 -13" fill="none" stroke="#F0B878" stroke-width="3" stroke-linecap="round"/><circle cx="23" cy="-9" r="3.2" fill="#FFF8EA" ${ln}/><circle cx="23" cy="-4.6" r="3.2" fill="#FFF8EA" ${ln}/>` + steam(-6, -24),
    fruit: () => `<ellipse cx="0" cy="0" rx="42" ry="10" fill="#F5F7FA" ${ln}/>${[[-20, -5, -14, '#F29B52'], [-6, -8, 6, '#F29B52'], [10, -6, 22, '#F29B52'], [-13, -13, -4, '#E9574F'], [3, -15, 10, '#E9574F']].map(([x, y, r, c]) => `<g transform="translate(${x} ${y}) rotate(${r})"><path d="M-10 0 Q0 -14 11 0 Q0 5 -10 0Z" fill="${c}" ${ln}/><path d="M-6 -2 Q0 -9 6 -3" fill="none" stroke="#fff" stroke-width="1.4" opacity=".6"/></g>`).join('')}<path d="M16 -8 L26 -24" stroke="#C7CCD6" stroke-width="2.4"/>`,
    note: () => `<path d="M-30 -42 L28 -45 L31 -3 L-27 0Z" fill="#FFF3C4" ${ln}/><path d="M-20 -32 L20 -34M-20 -24 L22 -26M-19 -16 L10 -17.5" stroke="#8C7A66" stroke-width="1.6" stroke-linecap="round"/><path d="M15 -12 c-4 -5 -9 1 0 7 c9 -6 4 -12 0 -7z" fill="#E2626C"/>`,
    thermo: () => `<g transform="rotate(-18)"><rect x="-36" y="-6" width="60" height="10" rx="5" fill="#FDFEFF" ${ln}/><rect x="-28" y="-3.6" width="24" height="5.4" rx="1" fill="#CFE7D4" ${ln}/><text x="-16" y="1.2" text-anchor="middle" font-family="system-ui" font-size="5.6" font-weight="700" fill="#B4232F">39.4°</text><rect x="24" y="-2.6" width="14" height="4" rx="2" fill="#B9C0CC" ${ln}/></g>`,
    money: () => `<path d="M-26 0 C-30 -10 -22 -24 -10 -26 L-6 -50 H14 L12 -20 C10 -6 -6 2 -26 0Z" fill="#E8E3EE" ${ln}/><path d="M-6 -46 H14M-6.6 -42 H13.6" stroke="#D9747B" stroke-width="2"/><path d="M-3 -50 l2 -13 l14 2 l-2 12z" fill="#8FC09A" ${ln}/><path d="M2 -51 l4 -10 l12 5 l-5 7z" fill="#A9D3B0" ${ln}/>`,
    button: () => `<path d="M-30 -6 C-12 -26 10 10 26 -12" fill="none" stroke="#F7F3EA" stroke-width="1.4"/><circle r="10" cy="-4" fill="#3A4460" ${ln}/><circle r="7" cy="-4" fill="#4D5A7E"/><g fill="#15131C"><circle cx="-2.6" cy="-6.6" r="1.3"/><circle cx="2.6" cy="-6.6" r="1.3"/><circle cx="-2.6" cy="-1.4" r="1.3"/><circle cx="2.6" cy="-1.4" r="1.3"/></g><path d="M22 -8 L44 -30" stroke="#C7CCD6" stroke-width="2"/>`,
    paints: () => `<path d="M-44 0 V-22 H44 V0Z" fill="#A9744C" ${ln}/><path d="M-44 -22 L-34 -52 H54 L44 -22Z" fill="#C08C5E" ${ln}/><g ${ln}>${['#D9534F', '#F0B64A', '#5FA777', '#4E7FB0', '#8C6BB0', '#F3A7B5'].map((c, i) => `<rect x="${-38 + i * 13}" y="-18" width="10" height="13" rx="2" fill="${c}"/>`).join('')}</g><path d="M-20 -30 L16 -44M-10 -27 L28 -38" stroke="#6B4632" stroke-width="2.6" stroke-linecap="round"/>`,
    drawing: () => `<path d="M-40 -58 L38 -60 L40 -2 L-38 0Z" fill="#FFFDF6" ${ln}/><g fill="none" stroke-linecap="round" stroke-width="2.2"><path d="M-16 -36 a6 6 0 1 1 .1 0M-16 -36 V-18M-16 -30 l-9 6M-16 -30 l12 5M-16 -18 l-6 12M-16 -18 l6 12" stroke="#D9534F"/><path d="M9 -28 a5 5 0 1 1 .1 0M9 -28 V-15M9 -24 l-13 -1M9 -24 l8 5M9 -15 l-5 9M9 -15 l5 9" stroke="#4E7FB0"/></g><circle cx="27" cy="-48" r="5" fill="#F6C44F"/><path d="M-34 -5 H34" stroke="#5FA777" stroke-width="2.4"/>`,
    suitcase: () => `<rect x="-32" y="-62" width="64" height="58" rx="7" fill="#4F7395" ${ln}/><path d="M-12 -62 V-74 H12 V-62" fill="none" stroke="${INK}" stroke-width="4"/><path d="M-18 -58 V-8M18 -58 V-8" stroke="#38546F" stroke-width="3"/><circle cx="-20" cy="-2" r="4" fill="#2B2330"/><circle cx="20" cy="-2" r="4" fill="#2B2330"/><path d="M-28 -56 V-20" stroke="#fff" stroke-width="2" opacity=".35"/>`,
    phone: () => `<rect x="-17" y="-60" width="34" height="60" rx="6" fill="#221C28" ${ln}/><rect x="-14" y="-54" width="28" height="46" rx="2" fill="#CDE6F7"/><path d="M-10 -46 H6 M-10 -39 H9" stroke="#6C8FAE" stroke-width="3" stroke-linecap="round"/><rect x="-10" y="-32" width="20" height="8" rx="4" fill="#EE7C8C"/>`,
    plant: () => `<path d="M-13 0 L-17 -24 H17 L13 0Z" fill="#B9684A" ${ln}/><g fill="#6FA269" ${ln}><path d="M0 -24 Q-30 -40 -20 -62 Q-4 -50 0 -24Z"/><path d="M0 -24 Q30 -38 24 -64 Q4 -52 0 -24Z"/><path d="M0 -24 Q-10 -58 4 -76 Q14 -54 0 -24Z" fill="#86B87C"/></g>`,
    table: () => `<path d="M-230 0 L-190 -26 H190 L230 0Z" fill="#B98055" ${ln}/><path d="M-230 0 H230 V14 H-230Z" fill="#8B5A3C" ${ln}/><path d="M-150 -8 H60M-60 -16 H130" stroke="#9A6642" stroke-width="1.4" opacity=".6"/>`,
    bag: () => `<path d="M-22 0 C-28 -10 -26 -36 -18 -42 H18 C26 -36 28 -10 22 0Z" fill="#DB6A5F" ${ln}/><path d="M-9 -42 Q0 -58 9 -42" fill="none" stroke="${INK}" stroke-width="3"/><rect x="-15" y="-22" width="30" height="16" rx="4" fill="#EE8E80" ${ln}/><path d="M-16 -36 Q-20 -24 -18 -14" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/>`,
    incense: () => `<path d="M-10 0 L-13 -18 H13 L10 0Z" fill="#C99A45" ${ln}/><path d="M-4 -18 L-7 -46M0 -18 V-50M4 -18 L7 -46" stroke="#A3402F" stroke-width="1.6"/><g fill="#FF8A4A"><circle cx="-7" cy="-47" r="1.6"/><circle cy="-51" r="1.6"/><circle cx="7" cy="-47" r="1.6"/></g><path class="steam" d="M0 -54 q-8 -12 0 -24 q8 -12 0 -26" fill="none" stroke="#fff" stroke-width="2" opacity=".6"/>`,
    stool: () => `<path d="M-30 -2 L-25 -44 M30 -2 L25 -44" stroke="#8B5A3C" stroke-width="6"/><rect x="-34" y="-52" width="68" height="10" rx="3" fill="#B98055" ${ln}/>`,
  };

  /* ---------- Cận cảnh bàn tay ---------- */
  const ART = {
    // bàn tay cha xoè ra: chai, nứt, quấn băng keo. it = coin | soil | (trống)
    palm(c) {
      const S = '#D3A07B', l = dark(S, .58), id = 'a' + (++uid), old = (+c.age || 38) > 60;
      const F = [[-46, -40, -19, 70, 21], [-19, -52, -6, 84, 22], [9, -52, 5, 80, 22], [35, -42, 16, 62, 19]];
      const it = c.coin ? `<g stroke="#5C4630" stroke-width="1.2">${[[-18, 22, '#E2C069'], [6, 30, '#CFCBC4'], [-2, 8, '#E2C069'], [22, 14, '#CFCBC4']].map(([x, y, f]) => `<ellipse cx="${x}" cy="${y}" rx="12.5" ry="10" fill="${f}"/><ellipse cx="${x}" cy="${y - 1}" rx="8" ry="6" fill="none" stroke-width=".9"/>`).join('')}<path d="M-36 -8 l34 -10 l6 17 l-34 11z" fill="#9FC3A4"/><path d="M-28 -4 l20 -6" stroke="#4F7A5A"/></g>` : c.soil ? `<path d="M-38 24 C-42 0 -18 -14 4 -12 C28 -14 42 4 36 26 C20 38 -22 38 -38 24Z" fill="#6B4430" stroke="#33222A" stroke-width="1.3"/><g fill="#8E6045">${[[-20, 8], [-4, 0], [12, 10], [24, 16], [-12, 22], [6, 24], [-28, 18]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="5" ry="3.6"/>`).join('')}</g><path d="M4 -10 q-3 -14 5 -20 q5 10 -2 20M4 -12 q-10 -6 -12 -14 q10 0 13 10" fill="#7FA868" stroke="#33222A" stroke-width="1"/>` : '';
      return `<linearGradient id="${id}" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="${light(S, .42)}"/><stop offset=".5" stop-color="${S}"/><stop offset="1" stop-color="${mix(S, '#8E4A3C', .5)}"/></linearGradient><g fill="url(#${id})" stroke="${l}" stroke-width="1.8" stroke-linejoin="round">
        ${F.map(([x, y, rr, L, w], i) => `<g transform="translate(${x} ${y + 24}) rotate(${rr})"><path d="M${-w / 2} 10 C${-w / 2 - 1} ${-L * .4} ${-w / 2 + 1} ${-L * .8} ${-w / 2 + 2} ${-L + 8} C${-w / 2 + 4} ${-L - 3} ${w / 2 - 4} ${-L - 3} ${w / 2 - 2} ${-L + 8} C${w / 2 - 1} ${-L * .8} ${w / 2 + 1} ${-L * .4} ${w / 2} 10Z"/><path d="M${-w / 2 + 3} ${-L * .34} q${w / 2 - 3} 4 ${w - 6} 0M${-w / 2 + 3} ${-L * .64} q${w / 2 - 3} 4 ${w - 6} 0" fill="none" stroke-width="1.3" opacity=".7"/><ellipse cx="0" cy="${-6}" rx="7.5" ry="6" fill="#E7BE93" stroke="#A36F4C" stroke-width="1" opacity=".9"/>${i === 1 ? `<path d="M${-w / 2 - 1} ${-L * .78} h${w + 1} v18 h${-w - 1}z" fill="#EAD2AC" stroke="#9A7248" stroke-width="1.2"/><path d="M-6 ${-L * .78 + 6} h12M-6 ${-L * .78 + 12} h12" stroke="#CDAA7B"/>` : ''}</g>`).join('')}
        <path d="M-56 -22 C-64 10 -60 46 -40 70 L-44 130 H46 L40 70 C56 46 60 12 48 -24 C30 -36 -38 -36 -56 -22Z"/>
        <path d="M44 40 C60 30 72 8 84 -8 C92 -18 106 -10 102 4 C94 28 76 62 44 78 C34 70 34 50 44 40Z"/></g>
        <g fill="none" stroke="${l}" stroke-linecap="round"><path d="M-50 4 C-24 -10 10 -8 34 -20M-52 18 C-26 8 6 14 30 34M44 34 C22 30 8 50 12 76" stroke-width="1.8" opacity=".75"/><path d="M-34 36 l10 8 l-2 9M-14 44 l7 -4M22 -4 l8 6M-40 -8 l8 5M28 52 l8 -6 l4 4M-22 62 l12 3" stroke-width="1.3" opacity=".75"/></g><g fill="#B6543F" opacity=".75"><path d="M-30 30 q4 -2 6 2 q-3 3 -6 -2zM18 46 q6 -2 8 1 q-4 3 -8 -1z"/></g>${old ? `<g fill="#A9745A" opacity=".5"><ellipse cx="-30" cy="54" rx="4" ry="3"/><ellipse cx="20" cy="62" rx="5" ry="3"/></g>` : ''}${it}`;
    },
    // nắm tay siết chặt
    fist(c) {
      const S = '#D3A07B', l = dark(S, .58), id = 'a' + (++uid);
      return `<linearGradient id="${id}" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="${light(S, .42)}"/><stop offset=".5" stop-color="${S}"/><stop offset="1" stop-color="${mix(S, '#8E4A3C', .55)}"/></linearGradient><g class="tremble"><g fill="url(#${id})" stroke="${l}" stroke-width="1.8" stroke-linejoin="round"><path d="M-240 -34 C-160 -40 -90 -44 -52 -50 C-20 -62 40 -62 62 -44 C78 -20 78 30 60 52 C36 66 -24 66 -50 48 C-100 44 -170 48 -240 50Z"/>
        ${[[-46, 1], [-22, 2], [3, 2], [27, 1]].map(([y, q], i) => `<path d="M-6 ${y} C20 ${y - 6} 56 ${y - 6} 74 ${y + 1} C86 ${y + 6} 86 ${y + 20} 74 ${y + 24} C52 ${y + 29} 14 ${y + 28} -6 ${y + 24} C-14 ${y + 18} -14 ${y + 6} -6 ${y}Z"/>`).join('')}
        <path d="M-44 -30 C-24 -44 2 -40 22 -18 C34 -6 46 2 42 14 C36 24 20 18 8 8 C-8 -4 -26 -6 -40 -2Z"/><path d="M28 0 C38 2 44 8 41 13 C36 18 28 12 25 7Z" fill="#E9C3A4" stroke-width="1"/></g>
        <g fill="none" stroke="#6F86A0" stroke-width="3" stroke-linecap="round" opacity=".45"><path d="M-200 -8 C-150 -22 -110 -4 -60 -20M-150 20 C-110 10 -84 26 -50 18M-110 -6 C-96 6 -84 10 -70 22"/></g><g fill="none" stroke="${l}" stroke-width="1.3" opacity=".65"><path d="M56 -40 q8 8 2 16M58 -16 q8 8 2 16M58 9 q8 8 2 16M54 33 q8 7 2 13M-46 -24 q6 3 6 10M-60 -44 q8 12 2 24"/></g><g fill="#B6543F" opacity=".7"><path d="M62 -36 q7 2 6 9 q-6 -1 -6 -9zM64 12 q6 2 5 8 q-5 0 -5 -8z"/></g><g fill="#F1ECE2" opacity=".45"><path d="M-130 24 q20 -8 34 2 q-14 8 -34 -2zM-30 34 q14 -6 22 2 q-10 7 -22 -2z"/></g></g>`;
    },
    // em bé nắm ngón tay mẹ
    finger(c) {
      const S = '#F3C9AE', l = dark(S, .55), B = '#FFD9C8', bl = dark(B, .5), w = clamp(((+c.age || 29) - 38) / 32, 0, 1), id = 'a' + (++uid);
      const M = c.rough ? '#CE9A75' : mix(S, '#DDB497', w);
      return `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${light(M, .5)}"/><stop offset=".5" stop-color="${M}"/><stop offset="1" stop-color="${mix(M, '#B8645E', .5)}"/></linearGradient><linearGradient id="${id}b" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#FFF0E4"/><stop offset=".55" stop-color="${B}"/><stop offset="1" stop-color="#E9A08F"/></linearGradient>
      <g stroke="${l}" stroke-width="1.4" stroke-linejoin="round"><path d="M-260 60 C-190 22 -150 16 -120 22 C-96 30 -84 50 -92 66 C-100 84 -140 100 -260 110Z" fill="url(#${id})"/>
        <path d="M-150 80 C-120 66 -84 66 -70 76 C-60 86 -70 96 -88 98 C-110 102 -140 108 -164 104Z" fill="url(#${id})"/><path d="M-170 100 C-140 90 -106 92 -92 100 C-84 110 -94 118 -112 119 C-134 122 -160 122 -180 118Z" fill="url(#${id})"/>
        <path d="M-230 24 C-190 -10 -150 -16 -110 -14 C-60 -14 -10 -12 34 -8 C50 -6 58 2 57 10 C56 20 46 25 30 25 C-14 27 -58 28 -96 38 C-130 48 -170 62 -230 70Z" fill="url(#${id})"/>
        <path d="M34 -5 C48 -5 55 2 54 8 C52 13 42 14 33 11 C28 7 28 -2 34 -5Z" fill="#F9D3CB"/></g>
      <path d="M-40 -11 q3 8 0 14M-34 -11 q3 8 1 15M-118 -10 q6 10 2 18M-110 -11 q6 10 3 19" fill="none" stroke="${l}" stroke-width="1.1" opacity="${.45 + w * .4}"/>${c.rough ? `<g fill="none" stroke="#7E4A34" stroke-width="1.3" opacity=".7" stroke-linecap="round"><path d="M-86 4 l9 5 l-3 6M-12 2 l7 3 l1 5M-66 -6 q4 3 8 2M-20 18 l8 -2"/></g><g transform="rotate(3)"><path d="M8 -10 h15 l1 35 h-15z" fill="#E9C9A0" stroke="#9A7248" stroke-width="1.1"/><path d="M12 0 h8M12 8 h8" stroke="#C9A677" stroke-width="1.4"/></g><g fill="#B77C58" opacity=".5"><ellipse cx="-100" cy="8" rx="9" ry="5"/><ellipse cx="-34" cy="2" rx="6" ry="4"/></g>` : ''}${w > .3 ? `<path d="M-210 20 Q-160 6 -122 8M-200 40 Q-150 22 -112 24" fill="none" stroke="#7E8CA0" stroke-width="2" opacity=".35"/>` : ''}
      <path d="M250 -110 C190 -92 150 -74 110 -52 C84 -60 40 -52 26 -34 C10 -20 0 4 8 22 C16 42 50 50 76 40 C100 34 112 20 120 4 C160 -16 210 -30 260 -38Z" fill="url(#${id}b)" stroke="${bl}" stroke-width="1.4"/>
      <path d="M118 -56 C128 -44 130 -20 120 2M130 -62 C142 -48 144 -24 134 -4" fill="none" stroke="${bl}" stroke-width="1.2" opacity=".5"/>
      <g fill="url(#${id}b)" stroke="${bl}" stroke-width="1.4">${[[-22, -22, -7], [-6, -18, -2], [10, -14, 3], [25, -8, 8]].map(([x, y, r]) => `<g transform="translate(${x + 14} ${y - 2}) rotate(${r})"><path d="M-9 -14 C-9 -26 9 -26 9 -14 L9 32 C9 44 -9 44 -9 32Z"/><path d="M-5.4 30 C-5.4 25 5.4 25 5.4 30 C5.4 38 -5.4 38 -5.4 30Z" fill="#FFEDE6" stroke-width=".9"/><path d="M-7 2 Q0 5 7 2" fill="none" stroke-width="1" opacity=".5"/></g>`).join('')}</g>
      <path d="M84 34 C66 44 40 46 20 42 C8 39 6 29 18 27 C36 26 54 24 66 16" fill="url(#${id}b)" stroke="${bl}" stroke-width="1.4"/><path d="M14 31 C12 36 16 39 22 39 C24 35 22 31 14 31Z" fill="#FFEDE6" stroke="${bl}" stroke-width=".9"/><path d="M60 -40 q10 6 10 16M96 -30 q8 8 6 18" fill="none" stroke="${bl}" stroke-width="1.1" opacity=".4"/>`;
    },
    // hai bàn tay nắm nhau: tay dưới (a), tay trên (b) theo tuổi
    clasp(c) {
      const mk = (age, dir, y, rot, rough) => {
        const w = clamp((age - 38) / 32, 0, 1), k = clamp((14 - age) / 13, 0, 1), S = rough ? '#CB9670' : mix(age < 14 ? '#FBD8C4' : '#F2C8AC', '#DDB597', w), l = dark(S, .55), id = 'a' + (++uid), z = age < 14 ? .5 + (1 - k) * .42 : 1;
        const F = [[-19, 118, 1.5], [-6.5, 130, .3], [6.5, 124, -1], [18, 104, -2.5]];
        const fg = (q, i) => `<g transform="translate(52 ${q[0]}) rotate(${q[2] + 7})"><path d="M-14 -7.6 L${q[1] - 60} -6.6 C${q[1] - 50} -6 ${q[1] - 50} 6 ${q[1] - 60} 6.4 L-14 7.6Z" fill="url(#${id})" stroke="${l}" stroke-width="1.3"/><path d="M${q[1] - 64} -4.8 Q${q[1] - 54} -4 ${q[1] - 54} 0 Q${q[1] - 54} 4 ${q[1] - 64} 4.4 Q${q[1] - 68} 0 ${q[1] - 64} -4.8Z" fill="#FBDCD2" stroke="${l}" stroke-width=".8"/><path d="M16 -5 q2 5 0 10M20 -5 q2 5 0 10${w > .3 ? 'M13 -5 q2 5 0 10M24 -5 q2 5 0 10' : ''}" fill="none" stroke="${l}" stroke-width=".9" opacity=".5"/></g>`;
        return `<g transform="translate(${dir > 0 ? -70 : 70} ${y}) scale(${dir * z} ${z}) rotate(${rot})"><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${light(S, .48)}"/><stop offset=".5" stop-color="${S}"/><stop offset="1" stop-color="${mix(S, '#B8645E', .45)}"/></linearGradient>
          ${F.map(fg).join('')}<path d="M-210 -24 C-120 -22 -60 -24 -40 -27 C-10 -33 30 -32 50 -27 C58 -10 58 14 48 28 C20 36 -20 34 -42 28 C-80 24 -140 26 -210 30Z" fill="url(#${id})" stroke="${l}" stroke-width="1.4"/>
          <path d="M-30 -26 C-8 -46 28 -50 50 -46 C62 -42 60 -32 48 -31 C28 -32 12 -24 0 -16Z" fill="url(#${id})" stroke="${l}" stroke-width="1.3"/>
          <g fill="none" stroke="${l}" stroke-width="1" opacity="${.22 + w * .4}"><path d="M44 -19 q5 4 0 9M46 -6 q5 4 0 8M46 7 q5 4 0 8M42 19 q4 3 0 7"/></g>
          ${w > .25 ? `<g fill="none" stroke="#75859B" stroke-width="2.4" opacity="${n(w * .42)}" stroke-linecap="round"><path d="M-70 4 C-40 -6 -10 -2 34 -16M-50 0 C-24 10 4 4 38 6M-30 8 C-6 18 12 14 34 20"/></g><g fill="none" stroke="${l}" stroke-width=".9" opacity="${n(w * .6)}"><path d="M-46 -22 q6 12 2 26M-54 -20 q6 14 2 34M-14 -26 Q10 -20 36 -26M-10 26 Q14 22 36 28M-20 -10 Q0 -14 20 -10"/></g><g fill="#A9745A" opacity="${n(w * .42)}"><ellipse cx="-20" cy="14" rx="4" ry="2.6"/><ellipse cx="6" cy="-4" rx="3" ry="2"/><ellipse cx="-44" cy="-8" rx="3.4" ry="2.4"/><ellipse cx="22" cy="14" rx="2.4" ry="1.8"/></g>` : ''}</g>`;
      };
      return mk(+c.a, 1, 22, -5, c.ra) + mk(+c.b, -1, -12, -9, c.rb);
    },
  };

  /* ---------- Bối cảnh: [hình, nguồn sáng {x,y,r,c,o}, sắc không khí [màu, đậm], hướng sáng] ---------- */
  const R = (x, y, w, h, f, e = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" ${e}/>`;
  const G = (id, a, b, c) => `<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/>${c ? `<stop offset=".55" stop-color="${b}"/><stop offset="1" stop-color="${c}"/>` : `<stop offset="1" stop-color="${b}"/>`}</linearGradient>`;
  const ink = 'stroke="#4A3038" stroke-width="1.2"';
  const curtain = (x, w, h, c, d) => `<path d="M${x} 10 H${x + w} C${x + w - 4 * d} ${h * .4} ${x + w + 6 * d} ${h * .7} ${x + w - 2} ${h} H${x + 2} C${x - 5 * d} ${h * .7} ${x + 5 * d} ${h * .4} ${x} 10Z" fill="${c}" ${ink}/>${[.25, .5, .75].map(q => `<path d="M${x + w * q} 12 C${x + w * q - 4} ${h * .4} ${x + w * q + 5} ${h * .7} ${x + w * q} ${h - 2}" fill="none" stroke="${dark(c, .35)}" stroke-width="1.4" opacity=".45"/>`).join('')}`;
  const win = (x, y, w, h, sky, o = '') => `<g>${R(x - 6, y - 6, w + 12, h + 12, '#8A5F48', ink)}${R(x, y, w, h, sky)}${o}<path d="M${x + w / 2} ${y} V${y + h}M${x} ${y + h * .42} H${x + w}" stroke="#8A5F48" stroke-width="5"/><path d="M${x - 10} ${y + h + 8} H${x + w + 10}" stroke="#6E4938" stroke-width="7"/></g>`;
  const roofs = (y, c) => `<path d="M0 ${y} l30 -16 l34 14 v-22 h44 v18 l36 -18 l40 20 v-30 h38 v26 l40 -16 l44 18 v-24 h46 v20 l48 -12 V300 H0Z" fill="${c}"/>`;
  const floorT = (y, a, b) => { const id = 'g' + (++uid); return G(id, a, b) + R(0, y, 400, 300 - y, `url(#${id})`) + `<path d="${[-5, -3.4, -2.2, -1.2, -.4, .4, 1.2, 2.2, 3.4, 5].map(q => `M${n(200 + q * 46)} ${y} L${n(200 + q * 130)} 300`).join('')}${[.16, .4, .74].map(q => `M0 ${n(y + (300 - y) * q)} H400`).join('')}" stroke="${dark(b, .3)}" stroke-width="1" opacity=".35"/><path d="M0 ${y} H400" stroke="#4A3038" stroke-width="1.4"/>`; };
  const stars = (N, y) => Array.from({ length: N }, (_, i) => `<circle class="${i % 3 ? '' : 'tw'}" cx="${(i * 83 + 17) % 400}" cy="${(i * 47 + 9) % y}" r="${i % 4 ? .9 : 1.5}" fill="#FFF3CF"/>`).join('');
  const tree = (x, y, s, c) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-5 0 C-3 -30 -8 -44 -14 -60 M0 0 C2 -30 4 -50 12 -66M-2 -26 Q10 -40 22 -44" stroke="#6B4A3A" stroke-width="8" fill="none" stroke-linecap="round"/>${[[-26, -76, 26], [14, -88, 32], [-6, -104, 28], [34, -62, 20], [-38, -58, 17]].map(([a, b, r], i) => `<circle cx="${a}" cy="${b}" r="${r}" fill="${i % 2 ? c : dark(c, .14)}"/><circle cx="${a - r * .3}" cy="${b - r * .3}" r="${n(r * .55)}" fill="${light(c, .28)}" opacity=".6"/>`).join('')}</g>`;
  const leaves = c => Array.from({ length: 10 }, (_, i) => `<path class="leaf" style="--i:${i % 5}" d="M${(i * 71 + 20) % 400} ${(i * 53 + 20) % 210} q6 -5 10 0 q-5 5 -10 0z" fill="${c}" opacity=".8"/>`).join('');
  const rain = N => `<g class="rain" stroke="#E9F3FB" stroke-width="1.3" stroke-linecap="round" opacity=".62">${Array.from({ length: N }, (_, i) => `<path d="M${(i * 61) % 420} ${(i * 97) % 310 - 16} l-5 ${12 + i % 8}"/>`).join('')}</g>`;
  const cab = (x, y, w, h, c) => R(x, y, w, h, c, ink) + `<path d="M${x + w / 2} ${y} V${y + h}" stroke="#4A3038" stroke-width="1.2"/><circle cx="${x + w / 2 - 5}" cy="${y + h / 2}" r="1.8" fill="#F3DDAE"/><circle cx="${x + w / 2 + 5}" cy="${y + h / 2}" r="1.8" fill="#F3DDAE"/><path d="M${x + 4} ${y + 4} H${x + w / 2 - 4} V${y + h - 4} H${x + 4}ZM${x + w / 2 + 4} ${y + 4} H${x + w - 4} V${y + h - 4} H${x + w / 2 + 4}Z" fill="none" stroke="${dark(c, .28)}" stroke-width="1"/>`;
  function kitchen(wall, sky, o) {
    return R(0, 0, 400, 300, wall) + win(34, 34, 104, 96, sky, o) + `<path d="M180 30 H392" stroke="#8A5F48" stroke-width="5"/>${[[200, 24, 14], [236, 30, 18], [280, 22, 13], [314, 34, 16]].map(([x, l, r]) => `<path d="M${x} 32 v${l - 8}" stroke="#4A3038" stroke-width="1.6"/><circle cx="${x}" cy="${l + 32}" r="${r}" fill="#9AA0AC" ${ink}/><path d="M${x - r * .5} ${l + 26} q${r * .4} -8 ${r} -5" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/>`).join('')}` +
      cab(344, 60, 60, 74, '#C69266') + R(0, 176, 400, 12, '#E7D5C0', ink) + [0, 80, 160, 240, 320].map(x => cab(x, 188, 80, 62, '#B67F58')).join('') +
      `<g transform="translate(292 176)"><rect x="-38" y="-8" width="76" height="8" fill="#3E3A45" ${ink}/><path d="M-24 -10 V-34 H24 V-10Z" fill="#D9DEE4" ${ink}/><path d="M-28 -35 H28" stroke="#8B93A0" stroke-width="4"/><path d="M-18 -30 V-14" stroke="#fff" stroke-width="3" opacity=".7"/></g>${floorT(250, '#CE9C7B', '#A87356')}`;
  }
  const BG = {
    plain: () => [R(0, 0, 400, 300, '#EBD6C4'), { x: 110, y: 60, r: 260, c: '#FFE9C2', o: .7 }, ['#8A5A5A', .1], -1],
    warm: () => { const id = 'g' + (++uid); return [G(id, '#F6D9BD', '#E0A78E', '#8E5A66') + R(0, 0, 400, 300, `url(#${id})`), { x: 200, y: 120, r: 240, c: '#FFF0CF', o: .75 }, ['#A0525A', .08], -1]; },
    dusk: () => { const id = 'g' + (++uid); return [G(id, '#3A3158', '#6A4A72', '#2B2342') + R(0, 0, 400, 300, `url(#${id})`), { x: 90, y: 80, r: 240, c: '#F0B58A', o: .55 }, ['#2B2350', .25], -1]; },
    bath: () => [R(0, 0, 400, 300, '#CFE0E2') + `<path d="${Array.from({ length: 12 }, (_, i) => `M${i * 36} 0 V232`).join('')}${Array.from({ length: 8 }, (_, i) => `M0 ${i * 30} H400`).join('')}" stroke="#B2CACD" stroke-width="1.4"/>` + R(226, 24, 120, 120, '#8A5F48', ink) + R(232, 30, 108, 108, '#E9F4F3') + `<path d="M244 128 L300 34M262 132 L324 34" stroke="#fff" stroke-width="7" opacity=".6"/>` + R(206, 176, 160, 14, '#F7F9FA', ink) + `<path d="M222 190 Q286 240 350 190Z" fill="#E6ECEF" ${ink}/><path d="M286 176 V160 H302" fill="none" stroke="#8B93A0" stroke-width="5"/>` + win(40, 30, 70, 66, '#FFEFCB') + floorT(236, '#A9C3C6', '#7FA0A6'), { x: 80, y: 50, r: 260, c: '#FFF0C8', o: .75 }, ['#4B6C86', .12], -1],
    room: () => [R(0, 0, 400, 300, '#F0DCC6') + win(40, 34, 130, 116, '#FFF1CF', roofs(140, '#D9B59A').replace('V300 H0Z', 'V150 H0Z').replace('M0', 'M40') .slice(0, 0) + `<circle cx="92" cy="72" r="16" fill="#FFE08E"/>${tree(150, 158, .7, '#9CBF82')}`) + curtain(18, 34, 172, '#F6E7D6', 1) + curtain(160, 34, 172, '#F6E7D6', -1) + R(236, 40, 56, 44, '#8A5F48', ink) + R(241, 45, 46, 34, '#CFE0D2') + `<circle cx="258" cy="60" r="6" fill="#E8A79B"/><circle cx="271" cy="62" r="5" fill="#6F8FB5"/><path d="M248 79 q10 -16 20 0 q8 -12 14 0z" fill="#8E7A8A"/>` + cab(306, 118, 92, 120, '#B67F58') + floorT(238, '#C99674', '#9E6C52') + `<path d="M50 238 L170 238 L260 300 H70Z" fill="#FFE9B5" opacity=".35"/>`, { x: 100, y: 80, r: 300, c: '#FFEBB8', o: .7 }, ['#8A4A52', .08], -1],
    night: () => { const id = 'g' + (++uid); return [G(id, '#3B3A63', '#57466B', '#33294B') + R(0, 0, 400, 300, `url(#${id})`) + win(44, 30, 118, 112, '#1D2347', stars(14, 120).replace(/cx="(\d+)"/g, (m, v) => `cx="${46 + v % 114}"`).replace(/cy="(\d+)"/g, (m, v) => `cy="${32 + v % 90}"`) + `<circle cx="128" cy="62" r="15" fill="#FFF2C4"/><circle cx="128" cy="62" r="26" fill="#FFF2C4" opacity=".16"/>`) + curtain(20, 36, 168, '#7C6A96', 1) + curtain(152, 36, 168, '#7C6A96', -1) + R(300, 178, 80, 70, '#6A4658', ink) + `<g transform="translate(340 178)">${PROP.lamp()}</g>` + floorT(246, '#4B3B59', '#2D2240'), { x: 340, y: 130, r: 250, c: '#FFC878', o: .72 }, ['#1E1C4A', .34], 1]; },
    hospital: () => [R(0, 0, 400, 300, '#DCE9E8') + R(0, 150, 400, 8, '#A9CBC8') + win(42, 30, 110, 92, '#F3F7EC', tree(96, 128, .6, '#A7C69A')) + `<path d="M250 0 V150" stroke="#9FB4B8" stroke-width="3"/><path d="M238 34 h24 v40 q-12 12 -24 0z" fill="#EAF6FA" ${ink}/><path d="M250 84 C250 130 290 130 300 190" fill="none" stroke="#B8CED4" stroke-width="2"/>` + curtain(318, 92, 226, '#BFDAD8', -1) + floorT(232, '#B9CBCB', '#8FA7AA'), { x: 96, y: 60, r: 270, c: '#FFF8E0', o: .7 }, ['#38667A', .12], -1],
    corridor: () => { const id = 'g' + (++uid); return [G(id, '#42506B', '#5F7186', '#2C3550') + R(0, 0, 400, 300, `url(#${id})`) + `<path d="M0 0 L150 84 V200 L0 290ZM400 0 L250 84 V200 L400 290Z" fill="#51617A" ${ink}/><path d="M150 84 H250 V200 H150Z" fill="#E9F1EC"/><path d="M172 110 H228 V200 H172Z" fill="#B9D0D3" ${ink}/><path d="M0 290 L150 200 H250 L400 290 V300 H0Z" fill="#7D8EA0"/><path d="M165 300 L190 200 H210 L235 300Z" fill="#F2F7F2" opacity=".4"/>${[[60, 40, 60], [116, 74, 30]].map(([x, y, w]) => `<path d="M${x} ${y} l${w * .5} ${w * .28}" stroke="#FFF9DA" stroke-width="5" opacity=".9"/><path d="M${400 - x} ${y} l${-w * .5} ${w * .28}" stroke="#FFF9DA" stroke-width="5" opacity=".9"/>`).join('')}<path d="M26 120 L70 130 V222 L26 246ZM330 130 L374 120 V246 L330 222Z" fill="#3F4E67" ${ink}/>`, { x: 200, y: 130, r: 210, c: '#F2F8E8', o: .6 }, ['#1E2C50', .3], 1]; },
    kitchen: () => [kitchen('#F2DDC2', '#FFF3CF', `${tree(120, 138, .62, '#A7C69A')}`), { x: 84, y: 76, r: 290, c: '#FFEDB9', o: .7 }, ['#8A4A3A', .08], -1],
    dawn: () => [kitchen('#8E7C96', '#F2B79A', `<circle cx="84" cy="118" r="20" fill="#FFE3A0"/>`), { x: 84, y: 100, r: 280, c: '#FFC79A', o: .75 }, ['#2E2C5E', .3], -1],
    knight: () => [kitchen('#6A5A78', '#1D2347', stars(8, 90).replace(/cx="(\d+)"/g, (m, v) => `cx="${36 + v % 98}"`).replace(/cy="(\d+)"/g, (m, v) => `cy="${36 + v % 84}"`)) + `<path d="M200 0 V40" stroke="#2B2330" stroke-width="2"/><path d="M180 52 Q200 26 220 52Z" fill="#E7B65C" ${ink}/><circle cx="200" cy="54" r="7" fill="#FFF3C0"/>`, { x: 200, y: 70, r: 230, c: '#FFC97A', o: .8 }, ['#1C1A44', .36], 1],
    rain: () => { const id = 'g' + (++uid); return [G(id, '#7C8CA3', '#A7B2BE', '#77838F') + R(0, 0, 400, 300, `url(#${id})`) + roofs(140, '#62718A') + `<path d="M0 60 H96 V250 H0ZM306 40 H400 V250 H306Z" fill="#7F7A88" ${ink}/><path d="M0 92 H108 L96 78 H0ZM294 84 H400 V70 H306Z" fill="#A35B4C" ${ink}/>${R(20, 112, 42, 52, '#FFDc9A'.toUpperCase(), ink)}${R(336, 104, 40, 50, '#FFDC9A', ink)}${R(30, 180, 44, 70, '#5C4A55', ink)}<path d="M0 46 Q200 90 400 34M0 54 Q210 102 400 46" stroke="#3B3B4A" stroke-width="1.4" fill="none"/>` + floorT(248, '#7B8590', '#59636F') + `<g fill="#C7D6E2" opacity=".6"><ellipse cx="110" cy="276" rx="56" ry="7"/><ellipse cx="300" cy="264" rx="44" ry="5"/></g>`, { x: 340, y: 120, r: 200, c: '#FFD795', o: .5 }, ['#25345C', .24], 1, rain(60)]; },
    school: () => { const id = 'g' + (++uid); return [G(id, '#BFE0EE', '#FDF0D6') + R(0, 0, 400, 300, `url(#${id})`) + R(70, 70, 260, 130, '#F3D58A', ink) + `<path d="M56 74 L200 30 L344 74Z" fill="#B5573F" ${ink}/>${[92, 142, 222, 272].map(x => R(x, 96, 34, 40, '#BFDDE8', ink) + `<path d="M${x + 17} 96 V136M${x} 116 H${x + 34}" stroke="#4A3038"/>`).join('')}${R(184, 126, 32, 74, '#8A5F48', ink)}<path d="M200 30 V2" stroke="#4A3038" stroke-width="2"/><path d="M200 2 h30 v18 h-30z" fill="#D8373C"/><path d="M215 5 l1.6 4 4.4 .2 -3.4 2.8 1.2 4.2 -3.8 -2.4 -3.8 2.4 1.2 -4.2 -3.4 -2.8 4.4 -.2z" fill="#FFDD4A"/>` + tree(38, 226, 1.15, '#86B474') + tree(366, 226, 1.1, '#86B474') + floorT(204, '#E2C39C', '#C49A73') + `<path d="M20 236 V150 H34 V236ZM366 236 V150 H380 V236Z" fill="#D9C0A0" ${ink}/>`, { x: 300, y: 30, r: 320, c: '#FFF1BE', o: .62 }, ['#7A5A6A', .05], 1, leaves('#E7A23F')]; },
    street: () => { const id = 'g' + (++uid); return [G(id, '#232149', '#4A3560', '#2E2444') + R(0, 0, 400, 300, `url(#${id})`) + stars(20, 80) + `<path d="M0 60 H90 V250 H0ZM90 92 H160 V250 H90ZM300 50 H400 V250 H300Z" fill="#37294E" ${ink}/>${[[14, 84], [52, 84], [14, 136], [108, 116], [322, 80], [362, 80], [322, 134]].map(([x, y], i) => R(x, y, 24, 30, i % 3 ? '#4C3C66' : '#FFCF82', ink)).join('')}<path d="M232 250 V60 Q232 42 214 42" fill="none" stroke="#1E1830" stroke-width="6"/><circle cx="210" cy="48" r="8" fill="#FFF0B8"/><path d="M210 50 L130 260 H292Z" fill="#FFDc8A".toUpperCase opacity=".0"/><path d="M210 50 L120 262 H300Z" fill="#FFDC8A" opacity=".16"/>` .replace('.toUpperCase', '') + floorT(250, '#453656', '#2A2038'), { x: 210, y: 70, r: 220, c: '#FFD083', o: .75 }, ['#171640', .34], -1]; },
    door: () => [R(0, 0, 400, 300, '#A68C9A') + R(206, 22, 124, 226, '#7B5140', ink) + R(216, 32, 104, 216, '#B8805F', ink) + `<path d="M230 48 H306 V126 H230ZM230 146 H306 V232 H230Z" fill="#A87152" stroke="#7B5140" stroke-width="2"/><circle cx="230" cy="138" r="5" fill="#F0D48C" ${ink}/><path d="M216 247 H320" stroke="#FFE3A0" stroke-width="3"/>` + R(244, 60, 50, 34, '#F7E9CF', ink) + `<text x="269" y="75" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="700" font-size="8" fill="#B4434E">GÕ CỬA</text><text x="269" y="86" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="700" font-size="8" fill="#B4434E">TRƯỚC!</text>` + R(40, 60, 50, 62, '#7B5140', ink) + R(45, 65, 40, 52, '#E5D2BC') + `<circle cx="60" cy="86" r="7" fill="#F8D5BC"/><circle cx="72" cy="92" r="5" fill="#F8D5BC"/><path d="M48 117 q12 -26 24 0 q6 -14 12 0z" fill="#E8A79B"/>` + floorT(248, '#8E6A62', '#664850'), { x: 110, y: 40, r: 260, c: '#FFD9A0', o: .62 }, ['#2E2450', .22], -1],
    bus: () => { const id = 'g' + (++uid); return [G(id, '#F0B79E', '#FBE3C2') + R(0, 0, 400, 300, `url(#${id})`) + roofs(120, '#C9958C') + `<rect x="120" y="66" width="300" height="158" rx="16" fill="#D97B4A" ${ink}/><path d="M120 150 H400 V170 H120Z" fill="#FBE7CB"/>${[140, 206, 272, 338].map(x => `<rect x="${x}" y="84" width="54" height="48" rx="6" fill="#A9CBD8" ${ink}/><path d="M${x + 8} 126 L${x + 34} 88" stroke="#fff" stroke-width="5" opacity=".5"/>`).join('')}<text x="270" y="165" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="13" fill="#A3402F">SÀI GÒN</text><circle cx="180" cy="226" r="24" fill="#2B2330"/><circle cx="180" cy="226" r="10" fill="#A9A4B2"/><circle cx="350" cy="226" r="24" fill="#2B2330"/><circle cx="350" cy="226" r="10" fill="#A9A4B2"/>` + floorT(236, '#D3A98C', '#A67A68'), { x: 40, y: 60, r: 280, c: '#FFE2A6', o: .75 }, ['#7A3A52', .12], -1]; },
    road: () => { const id = 'g' + (++uid); return [G(id, '#F09C8A', '#FBCB98', '#FCE4BB') + R(0, 0, 400, 300, `url(#${id})`) + `<circle cx="214" cy="140" r="30" fill="#FFF0B0"/><path d="M0 150 Q90 124 190 146 T400 138 V300 H0Z" fill="#B98570"/><path d="M0 172 H400 V300 H0Z" fill="#C9986F"/><path d="M196 150 H232 L360 300 H60Z" fill="#8E7077"/><path d="M213 160 L210 300" stroke="#F8E3BF" stroke-width="3" stroke-dasharray="10 12" opacity=".8"/>` + tree(58, 206, 1.1, '#8E9A62') + tree(350, 200, 1, '#8E9A62') + `<g transform="translate(213 150)"><rect x="-13" y="-18" width="26" height="22" rx="3" fill="#D97B4A" ${ink}/><rect x="-10" y="-15" width="20" height="9" fill="#FBE7CB"/><circle cx="-8" cy="5" r="3" fill="#2B2330"/><circle cx="8" cy="5" r="3" fill="#2B2330"/></g>`, { x: 214, y: 130, r: 280, c: '#FFE9AC', o: .78 }, ['#8A3A52', .14], 1, leaves('#E9B65C')]; },
    wedding: () => [R(0, 0, 400, 300, '#F6D4CB') + `<path d="M0 0 H400 V40 Q350 74 300 40 Q250 74 200 40 Q150 74 100 40 Q50 74 0 40Z" fill="#C9434C" ${ink}/><g transform="translate(200 118)"><circle r="46" fill="#C9434C" ${ink}/><circle r="39" fill="none" stroke="#F6D77A" stroke-width="2"/><text y="17" text-anchor="middle" font-size="48" font-weight="700" fill="#F6D77A" font-family="serif">囍</text></g>${[[60, 110], [340, 110]].map(([x, y]) => `<g transform="translate(${x} ${y})"><path d="M0 100 V20" stroke="#8A5F48" stroke-width="5"/>${[[-18, 8], [16, 4], [0, -14], [-8, 22], [14, 24]].map(([a, b], i) => `<circle cx="${a}" cy="${b}" r="14" fill="${i % 2 ? '#F3A7B5' : '#FDF3EE'}" ${ink}/><path d="M${a - 6} ${b} q6 -8 12 0 q-6 7 -9 1" fill="none" stroke="#C9737F" stroke-width="1.2"/>`).join('')}</g>`).join('')}` + floorT(226, '#C97F6E', '#9A5657'), { x: 200, y: 60, r: 280, c: '#FFF0C4', o: .7 }, ['#8A2A42', .08], -1],
    altar: () => [R(0, 0, 400, 300, '#B98E72') + R(96, 150, 208, 90, '#6E3F30', ink) + `<path d="M84 150 H316 V140 H84Z" fill="#8B5240" ${ink}/><path d="M110 166 H290 V226 H110Z" fill="none" stroke="#C99A45" stroke-width="2"/>${R(168, 60, 64, 78, '#C99A45', ink)}${R(174, 66, 52, 66, '#EFE4D6')}<g transform="translate(200 104) scale(.5)">${head({ expr: 'soft', turn: 0 }, look({ who: 'ngoai', age: 78 }), 2)}</g><path d="M178 132 Q180 122 200 124 Q220 122 222 132Z" fill="#6E9E96"/><g transform="translate(200 142) scale(.7)">${PROP.incense()}</g>${[124, 276].map(x => `<rect x="${x - 4}" y="112" width="8" height="28" fill="#D8373C" ${ink}/><path class="flame" d="M${x} 94 q7 10 0 17 q-7 -7 0 -17z" fill="#FFC24A"/><circle cx="${x}" cy="104" r="22" fill="#FFD98A" opacity=".3"/>`).join('')}<g transform="translate(150 140)">${[[-6, -14, '#F6C44F'], [6, -16, '#F6C44F'], [0, -24, '#F0A93C']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="7" fill="${c}" ${ink}/>`).join('')}<path d="M-5 0 V-10 H5 V0Z" fill="#4E7FB0" ${ink}/></g><g transform="translate(250 140)"><ellipse cy="-2" rx="16" ry="4" fill="#F5F7FA" ${ink}/><circle cx="-6" cy="-9" r="6" fill="#E98B3A" ${ink}/><circle cx="6" cy="-9" r="6" fill="#B5C95A" ${ink}/><circle cy="-17" r="6" fill="#D8534C" ${ink}/></g>` + floorT(240, '#8E5A4B', '#5F3A3C'), { x: 200, y: 100, r: 220, c: '#FFCC80', o: .72 }, ['#3A1E3E', .3], -1],
    balcony: () => { const id = 'g' + (++uid); return [G(id, '#E98F86', '#F8BE90', '#FCE3B4') + R(0, 0, 400, 300, `url(#${id})`) + `<circle cx="292" cy="112" r="28" fill="#FFF1B8"/><g fill="#FBD7BE" opacity=".75"><ellipse cx="90" cy="52" rx="60" ry="9"/><ellipse cx="140" cy="62" rx="44" ry="7"/><ellipse cx="330" cy="46" rx="44" ry="7"/></g>` + roofs(176, '#A96F78') + roofs(204, '#83536A') + `<path d="M0 206 H400" stroke="#5B3B46" stroke-width="6"/>${Array.from({ length: 17 }, (_, i) => `<path d="M${i * 25} 206 V262" stroke="#5B3B46" stroke-width="3"/>`).join('')}<g transform="translate(28 264)">${PROP.plant()}</g><g transform="translate(376 264) scale(.9)">${PROP.plant()}</g>` + floorT(262, '#B07A68', '#805058'), { x: 292, y: 112, r: 290, c: '#FFE7A2', o: .8 }, ['#7A2E55', .16], 1]; },
    market: () => { const id = 'g' + (++uid); return [G(id, '#F6E2C0', '#EBC39B') + R(0, 0, 400, 300, `url(#${id})`) + `<path d="M0 0 H400 V50 ${Array.from({ length: 10 }, (_, i) => `q-20 18 -40 0`).join(' ')}Z" fill="#5E93A8" ${ink}/>${Array.from({ length: 5 }, (_, i) => `<path d="M${i * 80} 0 H${i * 80 + 40} V50 q-20 18 -40 0Z" fill="#F4E6CE"/>`).join('')}${[[50, '#D8534C'], [130, '#F29B52'], [276, '#86B474'], [352, '#F6C44F']].map(([x, c]) => `<path d="M${x - 40} 200 H${x + 40} L${x + 32} 236 H${x - 32}Z" fill="#B98055" ${ink}/>${[-26, -12, 2, 16, 28].map((a, i) => `<circle cx="${x + a}" cy="${196 - (i % 2) * 8}" r="11" fill="${i % 2 ? light(c, .18) : c}" ${ink}/>`).join('')}`).join('')}${[70, 200, 330].map(x => `<path d="M${x} 60 V92" stroke="#4A3038" stroke-width="1.4"/><circle cx="${x}" cy="97" r="6" fill="#FFF3C0"/>`).join('')}` + floorT(236, '#C2977A', '#94695A'), { x: 200, y: 70, r: 290, c: '#FFF0BE', o: .6 }, ['#7A4A3A', .08], -1]; },
    toys: () => [R(0, 0, 400, 300, '#F3DFC9') + [70, 130].map((y, r) => `<path d="M16 ${y} H384" stroke="#8A5F48" stroke-width="6"/>${Array.from({ length: 5 }, (_, i) => `<g transform="translate(${58 + i * 72} ${y - 3}) scale(.78)">${i % 2 === r ? PROP.toycar() : `<circle cx="0" cy="-17" r="17" fill="${['#4E7FB0', '#F6C44F', '#5FA777'][(i + r) % 3]}" ${ink}/><path d="M-16 -17 H16M0 -34 V0" stroke="#fff" stroke-width="3"/>`}</g>`).join('')}`).join('') + floorT(226, '#C99B80', '#9B6E5E'), { x: 200, y: 30, r: 300, c: '#FFF4CF', o: .65 }, ['#7A4A52', .06], -1],
    site: () => { const id = 'g' + (++uid); return [G(id, '#E9A878', '#F6D29A', '#F2DDB4') + R(0, 0, 400, 300, `url(#${id})`) + `<circle cx="96" cy="84" r="26" fill="#FFF1B8"/><path d="M300 0 V190M286 0 V190M286 20 L300 40 L286 60 L300 80 L286 100 L300 120 L286 140 L300 160 L286 180" stroke="#A8683A" stroke-width="3" fill="none"/><path d="M140 14 H400" stroke="#A8683A" stroke-width="5"/><path d="M170 14 V70" stroke="#4A3038" stroke-width="1.6"/><rect x="156" y="70" width="28" height="14" fill="#8B5A3C" ${ink}/><path d="M0 190 l40 -14 l36 10 v-20 h42 v16 l60 -10 l70 12 l60 -8 l92 14 V300 H0Z" fill="#C08E72"/>` + R(196, 92, 204, 144, '#B7A390', ink) + [[212, 108], [280, 108], [346, 108], [212, 172], [280, 172], [346, 172]].map(([x, y]) => R(x, y, 44, 46, '#6E5A58', ink)).join('') + `<g stroke="#8B5A34" stroke-width="5">${[190, 256, 324, 392].map(x => `<path d="M${x} 78 V250"/>`).join('')}<path d="M180 98 H400M180 162 H400M180 224 H400"/><path d="M190 224 L256 162M324 162 L256 98" stroke-width="3"/></g>` + floorT(244, '#CDA67E', '#9C7355') + `<g ${ink} fill="#B5573F">${[0, 1, 2].flatMap(r => [0, 1, 2, 3 - r].slice(0, 4 - r).map((_, i) => `<rect x="${18 + i * 24 + r * 12}" y="${236 - r * 11}" width="23" height="10.5"/>`)).join('')}</g>`, { x: 96, y: 84, r: 320, c: '#FFE2A0', o: .75 }, ['#8A4A3A', .12], -1]; },
    stage: () => { const id = 'g' + (++uid); return [G(id, '#2A1730', '#5A2440', '#2A1426') + R(0, 0, 400, 300, `url(#${id})`) + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => `<path d="M${i * 42 - 10} 0 H${i * 42 + 32} C${i * 42 + 26} 90 ${i * 42 + 38} 170 ${i * 42 + 32} 236 H${i * 42 - 10} C${i * 42 - 4} 160 ${i * 42 - 14} 90 ${i * 42 - 10} 0Z" fill="${i % 2 ? '#8E2B3E' : '#A5364A'}" stroke="#4E1526" stroke-width="1"/>`).join('') + `<path d="M200 -30 L70 262 H330Z" fill="#FFE9B0" opacity=".26"/><path d="M0 0 H400 V22 ${Array.from({ length: 8 }, () => 'q-25 22 -50 0').join(' ')}Z" fill="#C9A045" ${ink}/>` + floorT(236, '#8E5A44', '#4E2C30') + `<ellipse cx="200" cy="266" rx="120" ry="20" fill="#FFE3A0" opacity=".35"/><g fill="#FFD98A">${[30, 90, 150, 250, 310, 370].map((x, i) => `<circle class="tw" cx="${x}" cy="${50 + (i % 2) * 10}" r="3.4"/>`).join('')}</g><g transform="translate(316 238)"><path d="M0 24 V-96" stroke="#2B2330" stroke-width="3"/><ellipse cx="0" cy="-102" rx="6" ry="9" fill="#B9B6C0" ${ink}/><path d="M-14 26 H14" stroke="#2B2330" stroke-width="4"/></g>`, { x: 200, y: 60, r: 250, c: '#FFE2A4', o: .9 }, ['#3A0E2E', .28], -1]; },
    depot: () => { const id = 'g' + (++uid); return [G(id, '#1B2140', '#33375A', '#232339') + R(0, 0, 400, 300, `url(#${id})`) + stars(14, 60) + `<path d="M0 96 H150 V250 H0Z" fill="#2E3350" ${ink}/><path d="M0 96 H150 l-10 -16 H0Z" fill="#454B70" ${ink}/><path d="M14 130 H136 V250 H14Z" fill="#1E2136" ${ink}/>${[0, 1, 2, 3, 4, 5].map(i => `<path d="M14 ${148 + i * 18} H136" stroke="#39406A"/>`).join('')}<g transform="translate(284 250)">${PROP.truckbed()}</g><circle cx="196" cy="252" r="18" fill="#17151F" ${ink}/><circle cx="372" cy="252" r="18" fill="#17151F" ${ink}/><path d="M166 250 V44 Q166 30 182 30" fill="none" stroke="#17151F" stroke-width="5"/><circle cx="187" cy="36" r="7" fill="#FFE9A8"/><path d="M187 38 L90 262 H290Z" fill="#FFD98A" opacity=".2"/>` + floorT(250, '#3E3E58', '#24233A'), { x: 187, y: 60, r: 230, c: '#FFD890', o: .85 }, ['#0F1236', .36], -1]; },
    park: () => { const id = 'g' + (++uid); return [G(id, '#CFE3E4', '#F6EBCB') + R(0, 0, 400, 300, `url(#${id})`) + roofs(150, '#C4CDC6') + `<path d="M0 182 Q200 160 400 184 V300 H0Z" fill="#A9BF84"/>` + tree(56, 214, 1.3, '#83A868') + tree(344, 210, 1.2, '#83A868') + `<path d="M110 300 Q190 220 260 196 H300 Q260 240 300 300Z" fill="#E2CBA4"/><g transform="translate(200 246) scale(1.25)">${PROP.bench()}</g>`, { x: 110, y: 40, r: 300, c: '#FFF3C0', o: .6 }, ['#5A5A4A', .12], -1, leaves('#C9B45C')]; },
    nroad: () => { const id = 'g' + (++uid); return [G(id, '#141935', '#333056', '#1E1C33') + R(0, 0, 400, 300, `url(#${id})`) + stars(26, 110) + roofs(150, '#221F3E') + `<path d="M0 176 H400 V300 H0Z" fill="#2B2844"/><path d="M186 160 H216 L380 300 H30Z" fill="#3A3650"/><path d="M201 172 L203 300" stroke="#F1DFA8" stroke-width="3" stroke-dasharray="10 12" opacity=".7"/>${[[70, 60, 1], [128, 100, .6], [330, 60, 1], [274, 100, .6]].map(([x, y, q]) => `<path d="M${x} ${180 + q * 30} V${y}" stroke="#15122A" stroke-width="${4 * q}"/><circle cx="${x}" cy="${y}" r="${7 * q}" fill="#FFE9A8"/><circle cx="${x}" cy="${y}" r="${26 * q}" fill="#FFD98A" opacity=".2"/>`).join('')}`, { x: 70, y: 70, r: 260, c: '#FFD88A', o: .6 }, ['#0E1038', .32], -1]; },
    shop: () => [R(0, 0, 400, 300, '#EFDCCB') + [60, 112, 164].map((y, r) => `<path d="M16 ${y} H384" stroke="#8A5F48" stroke-width="6"/>${Array.from({ length: 7 }, (_, i) => `<g transform="translate(${46 + i * 52} ${y - 3}) scale(.62)"><path d="M-18 0 V-17 Q-12 -20 -6 -16 Q2 -9 14 -8 Q20 -6 19 0Z" fill="${['#D8534C', '#4E7FB0', '#F6C44F', '#FDFDFD', '#5FA777', '#8C6BB0', '#F3A7B5'][(i + r * 3) % 7]}" ${ink}/></g>`).join('')}`).join('') + floorT(226, '#C99B80', '#9B6E5E'), { x: 200, y: 30, r: 300, c: '#FFF4CF', o: .6 }, ['#7A4A52', .08], -1],
    desk: () => { const b = BG.night(); return [b[0] + R(180, 196, 220, 10, '#8B5A3C', ink) + `<g transform="translate(250 196)">${['#D8534C', '#4E7FB0', '#F6C44F', '#5FA777'].map((c, i) => R(-30 + i * 2, -9 - i * 9, 62 - i * 5, 9, c, ink)).join('')}</g>`, b[1], b[2], b[3]]; },
    field: () => { const id = 'g' + (++uid); return [G(id, '#BFE0EA', '#FCEBC6') + R(0, 0, 400, 300, `url(#${id})`) + `<path d="M0 160 Q110 120 220 150 T400 140 V300 H0Z" fill="#A9C684"/><path d="M0 190 Q200 164 400 192 V300 H0Z" fill="#D7C66E"/>${Array.from({ length: 60 }, (_, i) => `<path d="M${(i * 37) % 410} ${208 + (i * 29) % 92} q${i % 2 ? 3 : -3} -10 ${i % 2 ? 7 : -5} -17" stroke="${i % 3 ? '#B59F45' : '#EBDD93'}" stroke-width="1.8" fill="none"/>`).join('')}` + tree(350, 176, .9, '#7FA868'), { x: 70, y: 50, r: 320, c: '#FFF3BC', o: .68 }, ['#7A5A3A', .05], -1, leaves('#F1DC8A')]; },
  };

  /* ---------- Dựng khung ---------- */
  function sceneSVG(p) {
    const name = String(p.bg || 'plain'), old = /^old-/.test(name), B = (BG[name.replace(/^old-/, '')] || BG.plain)();
    const [b, lt, amb, lx, front] = B, s = p.s || 1.9, id = 's' + (++uid), blur = clamp((s - 1.5) * .95, 0, 3.4), z = 1 + clamp((s - 1.5) * .13, 0, .38);
    const sil = p.sil, Y = c => 162 + (p.ch == null ? 118 : p.ch) * s;
    const bodies = [], overs = [], top = [];
    (p.chars || []).forEach(c => {
      if (c.who === 'prop') { top.push([c, `<g transform="translate(${c.x} ${c.y}) scale(${c.s || 1}) rotate(${c.rot || 0})">${PROP[c.name]()}</g>`]); return; }
      if (c.who === 'art') { bodies.push(`<g class="chr" style="--d:0s"><g transform="translate(${c.x} ${c.y}) scale(${c.s || 1})">${ART[c.name](c)}</g></g>`); return; }
      const L = look(c), sc = s * (c.s || 1), cc = { ...c, lx: c.lx || lx };
      let x = c.x, y = c.y, f;
      if (c.lie) { f = [lying(cc, sc), '']; }
      else { const dr = c.sit ? .44 : c.kneel ? .25 : c.chair ? .18 : 0; if (y == null) y = Y(c) + (dr * L.h * sc - (+c.up || 0) * s); cc._x = x; cc._y = y; if (c.flip) { for (const k of ['lh', 'rh']) if (cc[k]) { const q = cc[k].split(':').map(Number); cc[k] = [2 * x - q[0], q[1], ...(q[2] != null ? [q[2]] : [])].join(':'); } } f = figure(cc, sc); }
      const wrap = (i, d) => `<g transform="translate(${n(x)} ${n(y)}) scale(${n((c.flip ? -1 : 1) * sc * 1000) / 1000} ${n(sc * 1000) / 1000})${c.lean ? ` rotate(${c.lean} 0 ${n(-L.h * .4)})` : ''}"><g class="chr" data-id="${c.who}" style="--d:${d}s"><g class="${c.shake ? 'tremble' : 'bob'}" style="--b:${(bodies.length * .9) % 3}s">${i}</g></g></g>`;
      const d = n(bodies.length * .15);
      bodies.push(wrap(f[0], d)); if (f[1]) overs.push(wrap(f[1], d));
    });
    const lies = (p.chars || []).filter(c => c.lie), by = Math.max(...lies.map(c => c.y + look(c).hh * s * .42), 0), bed = lies.length ? `<path d="M-10 ${n(by)} H410 V310 H-10Z" fill="#EADFE4" ${ln}/><path d="M-10 ${n(by + 16)} H410" stroke="#B9A3B2" stroke-width="1.4"/><path d="M40 ${n(by + 2)} q10 8 4 14M150 ${n(by + 2)} q-8 8 2 14M300 ${n(by + 2)} q8 8 -2 14" stroke="#B9A3B2" fill="none"/><path d="M-10 ${n(by + 34)} H410 V310 H-10Z" fill="#8B5A3C" ${ln}/>` : '';
    const propBack = bed + top.filter(q => q[0].back).map(q => q[1]).join(''), propF = top.filter(q => !q[0].back).map(q => `<g class="chr" style="--d:.2s">${q[1]}</g>`).join('');
    const rim = `<filter id="${id}r" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">${sil ? `<feFlood flood-color="${name.match(/night|dusk|street|knight|corridor|depot|stage|nroad/) ? '#17142F' : '#4B2740'}" result="k"/><feComposite in="k" in2="SourceAlpha" operator="in" result="kk"/><feMerge result="src"><feMergeNode in="SourceGraphic"/><feMergeNode in="kk"/></feMerge>`.replace('<feMergeNode in="kk"/>', '<feMergeNode in="kk"/>') : '<feOffset in="SourceGraphic" dx="0" dy="0" result="src"/>'}<feOffset in="SourceAlpha" dx="${-lx * 1.5}" dy="1.3" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feFlood flood-color="${light(lt.c, .3)}" flood-opacity="${sil ? .95 : .62}"/><feComposite in2="e" operator="in" result="rim"/><feMerge><feMergeNode in="src"/><feMergeNode in="rim"/></feMerge></filter>`;
    const film = old ? R(0, 0, 400, 300, '#E0A35A', 'opacity=".2"') : '';
    return `<svg class="scene${old ? ' old' : ''}" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>${rim}<filter id="${id}b" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="${n(blur)}"/></filter><radialGradient id="${id}l" gradientUnits="userSpaceOnUse" cx="${lt.x}" cy="${lt.y}" r="${lt.r}"><stop offset="0" stop-color="${lt.c}" stop-opacity="${lt.o}"/><stop offset=".5" stop-color="${lt.c}" stop-opacity="${n(lt.o * .28)}"/><stop offset="1" stop-color="${lt.c}" stop-opacity="0"/></radialGradient><radialGradient id="${id}v" cx=".5" cy=".46" r=".76"><stop offset=".55" stop-color="#1E1030" stop-opacity="0"/><stop offset="1" stop-color="#1E1030" stop-opacity=".46"/></radialGradient></defs>
      <g ${blur ? `filter="url(#${id}b)"` : ''} transform="translate(${n(200 - 200 * z)} ${n(130 - 130 * z)}) scale(${n(z * 1000) / 1000})">${b}</g><rect width="400" height="300" fill="url(#${id}l)" opacity=".75"/>${propBack}
      <g filter="url(#${id}r)">${bodies.join('')}${overs.join('')}${propF}</g>
      <rect width="400" height="300" fill="${amb[0]}" opacity="${amb[1]}" style="mix-blend-mode:multiply"/><rect width="400" height="300" fill="url(#${id}l)" style="mix-blend-mode:soft-light"/>${front || ''}
      ${s > 1.4 ? Array.from({ length: 9 }, (_, i) => `<circle class="mote" style="--i:${i}" cx="${n(clamp(lt.x + ((i * 67) % 190) - 95, 8, 392))}" cy="${n(clamp(lt.y + ((i * 43) % 150) - 40, 8, 290))}" r="${n(.7 + i % 3 * .5)}" fill="${light(lt.c, .5)}"/>`).join('') : ''}<rect width="400" height="300" fill="url(#${id}v)"/>${film}</svg>`;
  }
  function avatar(who, age) {
    const L = look({ who, age, walk: age >= 1 });
    return `<svg viewBox="-62 -70 124 124" aria-hidden="true">${head({ expr: 'smile', turn: .2, lx: -1 }, L, 2.4)}</svg>`;
  }
  window.MCCC = { sceneSVG, avatar, X, POSE, PROP, BG, ART };
})();
