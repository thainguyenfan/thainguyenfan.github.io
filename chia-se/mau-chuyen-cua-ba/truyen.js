/* Mẩu chuyện của bà (phát triển từ Mẩu chuyện bé yêu) — vẽ nhân vật, dựng khung truyện, đọc thoại bằng giọng trình duyệt.
   Mỗi bài khai báo window.STORY (do _src/build.py sinh ra). Khung truyện: 400 × 300.
   Nhân vật đặt theo điểm chân (x, y); trẻ con có thêm tuổi (age) để lớn dần qua các chặng. */
(() => {
  'use strict';
  const O = '#1E1A22';           // nét viền
  const SKIN = '#FFE4D2', CHEEK = '#FF9BA8';
  const line = 'stroke="' + O + '" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"';

  /* ---------- Mặt ---------- */
  const EXPR = {
    smile:   { eyes: 'open',  mouth: 'smile', brows: 'soft' },
    talk:    { eyes: 'open',  mouth: 'open',  brows: 'soft' },
    happy:   { eyes: 'happy', mouth: 'grin',  brows: 'soft' },
    laugh:   { eyes: 'happy', mouth: 'laugh', brows: 'up' },
    proud:   { eyes: 'happy', mouth: 'smile', brows: 'up' },
    curious: { eyes: 'up',    mouth: 'o',     brows: 'up' },
    ask:     { eyes: 'big',   mouth: 'open',  brows: 'up' },
    worried: { eyes: 'open',  mouth: 'wobble', brows: 'worried' },
    teary:   { eyes: 'teary', mouth: 'wobble', brows: 'worried' },
    cry:     { eyes: 'cry',   mouth: 'wail',  brows: 'worried' },
    deadpan: { eyes: 'flat',  mouth: 'flat',  brows: 'flat' },
    shock:   { eyes: 'wide',  mouth: 'o',     brows: 'up' },
    stern:   { eyes: 'side',  mouth: 'open',  brows: 'angry' },
    angry:   { eyes: 'open',  mouth: 'wail',  brows: 'angry' },
    sleepy:  { eyes: 'closed', mouth: 'o',    brows: 'flat' },
    sly:     { eyes: 'side',  mouth: 'smile', brows: 'up' },
    love:    { eyes: 'heart', mouth: 'grin',  brows: 'up' },
    think:   { eyes: 'up',    mouth: 'flat',  brows: 'worried' },
    sad:     { eyes: 'open',  mouth: 'sad',   brows: 'worried' },
  };

  function eye(kind, cx, cy, r) {
    const w = r, h = r * 1.18;
    const white = (rx, ry) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="#fff" ${line}/>`;
    const shine = (px, py, pr) => `<circle cx="${px - pr * .45}" cy="${py - pr * .5}" r="${pr * .38}" fill="#fff"/><circle cx="${px + pr * .4}" cy="${py + pr * .35}" r="${pr * .16}" fill="#fff"/>`;
    const pupil = (px, py, pr) => `<circle cx="${px}" cy="${py}" r="${pr}" fill="${O}"/>` + shine(px, py, pr);
    switch (kind) {
      case 'happy':  return `<path d="M${cx - w} ${cy + 3} Q${cx} ${cy - h * 1.1} ${cx + w} ${cy + 3}" fill="none" ${line} stroke-width="3.6"/>`;
      case 'closed': return `<path d="M${cx - w} ${cy} Q${cx} ${cy + h * .7} ${cx + w} ${cy}" fill="none" ${line} stroke-width="3.4"/>`;
      case 'cry':    return `<path d="M${cx - w} ${cy - 2} Q${cx} ${cy + h * .6} ${cx + w} ${cy - 2}" fill="none" ${line} stroke-width="3.4"/><path class="drip" d="M${cx - w * .4} ${cy + 6} q-3 14 1 26 h7 q-2 -12 -1 -26z" fill="#8CCBF0" stroke="#4B93C4" stroke-width="1.6"/>`;
      case 'heart':  return `<path class="pulse" d="M${cx} ${cy + r * .9} C${cx - r * 1.6} ${cy - r * .2} ${cx - r * .7} ${cy - r * 1.3} ${cx} ${cy - r * .35} C${cx + r * .7} ${cy - r * 1.3} ${cx + r * 1.6} ${cy - r * .2} ${cx} ${cy + r * .9}Z" fill="#F0627A" ${line} stroke-width="2.4"/>`;
      case 'flat':   return `<g class="blink" style="--k:${(Math.abs(cx) % 7) / 3}s">${white(w, h * .8)}<circle cx="${cx}" cy="${cy + 1}" r="${r * .38}" fill="${O}"/><path d="M${cx - w - 1} ${cy - h * .25} H${cx + w + 1}" ${line} stroke-width="3.4"/></g>`;
      case 'side':   return `<g class="blink">${white(w, h * .85)}<circle cx="${cx + w * .35}" cy="${cy + 2}" r="${r * .5}" fill="${O}"/></g>`;
      case 'wide':   return `<g class="blink">${white(w * 1.1, h * 1.1)}<circle cx="${cx}" cy="${cy}" r="${r * .32}" fill="${O}"/></g>`;
      case 'up':     return `<g class="blink">${white(w, h)}${pupil(cx + 1, cy - h * .28, r * .66)}</g>`;
      case 'big':    return `<g class="blink">${white(w * 1.05, h * 1.05)}${pupil(cx, cy + 1, r * .78)}</g>`;
      case 'teary':  return `<g>${white(w, h)}${pupil(cx, cy + 1, r * .74)}<path d="M${cx + w * .5} ${cy + h * .9} q4 7 0 11 q-4 -4 0 -11z" fill="#8CCBF0" stroke="#4B93C4" stroke-width="1.6" class="drip"/></g>`;
      default:       return `<g class="blink" style="--k:${(Math.abs(cx) % 5) / 2}s">${white(w, h)}${pupil(cx, cy + 2, r * .68)}</g>`;
    }
  }
  function brows(kind, dx, y, len) {
    const b = (x, tilt, yy = y) => `<path d="M${x - len} ${yy + tilt} Q${x} ${yy - 4} ${x + len} ${yy - tilt}" fill="none" ${line} stroke-width="3.2"/>`;
    switch (kind) {
      case 'up':      return b(-dx, 1, y - 5) + b(dx, -1, y - 5);
      case 'worried': return `<path d="M${-dx - len} ${y} L${-dx + len} ${y - 6}" ${line}/><path d="M${dx + len} ${y} L${dx - len} ${y - 6}" ${line}/>`;
      case 'angry':   return `<path d="M${-dx - len} ${y - 6} L${-dx + len} ${y + 2}" ${line} stroke-width="3.6"/><path d="M${dx + len} ${y - 6} L${dx - len} ${y + 2}" ${line} stroke-width="3.6"/>`;
      case 'flat':    return `<path d="M${-dx - len} ${y} H${-dx + len}" ${line}/><path d="M${dx - len} ${y} H${dx + len}" ${line}/>`;
      default:        return b(-dx, 2) + b(dx, -2);
    }
  }
  function mouth(kind, y, k = 1) {
    let d;
    switch (kind) {
      case 'open':   d = `<path d="M${-9 * k} ${y - 3} Q0 ${y - 6} ${9 * k} ${y - 3} Q${8 * k} ${y + 10 * k} 0 ${y + 10 * k} Q${-8 * k} ${y + 10 * k} ${-9 * k} ${y - 3}Z" fill="#B8324A" ${line} stroke-width="2.6"/><path d="M${-5 * k} ${y + 7 * k} Q0 ${y + 2 * k} ${5 * k} ${y + 7 * k}" fill="#F47C8C"/>`; break;
      case 'grin':   d = `<path d="M${-11 * k} ${y - 2} Q0 ${y + 3} ${11 * k} ${y - 2} Q${8 * k} ${y + 12 * k} 0 ${y + 12 * k} Q${-8 * k} ${y + 12 * k} ${-11 * k} ${y - 2}Z" fill="#B8324A" ${line} stroke-width="2.6"/><path d="M${-8 * k} ${y} Q0 ${y + 3} ${8 * k} ${y} L${7 * k} ${y + 3} Q0 ${y + 5} ${-7 * k} ${y + 3}Z" fill="#fff"/>`; break;
      case 'laugh':  d = `<path d="M${-14 * k} ${y - 4} H${14 * k} Q${13 * k} ${y + 16 * k} 0 ${y + 16 * k} Q${-13 * k} ${y + 16 * k} ${-14 * k} ${y - 4}Z" fill="#B8324A" ${line} stroke-width="2.6"/><path d="M${-7 * k} ${y + 12 * k} Q0 ${y + 4 * k} ${7 * k} ${y + 12 * k}" fill="#F47C8C"/>`; break;
      case 'wail':   d = `<ellipse cx="0" cy="${y + 5}" rx="${11 * k}" ry="${10 * k}" fill="#B8324A" ${line} stroke-width="2.6"/><path d="M${-6 * k} ${y + 11 * k} Q0 ${y + 6 * k} ${6 * k} ${y + 11 * k}" fill="#F47C8C"/>`; break;
      case 'o':      d = `<ellipse cx="0" cy="${y + 3}" rx="${5 * k}" ry="${6 * k}" fill="#B8324A" ${line} stroke-width="2.6"/>`; break;
      case 'wobble': d = `<path d="M${-9 * k} ${y + 4} q${3 * k} -4 ${6 * k} 0 t${6 * k} 0 t${6 * k} 0" fill="none" ${line} stroke-width="2.8"/>`; break;
      case 'sad':    d = `<path d="M${-8 * k} ${y + 7} Q0 ${y - 2} ${8 * k} ${y + 7}" fill="none" ${line} stroke-width="3"/>`; break;
      case 'flat':   d = `<path d="M${-7 * k} ${y + 2} H${7 * k}" ${line} stroke-width="2.8"/>`; break;
      default:       d = `<path d="M${-9 * k} ${y} Q0 ${y + 9 * k} ${9 * k} ${y}" fill="none" ${line} stroke-width="3"/>`;
    }
    return `<g class="mouth">${d}</g>`;
  }
  function face(expr, o) {
    const e = EXPR[expr] || EXPR.smile;
    return brows(e.brows, o.ex, o.by, o.bl) +
      eye(e.eyes, -o.ex, o.ey, o.er) + eye(e.eyes, o.ex, o.ey, o.er) +
      `<ellipse cx="${-o.cx}" cy="${o.cy}" rx="${o.er * .85}" ry="${o.er * .5}" fill="${CHEEK}" opacity=".55"/>` +
      `<ellipse cx="${o.cx}" cy="${o.cy}" rx="${o.er * .85}" ry="${o.er * .5}" fill="${CHEEK}" opacity=".55"/>` +
      mouth(e.mouth, o.my, o.mk);
  }

  /* ---------- Hiệu ứng trên đầu ---------- */
  function fx(list, r) {
    return (list || []).map(f => {
      switch (f) {
        case 'sweat':   return `<path class="drip" d="M${r * .72} ${-r * .55} q9 14 0 19 q-9 -5 0 -19z" fill="#8CCBF0" stroke="#3F86B8" stroke-width="2"/><path class="drip" style="animation-delay:.5s" d="M${r * .9} ${-r * .2} q6 9 0 12 q-6 -3 0 -12z" fill="#8CCBF0" stroke="#3F86B8" stroke-width="2"/>`;
        case 'anger':   return `<g transform="translate(${-r * .78} ${-r * .62})"><g class="pulse" stroke="#E2343B" stroke-width="4" fill="none" stroke-linecap="round"><path d="M-10 -3 q7 -1 7 -7M3 -10 q1 7 7 7M10 3 q-7 1 -7 7M-3 10 q-1 -7 -7 -7"/></g></g>`;
        case 'sparkle': return [[r * .95, -r * .75, 9], [r * 1.25, -r * .25, 6], [-r * 1.05, -r * .7, 7]].map(([x, y, s], i) =>
          `<path class="twinkle" style="animation-delay:${i * .25}s" d="M${x} ${y - s} Q${x} ${y} ${x + s} ${y} Q${x} ${y} ${x} ${y + s} Q${x} ${y} ${x - s} ${y} Q${x} ${y} ${x} ${y - s}Z" fill="#FFD43B" stroke="#E0A100" stroke-width="1.4"/>`).join('');
        case 'blush':   return `<g stroke="#F0627A" stroke-width="2" stroke-linecap="round"><path d="M${-r * .62} ${r * .3} l4 -6M${-r * .52} ${r * .3} l4 -6M${r * .42} ${r * .3} l4 -6M${r * .52} ${r * .3} l4 -6"/></g>`;
        case 'q':       return `<text class="pulse" x="${r * .85}" y="${-r * .7}" font-family="Baloo 2,system-ui" font-weight="800" font-size="34" fill="#3E7CB1" stroke="${O}" stroke-width="1.2">?</text>`;
        case 'idea':    return `<g transform="translate(${r * .95} ${-r * .95})"><g class="pulse"><circle r="11" fill="#FFE066" stroke="${O}" stroke-width="2.2"/><rect x="-5" y="10" width="10" height="7" fill="#BDB6C4" stroke="${O}" stroke-width="2"/><path d="M-18 -12 l-6 -6M18 -12 l6 -6M0 -18 v-8" stroke="#E0A100" stroke-width="2.6" stroke-linecap="round"/></g></g>`;
        case 'heart':   return `<g transform="translate(${r * .9} ${-r * .8})"><path class="pulse" d="M0 4 C-8 -4 -14 4 0 14 C14 4 8 -4 0 4Z" fill="#F0627A" stroke="${O}" stroke-width="2"/></g>`;
        case 'zzz':     return `<text class="pulse" x="${r * .7}" y="${-r * .8}" font-family="Baloo 2,system-ui" font-weight="800" font-size="24" fill="#6B5BD2">z<tspan font-size="18" dy="-10">z</tspan><tspan font-size="14" dy="-8">z</tspan></text>`;
        case 'music':   return `<text class="twinkle" x="${r * .85}" y="${-r * .7}" font-size="26" fill="#E8577E">♪</text><text class="twinkle" style="animation-delay:.4s" x="${-r * 1.15}" y="${-r * .5}" font-size="20" fill="#3E7CB1">♫</text>`;
        case 'gloom':   return `<g stroke="#6E6A86" stroke-width="2.4" opacity=".7"><path d="M${-r * .5} ${-r * 1.05} v12M${-r * .15} ${-r * 1.15} v14M${r * .2} ${-r * 1.12} v12M${r * .55} ${-r * 1.02} v12"/></g>`;
        case 'stars':   return `<g class="pulse">${[[-r * .9, -r * .9], [0, -r * 1.15], [r * .9, -r * .9]].map(([x, y]) => `<path d="M${x} ${y - 7} l2 5 5 1 -4 3 1 5 -4 -3 -4 3 1 -5 -4 -3 5 -1z" fill="#FFD43B" stroke="${O}" stroke-width="1.4"/>`).join('')}</g>`;
        default: return '';
      }
    }).join('');
  }

  /* ---------- Tay ---------- */
  function arm(x1, y1, x2, y2, sleeve, len = .45) {
    const mx = x1 + (x2 - x1) * len, my = y1 + (y2 - y1) * len;
    return `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${O}" stroke-width="15" stroke-linecap="round"/>` +
      `<path d="M${x1} ${y1} L${x2} ${y2}" stroke="${SKIN}" stroke-width="9.5" stroke-linecap="round"/>` +
      `<path d="M${x1} ${y1} L${mx} ${my}" stroke="${O}" stroke-width="17" stroke-linecap="round"/>` +
      `<path d="M${x1} ${y1} L${mx} ${my}" stroke="${sleeve}" stroke-width="11.5" stroke-linecap="round"/>` +
      `<circle cx="${x2}" cy="${y2}" r="7.5" fill="${SKIN}" ${line} stroke-width="2.6"/>`;
  }
  function arms(pose, sx, sy, len, sleeve) {
    if (pose === 'fold') {
      return `<rect x="${-sx - 4}" y="${sy + len * .32}" width="${2 * sx + 8}" height="18" rx="9" fill="${sleeve}" ${line}/>` +
        `<circle cx="${-sx * .45}" cy="${sy + len * .32 + 9}" r="7" fill="${SKIN}" ${line} stroke-width="2.4"/>` +
        `<circle cx="${sx * .45}" cy="${sy + len * .32 + 9}" r="7" fill="${SKIN}" ${line} stroke-width="2.4"/>`;
    }
    if (pose === 'hip') {
      const lx = -sx - 18, rx = sx + 18, ey = sy + len * .55;
      const fore = (a, b) => `<path d="M${a} ${ey} L${b} ${sy + len}" stroke="${O}" stroke-width="15" stroke-linecap="round"/><path d="M${a} ${ey} L${b} ${sy + len}" stroke="${SKIN}" stroke-width="9.5" stroke-linecap="round"/>`;
      return arm(-sx, sy, lx, ey, sleeve, .5) + arm(sx, sy, rx, ey, sleeve, .5) + fore(lx, -sx + 2) + fore(rx, sx - 2);
    }
    const A = { down: [[-sx - 6, sy + len], [sx + 6, sy + len]],
      wave: [[-sx - 6, sy + len], [sx + 22, sy - len * .75]],
      point: [[-sx - 6, sy + len], [sx + len * .9, sy + len * .2]],
      up: [[-sx - 22, sy - len * .75], [sx + 22, sy - len * .75]],
      hold: [[-8, sy + len * .8], [8, sy + len * .8]],
      give: [[-sx - 6, sy + len], [sx + len * .85, sy + len * .55]],
      think: [[-sx - 6, sy + len], [sx * .35, sy - len * .02]],
      call: [[-sx - 6, sy + len], [sx + 24, sy - len * .5]],
      text: [[-9, sy + len * .72], [9, sy + len * .72]],
      shrug: [[-sx - 26, sy + len * .25], [sx + 26, sy + len * .25]] }[pose] || [[-sx - 6, sy + len], [sx + 6, sy + len]];
    return arm(-sx, sy, A[0][0], A[0][1], sleeve) + arm(sx, sy, A[1][0], A[1][1], sleeve);
  }

  /* ---------- Trẻ con: Bin, Su, em Na — lớn dần theo tuổi ---------- */
  const KID = {
    bin: { girl: false, shirt: '#FFD34E', stripe: '#F29E38', bottom: '#3E7CB1', bow: null },
    su:  { girl: true,  shirt: '#F48FB1', dots: '#FFFFFF', bottom: '#D94F86', bow: '#FFD34E' },
    na:  { girl: true,  shirt: '#B9E4A8', dots: '#FFFFFF', bottom: '#F49BB8', bow: '#E8577E' },
    khoa: { girl: false, shirt: '#7FD0B0', stripe: '#5BB08E', bottom: '#3B3F4E', bow: null },
    mebe: { girl: true,  shirt: '#FFE08A', dots: '#E8577E', bottom: '#5B8FD9', bow: '#E2343B' },   // mẹ hồi nhỏ
    bobe: { girl: false, shirt: '#A9C7E8', stripe: '#7FA6D1', bottom: '#8B5E3C', bow: null },        // bố hồi nhỏ
  };
  function kidDims(a) {
    const d = a - 4;
    const r = d < 0 ? 58 : 58 - d * 1.6, L = Math.max(14, 22 + d * 7), T = Math.max(42, 50 + d * 5);
    const w = 30 + Math.max(d, -3) * 1.2, arm = Math.max(26, 36 + d * 5);
    const legTop = -(L + 6), shortsTop = legTop - 24, shirtBot = shortsTop + 4, shirtTop = shirtBot - T;
    return { r, L, T, w, arm, legTop, shortsTop, shirtBot, shirtTop, head: shirtTop - r * .9 };
  }
  function baby(c) {   // em bé quấn tã
    return `<ellipse cx="0" cy="-2" rx="44" ry="6" fill="rgba(0,0,0,.12)"/>
      <path d="M-30 -8 Q-50 -40 -20 -54 H34 Q58 -40 40 -8Z" fill="#FBD3E0" ${line}/><path d="M-6 -50 Q10 -28 -4 -10M16 -52 Q30 -30 20 -8" stroke="#F3A9C1" stroke-width="3" fill="none"/>
      <g transform="translate(-26 -52)"><circle r="26" fill="${SKIN}" ${line}/><path d="M-4 -25 q-6 -12 6 -10 q-2 4 4 8" fill="#2B211E" ${line} stroke-width="2"/>
      ${face(c.expr || 'sleepy', { ex: 10, ey: 2, er: 6, by: -8, bl: 5, cx: 16, cy: 11, my: 11, mk: .55 })}${fx(c.fx, 26)}</g>`;
  }
  function kid(c) {
    const P = KID[c.who];
    const a = c.age == null ? 4 : +c.age;
    if (c.who === 'na' && a < 1.5) return baby(c);
    const D = kidDims(a), k = D.r / 58;
    const school = c.outfit === 'school';
    const shirt = school ? '#FFFFFF' : P.shirt, bottom = school ? '#2C3E66' : P.bottom;
    const longPants = !P.girl && a >= 11;
    let legs = `<ellipse cx="-13" cy="-5" rx="12" ry="6" fill="${school ? '#3B2F2A' : '#E0533D'}" ${line}/><ellipse cx="13" cy="-5" rx="12" ry="6" fill="${school ? '#3B2F2A' : '#E0533D'}" ${line}/>`;
    if (longPants) legs += `<path d="M-23 ${D.shortsTop} L-22 -8 H-3 L0 ${D.legTop + 6} L3 -8 H22 L23 ${D.shortsTop}Z" fill="${school ? bottom : '#4A5D7A'}" ${line}/>`;
    else legs += `<rect x="-19" y="${D.legTop}" width="12" height="${D.L}" fill="${SKIN}" ${line}/><rect x="7" y="${D.legTop}" width="12" height="${D.L}" fill="${SKIN}" ${line}/>`;
    let low = '';
    if (P.girl) low = `<path d="M${-D.w + 2} ${D.shirtBot - 6} H${D.w - 2} L${D.w + 12} ${D.legTop + 8} H${-D.w - 12}Z" fill="${bottom}" ${line}/>`;
    else if (!longPants) low = `<path d="M-28 ${D.shortsTop} H28 L30 ${D.legTop + 4} H4 L0 ${D.legTop - 4} L-4 ${D.legTop + 4} H-30Z" fill="${bottom}" ${line}/>`;
    const midY = (D.shirtTop + D.shirtBot) / 2, w = D.w;
    const torso = `M${-w} ${D.shirtTop} Q${-w - 6} ${midY} ${-w} ${D.shirtBot} H${w} Q${w + 6} ${midY} ${w} ${D.shirtTop} Q0 ${D.shirtTop - 10} ${-w} ${D.shirtTop}Z`;
    let deco = '';
    if (!school && P.stripe) for (let y = D.shirtTop + 12; y < D.shirtBot - 6; y += 14) deco += `<rect x="${-w}" y="${y}" width="${2 * w}" height="6" fill="${P.stripe}"/>`;
    if (!school && P.dots) for (let y = D.shirtTop + 14, i = 0; y < D.shirtBot - 4; y += 13, i++) deco += `<circle cx="${(i % 2 ? 10 : -12)}" cy="${y}" r="3.4" fill="${P.dots}"/><circle cx="${(i % 2 ? -18 : 18)}" cy="${y + 5}" r="3" fill="${P.dots}"/>`;
    if (school) deco += `<path d="M-12 ${D.shirtTop - 3} L0 ${D.shirtTop + 10} L12 ${D.shirtTop - 3}" fill="none" stroke="${O}" stroke-width="2"/><path d="M0 ${D.shirtTop + 10} V${D.shirtBot - 2}" stroke="#C9C2CE" stroke-width="2"/>` +
      (a >= 8 ? `<path d="M-16 ${D.shirtTop} L16 ${D.shirtTop} L2 ${D.shirtTop + 34} Z" fill="#E2343B" ${line} stroke-width="2"/><circle cx="0" cy="${D.shirtTop + 4}" r="5" fill="#C92A31" stroke="${O}" stroke-width="1.6"/>` : '');
    const body = `<ellipse cx="0" cy="-2" rx="${36 + a}" ry="6" fill="rgba(0,0,0,.12)"/>${legs}${low}
      <path d="${torso}" fill="${shirt}" ${line}/>${deco}<path d="${torso}" fill="none" ${line}/>
      ${arms(c.pose, w - 4, D.shirtTop + 6, D.arm, shirt)}`;
    // tóc
    let back = '', front = '';
    const H = '#2B211E';
    if (!P.girl) {
      front = a < 7
        ? `<path d="M-57 2 Q-62 -60 0 -59 Q62 -60 57 2 Q50 -24 30 -30 Q24 -18 10 -26 Q-2 -16 -14 -28 Q-28 -18 -36 -30 Q-52 -24 -57 2Z" fill="${H}" ${line}/><path d="M-4 -58 Q-18 -86 4 -82 Q-6 -72 10 -60" fill="${H}" ${line}/>`
        : `<path d="M-57 6 Q-66 -52 -18 -64 Q4 -74 32 -62 Q64 -50 57 6 Q52 -24 40 -30 L34 -14 L24 -34 L10 -18 L-2 -36 L-16 -18 L-26 -34 L-38 -16 Q-52 -24 -57 6Z" fill="${H}" ${line}/>`;
    } else if (a < 7) {
      back = `<circle cx="-60" cy="-26" r="18" fill="${H}" ${line}/><circle cx="60" cy="-26" r="18" fill="${H}" ${line}/>`;
      front = `<path d="M-57 4 Q-62 -60 0 -59 Q62 -60 57 4 Q54 -20 42 -26 L32 -10 L22 -28 Q0 -18 -22 -28 L-32 -10 L-42 -26 Q-54 -20 -57 4Z" fill="${H}" ${line}/>
        <circle cx="-48" cy="-40" r="6" fill="${P.bow}" ${line} stroke-width="2"/><circle cx="48" cy="-40" r="6" fill="${P.bow}" ${line} stroke-width="2"/>`;
    } else {
      back = `<path d="M-52 -10 Q-66 50 -40 74 H40 Q66 50 52 -10Z" fill="${H}" ${line}/>`;
      front = `<path d="M-58 8 Q-62 -60 0 -60 Q62 -60 58 8 Q52 -30 30 -36 Q6 -22 -28 -40 Q-50 -26 -58 8Z" fill="${H}" ${line}/>
        <path d="M30 -56 l14 -10 l2 16z M30 -56 l-4 -16 l14 4z" fill="${P.bow}" ${line} stroke-width="2"/>`;
    }
    const head = `<g transform="translate(0 ${D.head}) scale(${k})">${back}
      <circle cx="-56" cy="8" r="12" fill="${SKIN}" ${line}/><circle cx="56" cy="8" r="12" fill="${SKIN}" ${line}/>
      <circle r="58" fill="${SKIN}" ${line}/>${front}
      ${c.glasses ? `<g fill="rgba(255,255,255,.2)" stroke="#2F3A52" stroke-width="3.4"><circle cx="-22" cy="6" r="17"/><circle cx="22" cy="6" r="17"/><path d="M-5 4 H5" fill="none"/></g>` : ''}
      ${face(c.expr, { ex: 22, ey: 6, er: 12 - Math.max(0, a - 6) * .35, by: -14, bl: 9, cx: 36, cy: 28, my: 30, mk: 1 })}
      ${fx(c.fx, 58)}</g>`;
    return body + head;
  }

  /* ---------- Người lớn ---------- */
  const ADULT = {
    mom:     { shirt: '#8FD3B6', pants: '#4A4E69', hair: '#3B2620', style: 'pony' },
    dad:     { shirt: '#5B8FD9', pants: '#3B3F4E', hair: '#211A17', style: 'short', collar: '#3F6FB8' },
    lan:     { shirt: '#F4A259', pants: '#5B4B3A', hair: '#2E211C', style: 'hat', dots: '#FFF1D6', hold: 'basket' },
    ba:      { shirt: '#9B7BC4', pants: '#2F2A36', hair: '#C9C4CC', style: 'bun', glasses: true, wrinkles: true, hold: 'fan', short: true, buttons: true },
    ngoai:   { shirt: '#3FA69B', pants: '#2A2530', hair: '#DAD5DE', style: 'lowbun', glasses: true, wrinkles: true, short: true, buttons: true, scarf: true, dots: '#BFE8E0' },
    mai:     { shirt: '#FFFFFF', pants: '#FFFFFF', hair: '#231A18', style: 'braids', aodai: true, slim: true },                                  // bà ngoại 16 tuổi
    sen:     { shirt: '#F58A6B', pants: '#4C6FA8', hair: '#2B1D19', style: 'bob', dots: '#FFE3A3', bell: true, slim: true },                        // bà nội 16 tuổi
    long:    { shirt: '#F4F1E6', pants: '#5A4A3E', hair: '#1F1815', style: 'lang', collar: '#E2DCC8', slim: true },                              // ông ngoại hồi trẻ
    ong:     { shirt: '#B08A62', pants: '#3B3530', hair: '#ECE9EF', style: 'bald', glasses: true, wrinkles: true, beard: true, short: true, buttons: true },
    teacher: { shirt: '#7FB7E8', pants: '#FFFFFF', hair: '#2A1E1A', style: 'long', aodai: true },
    nurse:   { shirt: '#FFFFFF', pants: '#DDEFF7', hair: '#3A2A22', style: 'pony', cross: true },
  };
  function adult(c) {
    const P = c.hair ? { ...ADULT[c.who], hair: c.hair } : ADULT[c.who];
    const k = P.short ? .9 : (P.slim ? .94 : 1);
    const sy = -190 * k + 14;
    const hem = P.aodai ? -34 : -88 * k;
    const body = `<ellipse cx="0" cy="-2" rx="44" ry="6" fill="rgba(0,0,0,.12)"/>
      <ellipse cx="-14" cy="-5" rx="14" ry="6" fill="#6B4A3A" ${line}/><ellipse cx="14" cy="-5" rx="14" ry="6" fill="#6B4A3A" ${line}/>
      <path d="M-26 ${-95 * k} L-25 -6 H-4 L0 ${-70 * k} L4 -6 H25 L26 ${-95 * k}Z" fill="${P.pants}" ${line}/>
      <path d="M-36 ${-190 * k} Q-46 ${-130 * k} ${P.aodai ? -40 : -36} ${hem} H${P.aodai ? 40 : 36} Q46 ${-130 * k} 36 ${-190 * k} Q0 ${-202 * k} -36 ${-190 * k}Z" fill="${P.shirt}" ${line}/>
      ${P.bell ? `<path d="M-25 -50 L-34 -6 H-2 L-3 -50ZM3 -50 L2 -6 H34 L25 -50Z" fill="${P.pants}" ${line}/><path d="M-25 -51 H-3M3 -51 H25" stroke="${P.pants}" stroke-width="5"/>` : ''}
      ${P.aodai ? `<path d="M-30 ${-100} L-36 ${hem}M30 ${-100} L36 ${hem}" stroke="${O}" stroke-width="2"/><path d="M-8 ${-196} V${-206}H8V${-196}" fill="${P.shirt}" ${line} stroke-width="2"/>` : ''}
      ${c.pregnant ? `<ellipse cx="4" cy="${-118 * k}" rx="34" ry="34" fill="${P.shirt}" ${line}/>` : ''}
      ${P.dots ? `<g fill="${P.dots}">${[[-18, -170], [10, -160], [-6, -135], [20, -125], [-22, -112], [4, -104], [24, -176]].map(([x, y]) => `<circle cx="${x}" cy="${y * k}" r="4"/>`).join('')}</g>` : ''}
      ${P.buttons ? `<path d="M0 ${-196 * k} V${-90 * k}" stroke="${O}" stroke-width="2" opacity=".5"/><g fill="#fff" stroke="${O}" stroke-width="1.5">${[-170, -145, -120].map(y => `<circle cx="4" cy="${y * k}" r="2.6"/>`).join('')}</g>` : ''}
      ${P.collar ? `<path d="M-16 ${-198 * k} L-2 ${-182 * k} L-6 ${-200 * k}Z M16 ${-198 * k} L2 ${-182 * k} L6 ${-200 * k}Z" fill="${P.collar}" ${line} stroke-width="2"/><path d="M0 ${-182 * k} V${-160 * k}" stroke="${O}" stroke-width="2" opacity=".5"/>` : ''}
      ${!P.buttons && !P.collar && !P.aodai ? `<path d="M-15 ${-196 * k} L0 ${-176 * k} L15 ${-196 * k}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>` : ''}
      ${P.cross ? `<path d="M18 -160 h12 M24 -166 v12" stroke="#E2343B" stroke-width="4"/>` : ''}
      <rect x="-9" y="${-206 * k}" width="18" height="14" fill="${SKIN}" ${line}/>
      ${P.scarf ? `<path d="M-26 ${-196 * k} Q0 ${-180 * k} 26 ${-196 * k} L22 ${-182 * k} Q0 ${-166 * k} -22 ${-182 * k}Z M-20 ${-182 * k} L-27 ${-134 * k} H-11 L-9 ${-176 * k}Z" fill="#fff" ${line} stroke-width="2.4"/><path d="M-18 ${-188 * k} l3 9M-8 ${-184 * k} l1 10M4 ${-183 * k} l0 10M15 ${-187 * k} l-3 10M-23 ${-160 * k} h13M-24 ${-148 * k} h13M-18 ${-176 * k} l-2 40" stroke="#2B2330" stroke-width="2"/>` : ''}`;
    const basket = P.hold === 'basket' && c.pose === 'hold';
    const hold = basket ? `<g transform="translate(0 ${-112 * k})">
        <path d="M-36 -6 Q0 -40 36 -6" fill="none" stroke="#9A6B3A" stroke-width="5"/>
        <ellipse cx="-14" cy="-8" rx="12" ry="9" fill="#5DBB63" ${line} stroke-width="2.4"/><ellipse cx="10" cy="-10" rx="13" ry="10" fill="#7FD07F" ${line} stroke-width="2.4"/>
        <path d="M18 -16 l12 -14" stroke="#E0533D" stroke-width="6" stroke-linecap="round"/>
        <path d="M-40 -4 H40 L32 24 H-32Z" fill="#D9A35B" ${line}/><path d="M-36 6 H36M-34 15 H34" stroke="#A8743A" stroke-width="2"/></g>` : '';
    const useFan = P.hold === 'fan' && (c.pose === 'down' || !c.pose);
    const fan = useFan ? `<g transform="translate(${36 + 8} ${-150 * k})"><g class="fan"><path d="M0 0 L-24 -40 Q0 -54 24 -40Z" fill="#F7E0A8" ${line}/><path d="M0 0 L-12 -46M0 0 L0 -48M0 0 L12 -46" stroke="#C8A060" stroke-width="1.6"/><path d="M0 0 V14" ${line} stroke-width="5"/></g></g>` : '';
    const armsSvg = useFan ? arm(-30, sy + 10, -40, sy + 74, P.shirt) + arm(30, sy + 10, 44, -150 * k + 10, P.shirt) : arms(c.pose, 30, sy + 10, 64, P.shirt);
    const R = 46;
    let back = '', front = '';
    switch (P.style) {
      case 'pony':
        back = `<path d="M-40 -6 Q-58 40 -30 62 Q-46 22 -24 10Z" fill="${P.hair}" ${line}/><path d="M38 -4 Q64 20 52 64 Q74 34 56 -4Z" fill="${P.hair}" ${line}/>`;
        front = `<path d="M-48 4 Q-54 -54 0 -52 Q52 -54 48 2 Q40 -28 18 -34 Q-2 -20 -24 -32 Q-42 -22 -48 4Z" fill="${P.hair}" ${line}/><rect x="36" y="-26" width="14" height="7" rx="3" fill="#FFD34E" ${line} stroke-width="2" transform="rotate(30 43 -22)"/>`; break;
      case 'long':
        back = `<path d="M-46 -10 Q-62 60 -44 92 H44 Q62 60 46 -10Z" fill="${P.hair}" ${line}/>`;
        front = `<path d="M-48 6 Q-54 -54 0 -52 Q52 -54 48 6 Q44 -24 26 -36 Q-10 -14 -40 -24 Q-46 -10 -48 6Z" fill="${P.hair}" ${line}/>`; break;
      case 'short':
        front = `<path d="M-47 2 Q-52 -56 0 -54 Q52 -56 47 2 Q44 -26 34 -30 Q10 -44 -16 -30 Q-40 -26 -47 2Z" fill="${P.hair}" ${line}/>`; break;
      case 'bald':
        front = `<path d="M-46 8 Q-50 -16 -40 -22 Q-36 -4 -38 10Z M46 8 Q50 -16 40 -22 Q36 -4 38 10Z" fill="${P.hair}" ${line} stroke-width="2.4"/><path d="M-14 -38 q6 -4 12 0" stroke="#E8BFA8" stroke-width="2" fill="none"/>`; break;
      case 'bun':
        back = `<circle cx="0" cy="-48" r="20" fill="${P.hair}" ${line}/><path d="M-12 -60 l24 8" stroke="#8B5E3C" stroke-width="3"/>`;
        front = `<path d="M-47 4 Q-52 -50 0 -48 Q52 -50 47 4 Q40 -26 0 -32 Q-40 -26 -47 4Z" fill="${P.hair}" ${line}/><path d="M-20 -40 Q0 -46 20 -40" stroke="#A8A2AC" stroke-width="2" fill="none"/>`; break;
      case 'lowbun':
        back = `<circle cx="38" cy="26" r="17" fill="${P.hair}" ${line}/><path d="M28 14 l22 20" stroke="#B0436A" stroke-width="3.4" stroke-linecap="round"/>`;
        front = `<path d="M-48 8 Q-54 -52 0 -51 Q54 -52 48 8 Q42 -20 4 -38 Q-38 -22 -48 8Z" fill="${P.hair}" ${line}/><path d="M2 -48 L4 -38M-34 -22 Q-22 -40 -4 -44M36 -22 Q24 -38 12 -43" stroke="#A8A2AC" stroke-width="2" fill="none"/>`; break;
      case 'braids':
        back = `<path d="M-40 -10 Q-52 10 -44 26 H44 Q52 10 40 -10Z" fill="${P.hair}" ${line}/>`;
        front = `<path d="M-48 8 Q-54 -54 0 -52 Q54 -54 48 8 Q46 -18 30 -28 Q14 -16 0 -32 Q-14 -16 -30 -28 Q-46 -18 -48 8Z" fill="${P.hair}" ${line}/>` +
          [-1, 1].map(d => [0, 1, 2, 3].map(i => `<ellipse cx="${d * (45 - i * 2)}" cy="${28 + i * 15}" rx="${10 - i}" ry="9" fill="${P.hair}" ${line} stroke-width="2.4"/>`).join('') + `<path d="M${d * 38} 84 l-9 -7 v13z M${d * 38} 84 l9 -7 v13z" fill="#E8577E" ${line} stroke-width="2"/><path d="M${d * 38} 88 l-4 12 h8z" fill="${P.hair}" ${line} stroke-width="2"/>`).join(''); break;
      case 'bob':
        back = `<path d="M-46 -14 Q-66 30 -50 46 Q-36 52 -30 30 H30 Q36 52 50 46 Q66 30 46 -14Z" fill="${P.hair}" ${line}/>`;
        front = `<path d="M-50 12 Q-56 -55 0 -54 Q56 -55 50 12 Q47 -8 42 -18 H-42 Q-47 -8 -50 12Z" fill="${P.hair}" ${line}/><path d="M-46 -24 Q0 -46 46 -24" stroke="#FFD34E" stroke-width="7" fill="none"/><path d="M-46 -29 Q0 -51 46 -29M-45 -19 Q0 -41 45 -19" stroke="${O}" stroke-width="1.8" fill="none"/>`; break;
      case 'lang':
        back = `<path d="M-46 -8 Q-54 22 -40 30 H40 Q54 22 46 -8Z" fill="${P.hair}" ${line}/>`;
        front = `<path d="M-49 12 Q-56 -60 4 -60 Q58 -58 49 12 Q46 -16 34 -26 Q6 -16 -14 -38 Q-20 -20 -40 -20 Q-46 -8 -49 12Z" fill="${P.hair}" ${line}/>`; break;
      case 'hat':
        front = `<path d="M-46 0 Q-48 -30 -30 -40 Q0 -48 30 -40 Q48 -30 46 0 Q36 -20 0 -24 Q-36 -20 -46 0Z" fill="${P.hair}" ${line}/>
          <path d="M-82 -22 L0 -98 L82 -22 Q0 -6 -82 -22Z" fill="#F3DCA6" ${line}/><path d="M-40 -60 Q0 -52 40 -60M-62 -40 Q0 -30 62 -40" stroke="#C9A66B" stroke-width="2" fill="none"/>
          <path d="M-40 -14 Q-44 30 -20 44M40 -14 Q44 30 20 44" stroke="#C0563F" stroke-width="2" fill="none"/>`; break;
    }
    const wr = P.wrinkles ? `<path d="M-38 -4 q4 3 8 0M30 -4 q4 3 8 0M-12 -30 q12 -4 24 0" stroke="#D6A38F" stroke-width="2" fill="none"/>` : '';
    const gl = P.glasses ? `<g fill="rgba(255,255,255,.25)" stroke="#7A5A3A" stroke-width="2.6"><circle cx="-17" cy="4" r="13"/><circle cx="17" cy="4" r="13"/><path d="M-4 3 H4M-30 2 L-44 -2M30 2 L44 -2" fill="none"/></g>` : '';
    const beard = P.beard ? `<path d="M-16 34 Q0 70 16 34 Q8 40 0 38 Q-8 40 -16 34Z" fill="${P.hair}" ${line} stroke-width="2.2"/><path d="M-16 20 Q-8 14 0 20 Q8 14 16 20 Q8 26 0 22 Q-8 26 -16 20Z" fill="${P.hair}" ${line} stroke-width="2"/>` : '';
    const isMan = P.style === 'short' || P.style === 'bald' || P.style === 'lang';
    const acc = [
      c.shades ? `<path d="M-34 -6 H-3 Q-4 14 -18 15 Q-33 14 -34 -6Z M34 -6 H3 Q4 14 18 15 Q33 14 34 -6Z" fill="#231D2B" ${line} stroke-width="2.4"/><path d="M-5 -4 H5M-34 -4 L-45 -2M34 -4 L45 -2" ${line} stroke-width="3.4"/><path d="M-28 0 l8 8M10 0 l8 8" stroke="#fff" stroke-width="2.6" opacity=".75"/>` : '',
      c.nonla ? `<path d="M-84 -20 L0 -98 L84 -20 Q0 -4 -84 -20Z" fill="#F3DCA6" ${line}/><path d="M-42 -59 Q0 -50 42 -59M-63 -39 Q0 -28 63 -39" stroke="#C9A66B" stroke-width="2" fill="none"/>` : '',
      c.flower ? `<g transform="translate(-36 -30)"><g fill="#F2557F" ${line} stroke-width="2">${[0, 72, 144, 216, 288].map(a => `<circle cx="${(Math.cos(a * Math.PI / 180) * 8).toFixed(1)}" cy="${(Math.sin(a * Math.PI / 180) * 8).toFixed(1)}" r="6.5"/>`).join('')}</g><circle r="5" fill="#FFD34E"/></g>` : '',
      c.headset ? `<path d="M-48 4 Q-52 -62 0 -62 Q52 -62 48 4" fill="none" stroke="#E8577E" stroke-width="7"/><rect x="-58" y="-6" width="16" height="28" rx="7" fill="#E8577E" ${line}/><rect x="42" y="-6" width="16" height="28" rx="7" fill="#E8577E" ${line}/>` : ''
    ].join('');
    const head = `<g transform="translate(0 ${-206 * k - 34})">${back}
      <circle cx="-45" cy="8" r="9" fill="${SKIN}" ${line}/><circle cx="45" cy="8" r="9" fill="${SKIN}" ${line}/>
      <ellipse rx="${R}" ry="${R + 2}" fill="${SKIN}" ${line}/>
      ${face(c.expr, { ex: 17, ey: 6, er: isMan ? 8 : 9, by: -12, bl: 8, cx: 28, cy: 22, my: 24, mk: .9 })}${wr}${c.shades || c.noglasses ? '' : gl}${beard}${front}${acc}
      ${fx(c.fx, R)}</g>`;
    const ph = (x, y, rot) => `<g transform="translate(${x} ${y}) rotate(${rot})"><rect x="-10" y="-34" width="20" height="36" rx="5" fill="#2B2330" ${line} stroke-width="2.4"/><rect x="-6.5" y="-29" width="13" height="25" rx="2" fill="#9FD8FF"/></g>`;
    const phone = c.pose === 'call' ? ph(55, sy - 12, 8) + `<circle cx="55" cy="${sy - 20}" r="8" fill="${SKIN}" ${line} stroke-width="2.6"/>` : c.pose === 'text' ? ph(0, sy + 60, 0) : '';
    return body + armsSvg + fan + hold + head + phone;
  }

  /* ---------- Con vật ---------- */
  function muc(c) {   // chó Mực
    const F = c.old ? '#4A4448' : '#3A3438', L = c.old ? '#8F878D' : '#5D555B';
    return `<ellipse cx="0" cy="-2" rx="52" ry="6" fill="rgba(0,0,0,.12)"/>
      <g class="${c.expr === 'sad' || c.expr === 'sleepy' ? '' : 'wag'}"><path d="M-44 -48 Q-68 -60 -62 -86 Q-56 -66 -40 -58Z" fill="${F}" ${line}/></g>
      <rect x="-36" y="-36" width="14" height="34" rx="6" fill="${F}" ${line}/><rect x="20" y="-36" width="14" height="34" rx="6" fill="${F}" ${line}/>
      <ellipse cx="-2" cy="-46" rx="48" ry="26" fill="${F}" ${line}/>
      <rect x="-22" y="-32" width="14" height="30" rx="6" fill="${L}" ${line}/><rect x="6" y="-32" width="14" height="30" rx="6" fill="${L}" ${line}/>
      <g transform="translate(42 -78)">
        <path d="M-16 -20 Q-36 -10 -26 18 Q-14 6 -8 -12Z" fill="#241F23" ${line}/>
        <circle r="28" fill="${F}" ${line}/>
        <path d="M-14 24 Q0 30 14 24" stroke="#D63B3B" stroke-width="7" fill="none"/>
        <ellipse cx="22" cy="8" rx="18" ry="13" fill="${L}" ${line}/>
        <ellipse cx="36" cy="2" rx="7" ry="5.5" fill="#0D0B0D"/>
        ${c.mouth === 'bark' ? `<path class="mouth" d="M16 14 Q28 30 38 12Z" fill="#B8324A" ${line} stroke-width="2.4"/>` : `<path class="mouth" d="M22 18 q4 14 10 2" fill="#F47C8C" ${line} stroke-width="2.4"/>`}
        ${c.expr === 'sleepy' ? `<path d="M0 -4 q7 5 14 0" fill="none" stroke="#fff" stroke-width="2.6"/>` : c.expr === 'sad' ? `<circle cx="6" cy="-6" r="7" fill="#fff" ${line} stroke-width="2.4"/><circle cx="7" cy="-3" r="4" fill="#0D0B0D"/><path d="M-2 -16 L12 -12" stroke="#8A8088" stroke-width="2.4"/>` :
          `<circle cx="6" cy="-6" r="7" fill="#fff" ${line} stroke-width="2.4"/><circle cx="8" cy="-5" r="4" fill="#0D0B0D"/><circle cx="6.5" cy="-7" r="1.4" fill="#fff"/><path d="M2 -18 Q8 -22 14 -16" stroke="#8A8088" stroke-width="2.4" fill="none"/>`}
        ${fx(c.fx, 28)}
      </g>`;
  }
  function muop(c) {  // mèo Mướp, ngồi
    const F = '#E9A45E', D = '#B86E2C';
    const eyes = c.expr === 'curious' || c.expr === 'shock' ? eye('up', -13, 0, 8) + eye('up', 13, 0, 8)
      : c.expr === 'sleepy' ? eye('closed', -13, 2, 8) + eye('closed', 13, 2, 8)
      : c.expr === 'sly' || c.expr === 'deadpan' ? eye('flat', -13, 2, 8) + eye('flat', 13, 2, 8) : eye('happy', -13, 2, 8) + eye('happy', 13, 2, 8);
    return `<g class="sway"><path d="M24 -8 Q64 -6 60 -40 Q58 -54 48 -54" fill="none" stroke="${O}" stroke-width="13" stroke-linecap="round"/><path d="M24 -8 Q64 -6 60 -40 Q58 -54 48 -54" fill="none" stroke="${F}" stroke-width="8" stroke-linecap="round"/></g>
      <path d="M-30 0 Q-36 -50 0 -58 Q36 -50 30 0Z" fill="${F}" ${line}/>
      <path d="M-20 -40 q8 4 0 10M20 -40 q-8 4 0 10M-24 -20 q8 4 0 10M24 -20 q-8 4 0 10" stroke="${D}" stroke-width="4" fill="none" stroke-linecap="round"/>
      <ellipse cx="0" cy="-22" rx="13" ry="18" fill="#FFF3E2"/>
      <ellipse cx="-14" cy="-3" rx="10" ry="6" fill="${F}" ${line}/><ellipse cx="14" cy="-3" rx="10" ry="6" fill="${F}" ${line}/>
      <g transform="translate(0 -78)">
        <path d="M-30 -6 L-30 -38 L-8 -24Z M30 -6 L30 -38 L8 -24Z" fill="${F}" ${line}/>
        <path d="M-26 -14 L-26 -30 L-15 -22Z M26 -14 L26 -30 L15 -22Z" fill="#F8B8B8"/>
        <ellipse rx="34" ry="28" fill="${F}" ${line}/>
        <path d="M-8 -26 v10M0 -27 v11M8 -26 v10" stroke="${D}" stroke-width="3.5" stroke-linecap="round"/>
        ${eyes}
        <path d="M-3 10 h6 l-3 4z" fill="#E36A7E"/>
        <g class="mouth"><path d="M-6 16 q3 4 6 0 q3 4 6 0" fill="none" stroke="${O}" stroke-width="2.2" stroke-linecap="round"/></g>
        <path d="M-14 12 H-36M-14 16 L-34 22M14 12 H36M14 16 L34 22" stroke="${O}" stroke-width="1.6"/>
        ${fx(c.fx, 30)}
      </g>`;
  }
  function kitten(c) { // mèo con
    const F = c.color || '#BFB5AA';
    return `<g transform="scale(.5)">${muop({ ...c, who: 'muop' }).replace(/#E9A45E/g, F).replace(/#B86E2C/g, '#8E8378')}</g>`;
  }
  function gecko(c) { // thạch sùng
    const F = '#D7C29E';
    return `<g transform="rotate(${c.rot || -70})">
      <path d="M-30 0 Q-58 6 -66 -10" fill="none" stroke="${O}" stroke-width="8" stroke-linecap="round"/><path d="M-30 0 Q-58 6 -66 -10" fill="none" stroke="${F}" stroke-width="4.5" stroke-linecap="round"/>
      <path d="M-18 -8 l-8 -12M-18 8 l-8 12M12 -8 l8 -12M12 8 l8 12" stroke="${O}" stroke-width="7" stroke-linecap="round"/><path d="M-18 -8 l-8 -12M-18 8 l-8 12M12 -8 l8 -12M12 8 l8 12" stroke="${F}" stroke-width="3.5" stroke-linecap="round"/>
      <ellipse cx="-6" cy="0" rx="26" ry="10" fill="${F}" ${line} stroke-width="2.6"/>
      <ellipse cx="26" cy="0" rx="12" ry="10" fill="${F}" ${line} stroke-width="2.6"/>
      <circle cx="30" cy="-6" r="3.6" fill="#fff" stroke="${O}" stroke-width="1.6"/><circle cx="30" cy="6" r="3.6" fill="#fff" stroke="${O}" stroke-width="1.6"/>
      <circle cx="31" cy="-6" r="1.8" fill="${O}"/><circle cx="31" cy="6" r="1.8" fill="${O}"/></g>`;
  }
  function mosquito(c) {
    return `<g class="buzz"><g transform="scale(${c.big ? 2.2 : 1})">
      <path d="M-4 4 l-10 14M2 6 l-2 16M6 4 l10 14" stroke="${O}" stroke-width="1.6" fill="none"/>
      <path class="wing" d="M-2 -2 Q-18 -24 -4 -20 Q0 -10 -2 -2Z" fill="rgba(200,230,255,.8)" stroke="${O}" stroke-width="1.2"/>
      <path class="wing" d="M4 -2 Q20 -24 6 -20 Q2 -10 4 -2Z" fill="rgba(200,230,255,.8)" stroke="${O}" stroke-width="1.2"/>
      <ellipse cx="0" cy="2" rx="12" ry="5" fill="#4A3F4A" stroke="${O}" stroke-width="1.4"/>
      <circle cx="13" cy="0" r="4.5" fill="#4A3F4A" stroke="${O}" stroke-width="1.4"/><path d="M17 1 l9 4" stroke="${O}" stroke-width="1.6"/>
      ${c.big ? '<circle cx="14" cy="-1" r="1.6" fill="#fff"/>' : ''}</g></g>`;
  }
  function hen(c) {   // gà mái
    return `<ellipse cx="0" cy="-2" rx="30" ry="5" fill="rgba(0,0,0,.12)"/><path d="M-6 -6 v-10M8 -6 v-10" stroke="#E8A13A" stroke-width="4"/>
      <path d="M-34 -40 Q-44 -64 -26 -60 Q-30 -50 -20 -46Z" fill="#8B5A2B" ${line} stroke-width="2.4"/>
      <ellipse cx="0" cy="-34" rx="32" ry="22" fill="#C97B3C" ${line}/><path d="M-10 -36 q10 10 22 0" stroke="#8B5A2B" stroke-width="3" fill="none"/>
      <circle cx="26" cy="-56" r="14" fill="#C97B3C" ${line}/><path d="M20 -70 q4 -8 8 0 q4 -8 8 2 q-6 4 -16 -2Z" fill="#E2343B" ${line} stroke-width="2"/>
      <path d="M38 -56 l10 4 -10 4z" fill="#F2B33D" ${line} stroke-width="2"/><circle cx="30" cy="-58" r="2.6" fill="${O}"/><path d="M36 -48 q2 8 -4 8" fill="#E2343B"/>`;
  }

  /* ---------- Đồ vật ---------- */
  const PROP = {
    bowl: `<path d="M-22 -18 L-8 -40M-14 -18 L2 -42" stroke="#8B5E3C" stroke-width="3.4" stroke-linecap="round"/><path d="M-26 -18 Q-24 2 0 2 Q24 2 26 -18Z" fill="#F7F3EA" ${line}/><path d="M-22 -18 Q0 -34 22 -18" fill="#fff" ${line} stroke-width="2.4"/><path d="M-20 -10 H20" stroke="#4E9BD8" stroke-width="3"/>`,
    fish: `<ellipse cx="0" cy="-6" rx="40" ry="8" fill="#fff" ${line}/><path d="M-22 -12 Q0 -30 22 -12 Q0 2 -22 -12Z M22 -12 l14 -10 v20z" fill="#F2A65A" ${line} stroke-width="2.4"/><circle cx="-12" cy="-14" r="2.4" fill="${O}"/>`,
    tv: `<rect x="-60" y="-96" width="120" height="78" rx="6" fill="#2B2330" ${line}/><rect x="-52" y="-88" width="104" height="62" fill="#8ED1F2"/><circle cx="-20" cy="-62" r="10" fill="#FFD34E"/><path d="M-52 -40 Q-10 -60 52 -36 V-26 H-52Z" fill="#7FCB7F"/><path d="M-20 -18 l-10 18M20 -18 l10 18" ${line}/>`,
    phone: `<rect x="-14" y="-28" width="28" height="48" rx="6" fill="#2B2330" ${line} stroke-width="2.4"/><rect x="-10" y="-22" width="20" height="34" rx="2" fill="#9FD8FF"/>`,
    tablet: `<rect x="-30" y="-24" width="60" height="44" rx="6" fill="#2B2330" ${line} stroke-width="2.4"/><rect x="-25" y="-19" width="50" height="34" rx="2" fill="#B8E1A6"/><circle cx="-6" cy="-4" r="6" fill="#E8577E"/>`,
    book: `<path d="M-30 -30 Q-14 -36 0 -28 Q14 -36 30 -30 V0 Q14 -6 0 2 Q-14 -6 -30 0Z" fill="#fff" ${line}/><path d="M0 -28 V2" ${line} stroke-width="2"/><path d="M-24 -22 H-6M-24 -15 H-6M6 -22 H24M6 -15 H24" stroke="#BDB2C8" stroke-width="2"/>`,
    notebook: `<rect x="-24" y="-34" width="48" height="34" rx="3" fill="#6FB1E8" ${line}/><rect x="-16" y="-28" width="30" height="10" rx="2" fill="#fff"/>`,
    ball: `<circle cx="0" cy="-16" r="16" fill="#fff" ${line}/><path d="M-6 -22 l6 -5 6 5 -2 7 h-8z" fill="${O}"/><path d="M-16 -16 l6 -2M16 -16 l-6 -2M-4 -1 l4 -8 4 8" stroke="${O}" stroke-width="2"/>`,
    envelope: `<rect x="-18" y="-30" width="36" height="28" rx="3" fill="#E2343B" ${line}/><path d="M-18 -30 L0 -16 L18 -30" fill="none" stroke="#FFD34E" stroke-width="2.4"/><text x="0" y="-6" text-anchor="middle" font-size="10" font-weight="800" fill="#FFD34E">福</text>`,
    lantern: `<path d="M0 -70 V-50" stroke="#8B5E3C" stroke-width="3"/><path d="M0 -50 L8 -36 L24 -34 L12 -22 L16 -6 L0 -14 L-16 -6 L-12 -22 L-24 -34 L-8 -36Z" fill="#E2343B" ${line}/><circle cx="0" cy="-26" r="4" fill="#FFD34E"/><path d="M0 -70 L30 -86" stroke="#8B5E3C" stroke-width="3"/>`,
    umbrella: `<path d="M0 -60 V-6 q0 8 -8 6" fill="none" ${line} stroke-width="3.4"/><path d="M-44 -54 Q0 -98 44 -54 Q33 -62 22 -54 Q11 -62 0 -54 Q-11 -62 -22 -54 Q-33 -62 -44 -54Z" fill="#F5B83D" ${line}/>`,
    toothbrush: `<rect x="-26" y="-6" width="40" height="7" rx="3" fill="#4FB8D8" ${line} stroke-width="2"/><rect x="10" y="-14" width="12" height="9" fill="#fff" ${line} stroke-width="2"/>`,
    veggies: `<ellipse cx="-8" cy="-14" rx="14" ry="12" fill="#5DBB63" ${line}/><ellipse cx="10" cy="-12" rx="12" ry="10" fill="#7FD07F" ${line}/><path d="M-8 -2 v-14M10 -2 v-10" stroke="#3E8E46" stroke-width="2"/>`,
    banana: `<path d="M-20 -10 Q0 4 22 -18 Q4 -6 -18 -16Z" fill="#FFD34E" ${line}/>`,
    cake: `<rect x="-30" y="-34" width="60" height="32" rx="4" fill="#FCE2EC" ${line}/><path d="M-30 -24 Q-22 -16 -15 -24 T0 -24 T15 -24 T30 -24" fill="none" stroke="#E8577E" stroke-width="3"/><rect x="-3" y="-52" width="6" height="18" fill="#7FB7E8" ${line} stroke-width="2"/><path class="pulse" d="M0 -64 q6 6 0 10 q-6 -4 0 -10z" fill="#F5B83D"/>`,
    mooncake: `<circle cx="0" cy="-14" r="16" fill="#D9973F" ${line}/><circle cx="0" cy="-14" r="9" fill="none" stroke="#A8692A" stroke-width="2"/><path d="M-4 -14 h8M0 -18 v8" stroke="#A8692A" stroke-width="2"/>`,
    watermelon: `<path d="M-28 -6 A28 28 0 0 1 28 -6Z" fill="#E8414B" ${line}/><path d="M-28 -6 A28 28 0 0 1 28 -6" fill="none" stroke="#3E8E46" stroke-width="5"/><g fill="${O}"><circle cx="-8" cy="-14" r="2"/><circle cx="6" cy="-18" r="2"/><circle cx="14" cy="-11" r="2"/></g>`,
    toycar: `<rect x="-26" y="-22" width="52" height="16" rx="5" fill="#E2343B" ${line}/><path d="M-14 -22 L-8 -34 H10 L16 -22" fill="#9FD8FF" ${line} stroke-width="2.4"/><circle cx="-14" cy="-5" r="7" fill="${O}"/><circle cx="14" cy="-5" r="7" fill="${O}"/>`,
    egg: `<ellipse cx="0" cy="-12" rx="9" ry="12" fill="#FFF7E6" ${line} stroke-width="2.4"/>`,
    cup: `<path d="M-12 -30 H12 L9 0 H-9Z" fill="#fff" ${line}/><path d="M-11 -20 H11 L9 0 H-9Z" fill="#F6F1E4"/>`,
    candy: `<ellipse cx="0" cy="-10" rx="10" ry="8" fill="#E8577E" ${line} stroke-width="2.2"/><path d="M-10 -10 l-10 -6 v12z M10 -10 l10 -6 v12z" fill="#FFD34E" ${line} stroke-width="2"/>`,
    flower: `<path d="M0 0 V-30" stroke="#3E8E46" stroke-width="4"/><g fill="#F37AA8" ${line} stroke-width="2"><circle cx="0" cy="-44" r="7"/><circle cx="-9" cy="-36" r="7"/><circle cx="9" cy="-36" r="7"/><circle cx="-6" cy="-27" r="6"/><circle cx="6" cy="-27" r="6"/></g><circle cx="0" cy="-35" r="5" fill="#FFD34E"/>`,
    broom: `<path d="M0 -90 V-26" stroke="#9A6B3A" stroke-width="5"/><path d="M-6 -26 H6 L18 0 H-18Z" fill="#E7C56C" ${line}/>`,
    slipper: `<ellipse cx="-12" cy="-4" rx="12" ry="5" fill="#4FB8D8" ${line} stroke-width="2.2"/><ellipse cx="14" cy="-4" rx="12" ry="5" fill="#4FB8D8" ${line} stroke-width="2.2"/>`,
    pot: `<rect x="-30" y="-44" width="60" height="42" rx="12" fill="#fff" ${line}/><path d="M-30 -32 H30" stroke="#E8577E" stroke-width="4"/><rect x="-8" y="-52" width="16" height="8" rx="3" fill="#E8577E" ${line} stroke-width="2"/><circle cx="14" cy="-18" r="3" fill="#7FD07F"/>`,
    fanmachine: `<path d="M0 -40 V-4" stroke="#9AA3B0" stroke-width="6"/><ellipse cx="0" cy="-2" rx="20" ry="5" fill="#9AA3B0" ${line}/><circle cx="0" cy="-58" r="26" fill="rgba(200,220,240,.6)" ${line}/><g class="fan" style="animation-duration:.15s"><path d="M0 -58 l-4 -20 8 0z M0 -58 l18 8 -4 6z M0 -58 l-16 10 -2 -8z" fill="#7FB7E8"/></g>`,
    bike: `<circle cx="-34" cy="-22" r="20" fill="none" ${line} stroke-width="4"/><circle cx="34" cy="-22" r="20" fill="none" ${line} stroke-width="4"/><path d="M-34 -22 L-8 -22 L12 -50 L34 -22 M-8 -22 L-16 -52 M12 -50 L10 -62 H22 M-22 -54 H-8" fill="none" stroke="#E2343B" stroke-width="5" stroke-linecap="round"/>`,
    moto: `<circle cx="-40" cy="-22" r="20" fill="#3A3438" ${line}/><circle cx="40" cy="-22" r="20" fill="#3A3438" ${line}/><circle cx="-40" cy="-22" r="8" fill="#BDB6C4"/><circle cx="40" cy="-22" r="8" fill="#BDB6C4"/><path d="M-50 -40 Q-20 -70 20 -52 L44 -40 L30 -22 H-30Z" fill="#E2343B" ${line}/><path d="M-30 -58 H6" stroke="${O}" stroke-width="9" stroke-linecap="round"/><path d="M40 -42 L30 -78 H44" fill="none" ${line} stroke-width="4"/>`,
    chick: `<ellipse cx="0" cy="-10" rx="11" ry="10" fill="#FFE066" ${line} stroke-width="2.2"/><circle cx="8" cy="-20" r="7" fill="#FFE066" ${line} stroke-width="2.2"/><path d="M14 -20 l6 2 -6 2z" fill="#F2B33D"/><circle cx="9" cy="-22" r="1.4" fill="${O}"/>`,
    medal: `<path d="M-8 -40 L0 -22 L8 -40" fill="none" stroke="#E2343B" stroke-width="6"/><circle cx="0" cy="-14" r="11" fill="#FFD34E" ${line}/><path d="M0 -20 l2 4 4 1 -3 3 1 4 -4 -2 -4 2 1 -4 -3 -3 4 -1z" fill="#E0A100"/>`,
    paper: `<rect x="-22" y="-30" width="44" height="30" fill="#fff" ${line} stroke-width="2.4"/><text x="8" y="-8" font-family="Baloo 2,system-ui" font-weight="800" font-size="20" fill="#E2343B">${'{{n}}'}</text><path d="M-16 -22 H0M-16 -14 H0" stroke="#BDB2C8" stroke-width="2"/>`,
    backpack: `<rect x="-22" y="-50" width="44" height="50" rx="10" fill="#E8577E" ${line}/><rect x="-14" y="-26" width="28" height="18" rx="5" fill="#F48FB1" ${line} stroke-width="2"/><path d="M-12 -50 Q0 -66 12 -50" fill="none" ${line}/>`,
    gift: `<rect x="-22" y="-34" width="44" height="34" fill="#7FB7E8" ${line}/><rect x="-26" y="-42" width="52" height="10" fill="#9CCAF0" ${line}/><path d="M0 -42 V0" stroke="#E2343B" stroke-width="6"/><path d="M0 -42 q-16 -14 -12 0 M0 -42 q16 -14 12 0" fill="none" stroke="#E2343B" stroke-width="3.4"/>`,
    banhchung: `<rect x="-24" y="-34" width="48" height="32" fill="#4E8F3A" ${line}/><path d="M-24 -18 H24M0 -34 V-2" stroke="#E7D7A0" stroke-width="3"/>`,
    mai: `<path d="M0 0 V-40 M0 -30 L-26 -70 M0 -40 L20 -84 M-14 -50 L-34 -56" stroke="#6B4A2E" stroke-width="4" fill="none"/>${[[-26, -70], [20, -84], [-34, -56], [8, -64], [-10, -82], [26, -60], [-20, -40]].map(([x, y]) => `<g transform="translate(${x} ${y})"><circle r="6" fill="#FFD43B" stroke="#E0A100" stroke-width="1.4"/><circle r="2" fill="#E0A100"/></g>`).join('')}<path d="M-20 0 H20 L14 24 H-14Z" fill="#3E7CB1" ${line} transform="translate(0 -20) scale(1 .9)"/>`,
    table: `<rect x="-150" y="-62" width="300" height="18" rx="4" fill="#B87A48" ${line}/><rect x="-150" y="-44" width="300" height="60" fill="#9A6234" ${line}/>`,
    bed: `<rect x="-130" y="-60" width="260" height="40" rx="6" fill="#F2F2F8" ${line}/><rect x="-130" y="-24" width="260" height="22" fill="#A7774B" ${line}/><ellipse cx="-90" cy="-62" rx="30" ry="12" fill="#fff" ${line}/>`,
    altar: `<rect x="-92" y="-18" width="184" height="18" fill="#8B4A2B" ${line}/><path d="M-80 0 V40M80 0 V40" stroke="#6B3820" stroke-width="10"/>
      <rect x="-32" y="-104" width="64" height="78" rx="3" fill="#C99A3C" ${line}/><rect x="-25" y="-97" width="50" height="64" fill="#E9E3D6" stroke="${O}" stroke-width="2"/>
      <path d="M-20 -33 Q-18 -50 0 -50 Q18 -50 20 -33Z" fill="#8F8A86" stroke="${O}" stroke-width="2"/><circle cx="0" cy="-66" r="14" fill="#F0D9C8" stroke="${O}" stroke-width="2"/><path d="M-15 -66 Q-16 -84 2 -84 Q17 -83 15 -66 Q8 -76 -4 -77 Q-12 -74 -15 -66Z" fill="#5B5552" stroke="${O}" stroke-width="1.6"/><path d="M-5 -60 q5 5 10 0" fill="none" stroke="${O}" stroke-width="2" stroke-linecap="round"/><circle cx="-5" cy="-67" r="1.8" fill="${O}"/><circle cx="5" cy="-67" r="1.8" fill="${O}"/>
      <path d="M48 -18 h22 l-3 -16 h-16z" fill="#4E9BD8" ${line} stroke-width="2.4"/><path d="M54 -34 V-62M59 -34 V-66M64 -34 V-62" stroke="#B4231F" stroke-width="2"/><g class="steam" fill="none" stroke="#B8B1BE" stroke-width="2.4" stroke-linecap="round"><path d="M59 -70 q-7 -9 0 -18 q7 -9 0 -18"/></g>
      <ellipse cx="-60" cy="-20" rx="22" ry="5" fill="#fff" ${line} stroke-width="2"/><g fill="#F39A2E" ${line} stroke-width="2"><circle cx="-69" cy="-28" r="8"/><circle cx="-52" cy="-28" r="8"/><circle cx="-60" cy="-40" r="8"/></g>`,
    photo: `<rect x="-30" y="-46" width="60" height="46" rx="3" fill="#fff" ${line}/><rect x="-25" y="-41" width="50" height="31" fill="#E8D3A8"/><circle cx="-9" cy="-27" r="6" fill="#8B6B4A"/><circle cx="9" cy="-27" r="6" fill="#8B6B4A"/><path d="M-19 -10 q10 -14 19 0 q9 -14 19 0z" fill="#B08A62"/>`,
    radio: `<rect x="-36" y="-44" width="72" height="42" rx="6" fill="#C9694A" ${line}/><circle cx="-17" cy="-23" r="12" fill="#3A3438" ${line} stroke-width="2.4"/><circle cx="-17" cy="-23" r="5" fill="#8C8296"/><rect x="3" y="-36" width="26" height="12" rx="2" fill="#FFF1D6" stroke="${O}" stroke-width="2"/><circle cx="9" cy="-13" r="4" fill="#FFD34E" stroke="${O}" stroke-width="2"/><circle cx="23" cy="-13" r="4" fill="#FFD34E" stroke="${O}" stroke-width="2"/><path d="M22 -44 L40 -76" stroke="${O}" stroke-width="3"/>`,
    tin: `<ellipse cx="0" cy="-6" rx="34" ry="9" fill="#234C8C" ${line}/><rect x="-34" y="-28" width="68" height="22" fill="#2F62B0"/><path d="M-34 -28 V-6M34 -28 V-6" ${line}/><ellipse cx="0" cy="-28" rx="34" ry="9" fill="#3D77CC" ${line}/><ellipse cx="0" cy="-28" rx="22" ry="5" fill="#F5D489" stroke="${O}" stroke-width="1.6"/><path d="M-30 -14 Q0 -4 30 -14" stroke="#F5D489" stroke-width="3" fill="none"/>`,
    sewing: `<circle cx="-18" cy="-8" r="9" fill="#E8577E" ${line} stroke-width="2.4"/><circle cx="0" cy="-8" r="9" fill="#F5B83D" ${line} stroke-width="2.4"/><circle cx="18" cy="-8" r="9" fill="#4FB8D8" ${line} stroke-width="2.4"/><path d="M-10 -20 L14 -34" stroke="#9AA3B0" stroke-width="3" stroke-linecap="round"/>`,
    letter: `<path d="M-28 -38 L24 -42 L28 -4 L-24 0Z" fill="#FFF3D2" ${line}/><path d="M-19 -30 L17 -33M-18 -23 L18 -26M-17 -16 L10 -18" stroke="#8A7BB0" stroke-width="2.4"/><path d="M16 -10 c-5 -6 -10 0 0 7 c10 -7 5 -13 0 -7z" fill="#E8577E"/>`,
    parcel: `<rect x="-52" y="-66" width="104" height="64" rx="4" fill="#D3A067" ${line}/><path d="M-52 -66 L-38 -82 H66 L52 -66" fill="#E0B681" ${line}/><path d="M-12 -66 V-2M12 -66 V-2" stroke="#F3E2B8" stroke-width="6"/><path d="M0 -66 V-2" stroke="#F3E2B8" stroke-width="18"/><text x="-30" y="-28" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="15" fill="#7A4A24" transform="rotate(-8 -30 -28)">MẸ</text>`,
    pillbox: `<rect x="-52" y="-24" width="104" height="22" rx="5" fill="#8FD3B6" ${line}/>${['2', '3', '4', '5', '6', '7', 'CN'].map((t, i) => `<rect x="${-49 + i * 14}" y="-21" width="13" height="16" rx="3" fill="${i % 2 ? '#fff' : '#FFF1D6'}" stroke="${O}" stroke-width="1.4"/><text x="${-42.5 + i * 14}" y="-10" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="8" fill="${O}">${t}</text>`).join('')}`,
    dentures: `<path d="M-22 -54 H22 L18 0 H-18Z" fill="#DDF2FB" fill-opacity=".85" ${line}/><path d="M-20 -40 H20 L18 -2 H-18Z" fill="#A9DCF2" opacity=".8"/><path d="M-13 -24 Q0 -38 13 -24 L11 -16 H-11Z" fill="#F2859A" ${line} stroke-width="2"/><path d="M-11 -18 h22 v6 h-22z" fill="#fff" stroke="${O}" stroke-width="1.6"/><path d="M-6 -18 v6M0 -18 v6M6 -18 v6" stroke="${O}" stroke-width="1.2"/>`,
    teapot: `<path d="M22 -26 q20 -10 22 -24" fill="none" stroke="${O}" stroke-width="11" stroke-linecap="round"/><path d="M22 -26 q20 -10 22 -24" fill="none" stroke="#9A5A3A" stroke-width="6" stroke-linecap="round"/><path d="M-24 -34 q-22 2 -18 16 q4 10 18 6" fill="none" ${line} stroke-width="5"/><ellipse cx="0" cy="-20" rx="28" ry="20" fill="#9A5A3A" ${line}/><path d="M-14 -38 Q0 -48 14 -38Z" fill="#B4714C" ${line} stroke-width="2.4"/><circle cx="0" cy="-47" r="4" fill="#B4714C" ${line} stroke-width="2"/>`,
    stool: `<rect x="-26" y="-44" width="52" height="12" rx="4" fill="#E2343B" ${line}/><path d="M-18 -32 L-24 0M18 -32 L24 0M-20 -14 H20" ${line} stroke-width="5" stroke="#B4231F"/>`,
    mirror: `<ellipse cx="0" cy="-130" rx="74" ry="104" fill="#A8743A" ${line}/><ellipse cx="0" cy="-130" rx="63" ry="92" fill="#DCEFF7" ${line} stroke-width="2"/><path d="M-40 -170 L-10 -205M-44 -140 L12 -206" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>`,
    mic: `<path d="M0 0 L-5 -30 H5Z" fill="#3A3438" ${line} stroke-width="2.4"/><circle cx="0" cy="-38" r="11" fill="#C9C2CE" ${line}/><path d="M-9 -42 H9M-10 -36 H10M-4 -48 V-28M4 -48 V-28" stroke="#8C8296" stroke-width="1.4"/>`,
    milktea: `<path d="M4 -50 L12 -74" stroke="#E8577E" stroke-width="6" stroke-linecap="round"/><path d="M-17 -48 H17 L12 0 H-12Z" fill="#D9A97C" ${line}/><path d="M-20 -54 H20 V-46 H-20Z" fill="#fff" ${line} stroke-width="2.4"/><g fill="#3A2420"><circle cx="-7" cy="-6" r="3.4"/><circle cx="1" cy="-7" r="3.4"/><circle cx="8" cy="-6" r="3.4"/><circle cx="-3" cy="-13" r="3.4"/><circle cx="5" cy="-14" r="3.4"/></g>`,
    note: `<path d="M-24 -44 H24 V-8 L14 0 H-24Z" fill="#FFE98A" ${line} stroke-width="2.4"/><path d="M-16 -34 H16M-16 -25 H16M-16 -16 H4" stroke="#B59A3A" stroke-width="2.4"/>`,
    camera: `<rect x="-26" y="-34" width="52" height="34" rx="6" fill="#3A3438" ${line}/><rect x="-10" y="-42" width="20" height="10" rx="2" fill="#3A3438" ${line} stroke-width="2"/><circle cx="0" cy="-17" r="12" fill="#9FD8FF" ${line}/><circle cx="0" cy="-17" r="5" fill="#2B2330"/><circle cx="18" cy="-27" r="3" fill="#E2343B"/>`,
    marks: `<rect x="-16" y="-240" width="32" height="240" fill="#B87A48" ${line}/>${[[-92, 'Na', '#E8577E'], [-112, 'Bin 5', '#2F6FA8'], [-138, 'Mẹ 9', '#7A1D14'], [-168, 'Bin 11', '#2F6FA8'], [-196, 'Bà', '#2F7A52']].map(([y, t, k]) => `<path d="M-16 ${y} H16" stroke="${k}" stroke-width="3.6"/><text x="22" y="${y + 5}" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="13" fill="${k}">${t}</text>`).join('')}`,
    score: `<rect x="-54" y="-74" width="108" height="72" rx="8" fill="#231D2B" ${line}/><text x="0" y="-24" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="40" fill="#FFD43B">${'{{n}}'}</text><path d="M-44 -64 h20M24 -64 h20" stroke="#E8577E" stroke-width="4"/>`,
    tooth: `<path d="M-8 -22 Q0 -26 8 -22 Q12 -10 6 0 L3 -6 L0 0 L-3 -6 L-6 0 Q-12 -10 -8 -22Z" fill="#fff" ${line} stroke-width="2"/>`,
    plant: `<path d="M-14 0 L-18 -26 H18 L14 0Z" fill="#C9694A" ${line}/><path d="M0 -26 Q-24 -60 -6 -70 Q0 -48 0 -26 Q4 -54 22 -64 Q24 -40 0 -26" fill="#5DBB63" ${line} stroke-width="2.4"/>`,
    kite: `<path d="M0 -80 L22 -50 L0 -14 L-22 -50Z" fill="#E8577E" ${line}/><path d="M0 -80 V-14M-22 -50 H22" stroke="${O}" stroke-width="2"/><path d="M0 -14 q-10 14 0 24 q10 10 0 22" fill="none" stroke="${O}" stroke-width="2"/>`,
    medicine: `<rect x="-10" y="-30" width="20" height="30" rx="4" fill="#fff" ${line} stroke-width="2.4"/><rect x="-10" y="-38" width="20" height="9" rx="2" fill="#E2343B" ${line} stroke-width="2"/><path d="M0 -20 v10M-5 -15 h10" stroke="#E2343B" stroke-width="3"/>`,
    suitcase: `<rect x="-30" y="-56" width="60" height="54" rx="8" fill="#5B8FD9" ${line}/><path d="M-10 -56 V-66 H10 V-56" fill="none" ${line}/><path d="M-30 -30 H30" stroke="#3F6FB8" stroke-width="3"/>`,
    trophy: `<path d="M-16 -50 H16 Q16 -24 0 -20 Q-16 -24 -16 -50Z" fill="#FFD43B" ${line}/><path d="M-16 -44 q-12 0 -8 10 q4 6 10 4M16 -44 q12 0 8 10 q-4 6 -10 4" fill="none" ${line} stroke-width="2.4"/><rect x="-4" y="-20" width="8" height="10" fill="#E0A100"/><rect x="-14" y="-10" width="28" height="8" fill="#8B5E3C" ${line} stroke-width="2"/>`,
  };
  function prop(c) {
    let s = PROP[c.name] || '';
    if (c.name === 'paper' || c.name === 'score') s = s.replace('{{n}}', c.text || (c.name === 'score' ? '100' : '10'));
    return s;
  }
  const DRAW = { bin: kid, su: kid, na: kid, khoa: kid, mom: adult, dad: adult, lan: adult, ba: adult, ong: adult, ngoai: adult, mai: adult, sen: adult, long: adult, mebe: kid, bobe: kid, teacher: adult, nurse: adult,
    muc, muop, kitten, gecko, mosquito, hen, prop };

  /* ---------- Bối cảnh ---------- */
  const flowers = (x, y, n, a = '#E8508A', b = '#F37AA8') => Array.from({ length: n }, (_, i) => { const t = i * 2.4, rr = 6 + (i % 3) * 5; return `<circle cx="${x + Math.cos(t) * rr * 1.6}" cy="${y + Math.sin(t) * rr}" r="${5 + (i % 2) * 2}" fill="${i % 3 ? a : b}"/>`; }).join('');
  const sky = (W, c = '#CFE8F5') => `<rect width="${W}" height="300" fill="${c}"/><g fill="#fff" opacity=".9"><ellipse cx="70" cy="34" rx="26" ry="9"/><ellipse cx="92" cy="28" rx="16" ry="9"/><ellipse cx="${W - 90}" cy="22" rx="22" ry="7"/></g>`;
  const floor = (y, c, l, step = 46) => `<rect y="${y}" width="400" height="${300 - y}" fill="${c}"/><path d="M0 ${y} H400" stroke="${O}" stroke-width="2.5"/>` + Array.from({ length: 10 }, (_, i) => `<path d="M${i * step} ${y} L${i * step - 26} 300" stroke="${l}" stroke-width="2"/>`).join('');
  const win = (x, y, w, h, glass = '#BFE0F2', frame = '#2F5E8C') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${glass}" stroke="${frame}" stroke-width="7"/>` + Array.from({ length: Math.floor(w / 20) }, (_, i) => `<path d="M${x + 12 + i * 20} ${y + 4} V${y + h - 4}" stroke="${frame}" stroke-width="3"/>`).join('');
  function bg(name) {
    const W = 400;
    switch (name) {
      case 'gate': return `${sky(W)}
        <rect y="90" width="${W}" height="170" fill="#F6D776"/><rect y="84" width="${W}" height="12" fill="#E9C25A" stroke="${O}" stroke-width="2.5"/>
        <path d="M0 140 H${W}M0 190 H${W}" stroke="#E7C463" stroke-width="2"/>
        <g transform="translate(${W * .52} 0)"><rect x="-6" y="70" width="104" height="190" fill="#3E8E7E" stroke="${O}" stroke-width="3"/>
          ${Array.from({ length: 7 }, (_, i) => `<rect x="${6 + i * 13}" y="84" width="5" height="170" fill="#2F6F62"/>`).join('')}
          <path d="M-6 120 H98M-6 200 H98" stroke="#2F6F62" stroke-width="5"/><rect x="-16" y="56" width="14" height="204" fill="#E9C25A" stroke="${O}" stroke-width="3"/><rect x="96" y="56" width="14" height="204" fill="#E9C25A" stroke="${O}" stroke-width="3"/></g>
        <g>${flowers(40, 86, 14)}${flowers(110, 80, 10)}${flowers(W - 40, 84, 12)}</g>
        <path d="M20 92 q30 -18 60 -4 q30 -20 70 0" stroke="#4E8F3A" stroke-width="5" fill="none"/>${floor(258, '#D9C7A7', '#C4AF8C', 50)}`;
      case 'porch': return `<rect width="${W}" height="300" fill="#F1E4CC"/>${win(W - 150, 40, 120, 110)}
        <path d="M${W - 158} 34 H${W - 22}" stroke="#7A5A3A" stroke-width="8" stroke-linecap="round"/>
        <rect x="24" y="64" width="62" height="40" rx="3" fill="#E85B4F" stroke="${O}" stroke-width="2.5"/><text x="55" y="90" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="12" fill="#FFD84A">LỊCH</text>
        <path d="M55 64 V56" stroke="${O}" stroke-width="2"/>${floor(236, '#C9694A', '#AE5639')}<path d="M0 266 H${W}" stroke="#AE5639" stroke-width="2"/>`;
      case 'wall': return `<rect width="${W}" height="300" fill="#CFE8F5"/>
        <g fill="#fff" opacity=".9"><ellipse cx="60" cy="40" rx="24" ry="8"/><ellipse cx="80" cy="34" rx="14" ry="8"/></g>
        <path d="M${W - 120} 130 V60 M${W - 120} 80 q-30 -20 -50 0 M${W - 120} 70 q30 -24 54 -4" stroke="#6B8E3A" stroke-width="6" fill="none"/>
        <rect y="136" width="${W}" height="164" fill="#F6D776"/><rect y="128" width="${W}" height="14" fill="#E9C25A" stroke="${O}" stroke-width="2.5"/>
        <path d="M60 170 l14 12 l-6 14M${W - 70} 220 l-10 10 l4 12" stroke="#D7B04C" stroke-width="2.4" fill="none"/>
        <g>${flowers(30, 130, 10)}${flowers(W - 120, 64, 12)}</g>
        <rect y="262" width="${W}" height="38" fill="#D9C7A7"/><path d="M0 262 H${W}" stroke="${O}" stroke-width="2.5"/>`;
      case 'kitchen': return `<rect width="${W}" height="300" fill="#F3E6CF"/>
        <rect x="20" y="22" width="170" height="70" fill="#D9A877" stroke="${O}" stroke-width="2.5"/><path d="M105 22 V92" stroke="${O}" stroke-width="2"/><circle cx="96" cy="60" r="3" fill="${O}"/><circle cx="114" cy="60" r="3" fill="${O}"/>
        <rect y="120" width="${W}" height="62" fill="#EAF4F4"/>${Array.from({ length: 13 }, (_, i) => `<path d="M${i * 32} 120 V182" stroke="#CFE0E0" stroke-width="2"/>`).join('')}<path d="M0 151 H${W}" stroke="#CFE0E0" stroke-width="2"/>
        <rect y="180" width="${W}" height="16" fill="#C98F5A" stroke="${O}" stroke-width="2.5"/><rect y="196" width="${W}" height="46" fill="#B07A48"/>
        <g transform="translate(${W - 80} 180)">${PROP.pot}</g><path d="M250 124 q-6 -18 4 -30 M262 124 q-6 -18 4 -30" stroke="#C9C2CE" stroke-width="3" fill="none" opacity=".7"/>
        ${floor(242, '#E2D3B8', '#CDBE9E')}`;
      case 'living': return `<rect width="${W}" height="300" fill="#F6EBD8"/>${win(22, 36, 100, 96, '#CDE9F7', '#7A5A3A')}
        <path d="M14 30 Q30 90 18 140 M130 30 Q114 90 126 140" stroke="#E8577E" stroke-width="14" fill="none" opacity=".75"/>
        <circle cx="${W - 60}" cy="54" r="22" fill="#fff" stroke="${O}" stroke-width="3"/><path d="M${W - 60} 54 V40 M${W - 60} 54 H${W - 50}" stroke="${O}" stroke-width="2.6" stroke-linecap="round"/>
        <rect x="${W - 190}" y="40" width="60" height="44" fill="#FCEFD9" stroke="#8B5E3C" stroke-width="5"/><circle cx="${W - 168}" cy="58" r="6" fill="#E8577E"/><circle cx="${W - 152}" cy="60" r="7" fill="#3E7CB1"/>
        <path d="M150 150 h230 v60 h-230z" fill="#6FB39C" stroke="${O}" stroke-width="2.5"/><rect x="150" y="136" width="230" height="22" rx="8" fill="#82C4AC" stroke="${O}" stroke-width="2.5"/>
        ${floor(232, '#D4A373', '#BE8C5C', 60)}`;
      case 'bedroom': return `<rect width="${W}" height="300" fill="#E8E4F5"/>${win(28, 40, 90, 80, '#CFE8F5', '#7A5A3A')}
        <rect x="180" y="40" width="210" height="160" fill="rgba(255,255,255,.55)" stroke="#BDB6D8" stroke-width="2"/>${Array.from({ length: 10 }, (_, i) => `<path d="M${190 + i * 20} 40 V200" stroke="#D4CFEA" stroke-width="1.4"/>`).join('')}
        <rect x="176" y="186" width="218" height="34" rx="4" fill="#F2F2F8" stroke="${O}" stroke-width="2.5"/><rect x="176" y="218" width="218" height="20" fill="#A7774B" stroke="${O}" stroke-width="2.5"/>
        ${floor(238, '#CDB89A', '#B9A383', 60)}`;
      case 'night': return `<rect width="${W}" height="300" fill="#2E2A4F"/>${win(28, 40, 96, 84, '#1B1838', '#4B4675')}
        <circle cx="90" cy="70" r="16" fill="#FFF3B0"/><circle cx="98" cy="64" r="14" fill="#1B1838"/><g fill="#FFF3B0"><circle cx="50" cy="60" r="2"/><circle cx="70" cy="100" r="1.6"/><circle cx="110" cy="100" r="1.6"/></g>
        <rect x="180" y="40" width="210" height="160" fill="rgba(255,255,255,.12)" stroke="#6B66A0" stroke-width="2"/>
        <rect x="176" y="186" width="218" height="34" rx="4" fill="#9C98C4" stroke="${O}" stroke-width="2.5"/><rect x="176" y="218" width="218" height="20" fill="#5B4A6E" stroke="${O}" stroke-width="2.5"/>
        <circle cx="150" cy="170" r="60" fill="#FFE9A8" opacity=".14"/><rect x="140" y="170" width="20" height="30" fill="#F5D98B" stroke="${O}" stroke-width="2"/>
        <rect y="238" width="${W}" height="62" fill="#3E3864"/><path d="M0 238 H${W}" stroke="${O}" stroke-width="2.5"/>`;
      case 'table': return `<rect width="${W}" height="300" fill="#F3E6CF"/><rect x="${W - 130}" y="30" width="96" height="120" fill="#E6D3B3" stroke="#CDB48E" stroke-width="3"/>
        <path d="M60 30 V70" stroke="${O}" stroke-width="2"/><path d="M40 70 H80 L70 92 H50Z" fill="#FFD34E" stroke="${O}" stroke-width="2.5"/>${floor(214, '#D8BE93', '#C7AA7C', 60)}`;
      case 'market': return `${sky(W, '#D9EEF8')}
        <rect x="0" y="46" width="${W}" height="30" fill="#fff" stroke="${O}" stroke-width="2.5"/>${Array.from({ length: 10 }, (_, i) => `<rect x="${i * 40}" y="46" width="20" height="30" fill="#E2343B"/>`).join('')}
        <path d="M0 76 ${Array.from({ length: 21 }, (_, i) => `Q${i * 20 + 10} 92 ${i * 20 + 20} 76`).join(' ')}" fill="#fff" stroke="${O}" stroke-width="2.5"/>
        <rect x="0" y="150" width="${W}" height="60" fill="#B07A48" stroke="${O}" stroke-width="2.5"/>
        ${[[40, '#F2A65A'], [120, '#FFD34E'], [200, '#5DBB63'], [280, '#E8414B'], [360, '#B678D6']].map(([x, c]) => `<ellipse cx="${x}" cy="150" rx="34" ry="10" fill="#D9A35B" stroke="${O}" stroke-width="2"/>` + [[-14, 0], [0, -8], [14, 0], [-6, -4], [8, -6]].map(([dx, dy]) => `<circle cx="${x + dx}" cy="${142 + dy}" r="8" fill="${c}" stroke="${O}" stroke-width="1.6"/>`).join('')).join('')}
        ${floor(250, '#C9C3BA', '#B5AEA4', 60)}`;
      case 'school': return `${sky(W)}
        <rect x="10" y="60" width="380" height="150" fill="#F6D776" stroke="${O}" stroke-width="2.5"/><rect x="0" y="50" width="400" height="16" fill="#C9694A" stroke="${O}" stroke-width="2.5"/>
        ${[30, 110, 260, 340].map(x => `<rect x="${x}" y="90" width="40" height="40" fill="#BFE0F2" stroke="#3E8E7E" stroke-width="5"/><rect x="${x}" y="150" width="40" height="40" fill="#BFE0F2" stroke="#3E8E7E" stroke-width="5"/>`).join('')}
        <rect x="178" y="120" width="44" height="90" fill="#3E8E7E" stroke="${O}" stroke-width="2.5"/>
        <rect x="160" y="70" width="80" height="20" fill="#fff" stroke="${O}" stroke-width="2"/><text x="200" y="85" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#E2343B">TRƯỜNG</text>
        <path d="M200 50 V10" stroke="${O}" stroke-width="3"/><rect x="200" y="10" width="30" height="20" fill="#E2343B" stroke="${O}" stroke-width="2"/><path d="M215 15 l2 4 4 0 -3 3 1 4 -4 -2 -4 2 1 -4 -3 -3 4 0z" fill="#FFD43B"/>
        ${floor(210, '#D9C7A7', '#C4AF8C', 50)}`;
      case 'classroom': return `<rect width="${W}" height="300" fill="#F4EBD9"/><rect x="70" y="30" width="260" height="120" fill="#2F5E4E" stroke="#8B5E3C" stroke-width="8"/>
        <path d="M100 70 q20 -14 40 0 t40 0M100 100 H200M220 70 H300M220 100 H280" stroke="#F4F1E8" stroke-width="3" fill="none" opacity=".8"/>
        <text x="200" y="22" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#C92A31">DẠY TỐT – HỌC TỐT</text>
        ${floor(230, '#D9C7A7', '#C4AF8C', 60)}<rect x="0" y="196" width="${W}" height="16" fill="#B87A48" stroke="${O}" stroke-width="2.5"/>`;
      case 'street': return `${sky(W)}
        <rect x="0" y="40" width="130" height="200" fill="#F4B6A0" stroke="${O}" stroke-width="2.5"/><rect x="130" y="70" width="120" height="170" fill="#BFD8B8" stroke="${O}" stroke-width="2.5"/><rect x="250" y="30" width="150" height="210" fill="#F6D776" stroke="${O}" stroke-width="2.5"/>
        ${[[20, 70], [80, 70], [20, 140], [80, 140], [150, 100], [200, 100], [270, 60], [340, 60], [270, 130], [340, 130]].map(([x, y]) => `<rect x="${x}" y="${y}" width="34" height="40" fill="#BFE0F2" stroke="${O}" stroke-width="2"/>`).join('')}
        <path d="M0 26 Q120 50 240 30 T400 40M0 36 Q140 60 260 40 T400 52" stroke="${O}" stroke-width="1.6" fill="none"/><rect x="236" y="20" width="8" height="220" fill="#9AA3B0" stroke="${O}" stroke-width="2"/>
        ${floor(240, '#BDB6AD', '#A69E94', 60)}`;
      case 'park': return `${sky(W)}<rect y="180" width="${W}" height="120" fill="#A8DB8F"/><path d="M0 180 H${W}" stroke="${O}" stroke-width="2.5"/>
        ${[[50, 150], [330, 140]].map(([x, y]) => `<rect x="${x - 8}" y="${y}" width="16" height="50" fill="#8B5E3C" stroke="${O}" stroke-width="2.5"/><circle cx="${x}" cy="${y - 20}" r="44" fill="#5DBB63" stroke="${O}" stroke-width="2.5"/><circle cx="${x - 20}" cy="${y - 30}" r="10" fill="#7FD07F"/>`).join('')}
        <path d="M150 190 V90 H250 V190" fill="none" stroke="#E2343B" stroke-width="7"/><path d="M180 90 V150 M220 90 V150" stroke="${O}" stroke-width="2"/><rect x="172" y="150" width="56" height="8" fill="#FFD34E" stroke="${O}" stroke-width="2"/>
        <g fill="#FFD43B">${[[100, 250], [280, 260], [360, 230]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4"/>`).join('')}</g>`;
      case 'rain': return `<rect width="${W}" height="300" fill="#A9BCCD"/><g fill="#8DA0B3"><ellipse cx="80" cy="30" rx="70" ry="24"/><ellipse cx="300" cy="24" rx="90" ry="26"/></g>
        <rect y="120" width="${W}" height="140" fill="#E8D49A"/><rect y="112" width="${W}" height="12" fill="#D4BC7C" stroke="${O}" stroke-width="2.5"/>
        ${floor(258, '#9FA6A8', '#8A9294', 60)}<ellipse cx="120" cy="280" rx="50" ry="8" fill="#8EB6D3" stroke="#6F98B6" stroke-width="2"/><ellipse cx="320" cy="272" rx="40" ry="6" fill="#8EB6D3" stroke="#6F98B6" stroke-width="2"/>
        <g class="rain" stroke="#E6F1FA" stroke-width="2" opacity=".85">${Array.from({ length: 34 }, (_, i) => `<path d="M${(i * 53) % 400} ${(i * 37) % 280} l-6 16"/>`).join('')}</g>`;
      case 'tet': return `<rect width="${W}" height="300" fill="#FCE3C8"/>
        <rect x="30" y="30" width="34" height="150" fill="#D62828" stroke="${O}" stroke-width="2.5"/><rect x="336" y="30" width="34" height="150" fill="#D62828" stroke="${O}" stroke-width="2.5"/>
        ${['Phúc', 'Lộc', 'Thọ'].map((t, i) => `<text x="47" y="${70 + i * 40}" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#FFD43B">${t}</text><text x="353" y="${70 + i * 40}" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#FFD43B">${['An', 'Khang', 'Vui'][i]}</text>`).join('')}
        <g transform="translate(200 40)"><path d="M0 0 V14" stroke="${O}" stroke-width="2"/><ellipse cx="0" cy="34" rx="22" ry="20" fill="#E2343B" stroke="${O}" stroke-width="2.5"/><path d="M-10 54 h20 v8 h-20z M0 62 v12" fill="#FFD43B" stroke="${O}" stroke-width="2"/></g>
        <g transform="translate(110 236)">${PROP.mai}</g>${floor(236, '#C9694A', '#AE5639')}`;
      case 'bath': return `<rect width="${W}" height="300" fill="#DDF0F7"/>${Array.from({ length: 13 }, (_, i) => `<path d="M${i * 32} 0 V240" stroke="#C3E0EC" stroke-width="2"/>`).join('')}${Array.from({ length: 8 }, (_, i) => `<path d="M0 ${i * 32} H400" stroke="#C3E0EC" stroke-width="2"/>`).join('')}
        <rect x="290" y="40" width="70" height="80" rx="8" fill="#E9F7FC" stroke="${O}" stroke-width="2.5"/><path d="M60 60 H90 V80" fill="none" stroke="#9AA3B0" stroke-width="8" stroke-linecap="round"/>
        ${floor(240, '#B8D8E2', '#9CC2CE', 40)}<ellipse cx="330" cy="262" rx="50" ry="14" fill="#E2343B" stroke="${O}" stroke-width="2.5"/><path d="M280 262 Q330 300 380 262" fill="#C92A31" stroke="${O}" stroke-width="2.5"/>`;
      case 'countryside': return `${sky(W)}<path d="M0 150 Q100 110 200 140 T400 130 V300 H0Z" fill="#9CCF7E"/><path d="M0 190 H400 V300 H0Z" fill="#B8DE8C"/>${Array.from({ length: 8 }, (_, i) => `<path d="M${i * 54} 300 L${i * 54 + 30} 190" stroke="#94C474" stroke-width="2"/>`).join('')}
        <path d="M260 150 L310 110 L360 150Z" fill="#C9694A" stroke="${O}" stroke-width="2.5"/><rect x="270" y="150" width="80" height="40" fill="#F1E4CC" stroke="${O}" stroke-width="2.5"/>
        ${[[40, 150], [90, 140]].map(([x, y]) => `<path d="M${x} ${y + 40} Q${x + 4} ${y} ${x} ${y - 40}" stroke="#8B5E3C" stroke-width="6" fill="none"/><path d="M${x} ${y - 40} q-30 -6 -40 10 M${x} ${y - 40} q30 -8 40 8 M${x} ${y - 40} q-10 -24 -30 -26 M${x} ${y - 40} q14 -24 30 -22" stroke="#4E8F3A" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}`;
      case 'beach': return `${sky(W, '#BDE6F7')}<rect y="120" width="${W}" height="80" fill="#4FB8D8"/><path d="M0 120 H${W}" stroke="#3E9ABA" stroke-width="2"/><path d="M0 150 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>
        <rect y="200" width="${W}" height="100" fill="#F4DFAA"/><path d="M0 200 Q100 190 200 200 T400 198" stroke="${O}" stroke-width="2.5" fill="none"/><circle cx="340" cy="48" r="22" fill="#FFD84A"/>`;
      case 'hospital': return `<rect width="${W}" height="300" fill="#EEF6F4"/><rect x="40" y="40" width="80" height="80" fill="#fff" stroke="${O}" stroke-width="2.5"/><path d="M80 58 V102 M58 80 H102" stroke="#E2343B" stroke-width="12"/>
        <rect x="200" y="160" width="190" height="40" rx="6" fill="#fff" stroke="${O}" stroke-width="2.5"/><rect x="200" y="198" width="190" height="20" fill="#9AA3B0" stroke="${O}" stroke-width="2.5"/>${floor(232, '#D6E4E0', '#C0D2CD', 60)}`;
      case 'yard': return `${sky(W, '#D5ECF2')}<path d="M0 170 Q90 130 190 160 T400 150 V230 H0Z" fill="#8CC36E"/>
        <rect x="214" y="104" width="176" height="126" fill="#E9D2A4" stroke="${O}" stroke-width="2.5"/><path d="M196 110 L230 56 H380 L400 92 V110Z" fill="#B5532F" stroke="${O}" stroke-width="2.5"/><path d="M214 84 H400M206 98 H400M240 58 L228 108M280 58 L274 108M322 58 V108M362 58 L372 108" stroke="#94401F" stroke-width="2"/>
        <rect x="280" y="136" width="52" height="94" fill="#7A4A2B" stroke="${O}" stroke-width="2.5"/><path d="M306 136 V230" stroke="${O}" stroke-width="2"/>${win(228, 140, 36, 40, '#F7E5B0', '#7A4A2B')}
        ${[34, 84].map((x, i) => `<path d="M${x} 236 V${62 - i * 14}" stroke="#A58A6A" stroke-width="9"/><path d="M${x} ${62 - i * 14} q-34 -8 -44 14M${x} ${62 - i * 14} q34 -10 46 12M${x} ${62 - i * 14} q-14 -28 -34 -26M${x} ${62 - i * 14} q16 -28 34 -24M${x} ${62 - i * 14} V${30 - i * 14}" stroke="#4E8F3A" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}
        ${floor(230, '#D9B98C', '#C6A476', 60)}<g transform="translate(150 246)"><path d="M-24 -44 Q-34 -10 -18 0 H18 Q34 -10 24 -44Z" fill="#8B5A3C" stroke="${O}" stroke-width="2.5"/><ellipse cy="-44" rx="26" ry="7" fill="#6FB7D6" stroke="${O}" stroke-width="2.5"/></g>`;
      case 'river': return `${sky(W, '#FCE2C4')}<circle cx="320" cy="66" r="26" fill="#FF9F5A"/><path d="M0 130 Q80 104 170 124 T400 116 V170 H0Z" fill="#6FA25A"/>
        <rect y="160" width="400" height="80" fill="#8CC6CF"/><path d="M0 182 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0M180 210 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>
        <path d="M110 158 Q230 118 400 138" stroke="#8B5E3C" stroke-width="9" fill="none"/><path d="M110 122 Q230 84 400 104" stroke="#8B5E3C" stroke-width="4" fill="none"/>${[150, 220, 290, 360].map(x => `<path d="M${x} 102 L${x - 8} 206" stroke="#7A4E30" stroke-width="5"/>`).join('')}
        <path d="M0 236 Q100 222 200 236 T400 232 V300 H0Z" fill="#B8D98C" stroke="${O}" stroke-width="2.5"/><g stroke="#5C9A45" stroke-width="3" stroke-linecap="round">${[30, 110, 250, 350].map(x => `<path d="M${x} 270 l-5 -14M${x} 270 v-17M${x} 270 l5 -14"/>`).join('')}</g>`;
      case 'cinema': return `<rect width="400" height="300" fill="#2B1D33"/><rect x="60" y="24" width="280" height="150" fill="#F8EFD8" stroke="#7A5A3A" stroke-width="6"/><path d="M60 130 Q130 100 200 124 T340 112 V174 H60Z" fill="#C9B48A"/><circle cx="286" cy="64" r="16" fill="#E6C98A"/>
        <g stroke="${O}" stroke-width="2" fill="#7B6A52"><circle cx="166" cy="84" r="15"/><path d="M144 150 Q144 102 166 102 Q188 102 188 150Z"/><circle cx="216" cy="78" r="15"/><path d="M194 150 Q194 96 216 96 Q238 96 238 150Z"/></g><path d="M200 46 c-9 -11 -20 2 0 16 c20 -14 9 -27 0 -16z" fill="#E8577E"/>
        <path d="M0 0 Q44 120 10 240 H0Z M400 0 Q356 120 390 240 H400Z" fill="#A3273B" stroke="${O}" stroke-width="2.5"/><g fill="#171019">${Array.from({ length: 9 }, (_, i) => `<circle cx="${20 + i * 46}" cy="218" r="17"/><rect x="${-4 + i * 46}" y="228" width="48" height="30" rx="12"/>`).join('')}</g><rect y="246" width="400" height="54" fill="#4A2236"/><path d="M0 246 H400" stroke="${O}" stroke-width="2.5"/>`;
      case 'karaoke': return `<rect width="400" height="300" fill="#3B2360"/><path d="M60 0 L-20 300 H120Z" fill="#E8577E" opacity=".22"/><path d="M340 0 L280 300 H420Z" fill="#4FB8D8" opacity=".24"/><path d="M200 0 L140 300 H270Z" fill="#F5B83D" opacity=".16"/>
        <circle cx="200" cy="34" r="20" fill="#D9D3E6" stroke="${O}" stroke-width="2.5"/><path d="M181 28 H219M181 40 H219M192 16 Q186 34 192 52M208 16 Q214 34 208 52M200 0 V14" stroke="#8C82A6" stroke-width="2" fill="none"/>
        <g class="twinkle" fill="#FFE98A"><circle cx="80" cy="70" r="4"/><circle cx="320" cy="90" r="4"/><circle cx="270" cy="40" r="3"/><circle cx="130" cy="36" r="3"/></g><rect y="200" width="400" height="40" fill="#8A3B6B" stroke="${O}" stroke-width="2.5"/>${floor(240, '#5A3A7E', '#70509A', 60)}`;
      case 'cafe': return `<rect width="400" height="300" fill="#F7E3D4"/><rect x="24" y="30" width="180" height="130" fill="#CBE8F2" stroke="#7A4A2B" stroke-width="7"/><path d="M114 30 V160M24 95 H204" stroke="#7A4A2B" stroke-width="4"/><path d="M24 130 Q70 110 114 130 T204 124 V157 H27V130Z" fill="#9CCF7E" opacity=".9"/>
        <rect x="236" y="40" width="140" height="70" rx="6" fill="#3A2B2A" stroke="${O}" stroke-width="2.5"/><text x="306" y="70" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="18" fill="#FFE3A3">TRÀ SỮA</text><path d="M256 84 H356M270 96 H342" stroke="#F7C9B0" stroke-width="3"/>
        <path d="M300 0 V14M60 0 V10" stroke="${O}" stroke-width="2"/><path d="M284 26 Q300 2 316 26Z" fill="#E8577E" stroke="${O}" stroke-width="2"/><rect x="226" y="180" width="174" height="60" fill="#C98F5A" stroke="${O}" stroke-width="2.5"/>${floor(236, '#E0B995', '#CDA27C', 60)}`;
      case 'moon': return `<rect width="400" height="300" fill="#27305C"/><circle cx="310" cy="66" r="34" fill="#FFF3B0"/><circle cx="310" cy="66" r="54" fill="#FFF3B0" opacity=".14"/><g fill="#FFF3B0">${[[40, 40], [90, 70], [150, 30], [210, 64], [250, 26], [370, 30], [380, 120], [120, 110]].map(([x, y], i) => `<circle class="${i % 2 ? 'twinkle' : ''}" cx="${x}" cy="${y}" r="2.4"/>`).join('')}</g>
        <path d="M0 190 Q100 150 210 180 T400 168 V300 H0Z" fill="#1D3A3F"/><path d="M50 240 V90M50 90 q-34 -6 -44 14M50 90 q34 -10 46 12M50 90 q-14 -28 -34 -26M50 90 q16 -28 34 -24" stroke="#15282C" stroke-width="8" fill="none" stroke-linecap="round"/><rect y="236" width="400" height="64" fill="#5B4658"/><path d="M0 236 H400M0 264 H400" stroke="${O}" stroke-width="2.5"/><g class="twinkle" fill="#E6FF8A"><circle cx="150" cy="200" r="3"/><circle cx="240" cy="216" r="3"/><circle cx="340" cy="206" r="3"/></g>`;
      case 'altar': return `<rect width="400" height="300" fill="#F3DFBE"/><rect x="0" y="0" width="400" height="20" fill="#8B4A2B"/>${win(16, 46, 64, 96, '#FBEFC9', '#7A4A2B')}<g transform="translate(260 176) scale(1.05)">${PROP.altar}</g>${floor(236, '#C9694A', '#AE5639')}`;
      case 'bus': return `${sky(W)}<rect y="120" width="400" height="120" fill="#D8CDBB" stroke="${O}" stroke-width="2.5"/><g transform="translate(40 0)"><rect x="0" y="84" width="330" height="136" rx="16" fill="#F08A3C" stroke="${O}" stroke-width="3"/><rect x="0" y="160" width="330" height="18" fill="#FFF1D6"/>${[0, 1, 2, 3].map(i => `<rect x="${20 + i * 58}" y="100" width="46" height="44" rx="5" fill="#BFE0F2" stroke="${O}" stroke-width="2.5"/>`).join('')}<rect x="262" y="100" width="44" height="114" rx="4" fill="#8FC4DC" stroke="${O}" stroke-width="2.5"/><circle cx="66" cy="222" r="24" fill="#2B2330"/><circle cx="66" cy="222" r="10" fill="#BDB6C4"/><circle cx="240" cy="222" r="24" fill="#2B2330"/><circle cx="240" cy="222" r="10" fill="#BDB6C4"/><text x="130" y="175" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="13" fill="#B4231F">SÀI GÒN – MIỀN TÂY</text></g>${floor(242, '#BDB6AD', '#A69E94', 60)}`;
      case 'sunset': return `<rect width="400" height="300" fill="#FFC9A3"/><rect y="0" width="400" height="80" fill="#F59C8B"/><rect y="80" width="400" height="50" fill="#FBB38F"/><circle cx="200" cy="160" r="44" fill="#FFE08A"/><path d="M0 170 Q100 140 200 164 T400 152 V300 H0Z" fill="#B98A5A"/><path d="M0 200 H400 V300 H0Z" fill="#D9A55F"/><path d="M0 200 H400" stroke="${O}" stroke-width="2.5"/>${Array.from({ length: 10 }, (_, i) => `<path d="M${i * 46} 300 L${i * 46 + 26} 200" stroke="#C08C48" stroke-width="2"/>`).join('')}`;
      case 'pink': return `<rect width="${W}" height="300" fill="#F8E1E4"/><path d="M0 220 H${W}" stroke="#EFC9CF" stroke-width="3"/>`;
      case 'blue': return `<rect width="${W}" height="300" fill="#DDEBF7"/><path d="M0 220 H${W}" stroke="#C3D7EA" stroke-width="3"/>`;
      default: return `<rect width="${W}" height="300" fill="#F3E6CF"/><rect x="${W - 130}" y="30" width="96" height="140" fill="#E6D3B3" stroke="#CDB48E" stroke-width="3"/><path d="M0 214 H${W}" stroke="#E2CFAE" stroke-width="3"/><rect y="214" width="${W}" height="86" fill="#D8BE93"/>`;
    }
  }

  function character(c, i) {
    const f = c.flip ? -1 : 1, s = c.s || 1;
    const inner = DRAW[c.who] ? DRAW[c.who](c) : '';
    if (c.who === 'prop') return `<g transform="translate(${c.x} ${c.y}) scale(${f * s} ${s}) rotate(${c.rot || 0})"><g class="chr" style="--d:${(c.delay ?? i * .12)}s">${inner}</g></g>`;
    return `<g transform="translate(${c.x} ${c.y}) scale(${f * s} ${s})"><g class="chr" data-id="${c.who}" style="--d:${(c.delay ?? i * .15)}s"><g class="bob" style="--b:${(i * .7) % 2.6}s">${inner}</g></g></g>`;
  }
  function sceneSVG(p) {
    const all = p.chars || [];
    const back = all.filter(c => c.who === 'prop' && c.back), people = all.filter(c => c.who !== 'prop'), props = all.filter(c => c.who === 'prop' && !c.back);
    const old = /^old-/.test(p.bg || '');
    const film = old ? `<g><rect width="400" height="300" fill="#E8B25A" opacity=".2"/><rect width="400" height="13" fill="#2A1E18"/><rect y="287" width="400" height="13" fill="#2A1E18"/>${Array.from({ length: 17 }, (_, i) => `<rect x="${5 + i * 24}" y="3.5" width="12" height="6" rx="1.5" fill="#F3E3C2"/><rect x="${5 + i * 24}" y="290.5" width="12" height="6" rx="1.5" fill="#F3E3C2"/>`).join('')}</g>` : '';
    return `<svg class="scene${old ? ' old' : ''}" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${bg(String(p.bg || '').replace(/^old-/, ''))}${back.map(character).join('')}${people.map(character).join('')}${props.map((c, i) => character(c, people.length + i)).join('')}${film}</svg>`;
  }
  function avatar(who, age, outfit) {
    const c = { who, expr: 'smile', pose: 'down', age, outfit };
    let box;
    if (KID[who]) {
      const a = age == null ? 4 : age;
      if (who === 'na' && a < 1.5) box = '-60 -84 70 70';
      else { const D = kidDims(a); const r = D.r * 1.4; box = `${-r} ${D.head - r} ${2 * r} ${2 * r}`; }
    } else box = { nurse: '-72 -330 144 144', mom: '-72 -330 144 144', dad: '-72 -330 144 144', teacher: '-72 -330 144 144', lan: '-90 -350 180 180', ba: '-72 -320 144 144', ngoai: '-72 -296 144 144', mai: '-72 -310 144 144', sen: '-72 -310 144 144', long: '-72 -316 144 144', ong: '-72 -300 144 144', muc: '-10 -130 110 110', muop: '-50 -126 100 100', hen: '-10 -80 60 60' }[who] || '-60 -120 120 120';
    return `<svg viewBox="${box}" aria-hidden="true">${DRAW[who](c)}</svg>`;
  }
  window.MCCB = { sceneSVG, avatar, DRAW, kidDims };

  /* ---------- Dựng trang ---------- */
  const st = window.STORY;
  if (!st) return;
  const $ = (q, r = document) => r.querySelector(q);
  const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
  const SAY = '<svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM16 8.5a4.5 4.5 0 0 1 0 7M18.5 6a8 8 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const NAME = st.names;
  const LG = st.lang || 'en';
  const LCFG = {
    en: { re: /^en[-_]/i, pref: /en[-_]US/i, nice: /samantha|aria|jenny|zira|google us english/i, bcp: 'en-US', cps: 14 },
    ko: { re: /^ko[-_]/i, pref: /ko[-_]KR/i, nice: /yuna|sunhi|heami|google 한국/i, bcp: 'ko-KR', cps: 6 },
    zh: { re: /^(zh|cmn)[-_]/i, pref: /(zh|cmn)[-_](CN|Hans)/i, nice: /tingting|ting-ting|xiaoxiao|huihui|google 普通话/i, bcp: 'zh-CN', cps: 4.5 },
    th: { re: /^th[-_]/i, pref: /th[-_]TH/i, nice: /kanya|narisa|premwadee|achara|google ไทย/i, bcp: 'th-TH', cps: 9 },
    km: { re: /^km[-_]/i, pref: /km[-_]KH/i, nice: /sreymom|piseth|google/i, bcp: 'km-KH', cps: 8 },
    id: { re: /^(id|in)[-_]/i, pref: /(id|in)[-_]ID/i, nice: /damayanti|gadis|google bahasa/i, bcp: 'id-ID', cps: 13 },
  }[LG];
  const HL = LCFG.bcp.split('-')[0] === 'zh' ? 'zh-CN' : LG;
  const lines = [];

  const comic = $('#comic');
  st.panels.forEach((p, pi) => {
    const cell = document.createElement('figure');
    cell.className = 'cell';
    const el = document.createElement('div');
    el.className = 'panel';
    cell.appendChild(el);
    let h = sceneSVG(p) + `<span class="no">${pi + 1}</span>`;
    let t = (p.chars || []).length * .15 + .2;
    (p.say || []).forEach(b => {
      const n = lines.length;
      lines.push({ ...b, panel: pi });
      const units = [...b.en].reduce((n, ch) => n + (/[\u1100-\u11ff\u2e80-\u9fff\uac00-\ud7af\uff00-\uffef]/.test(ch) ? 2 : 1), 0);
      const cls = ['bubble', b.kind || '', !b.kind && units > 66 ? 'long' : ''].join(' ');
      const tail = b.tail || 'bc';
      const o = (tail[0] === 't' ? '50% 0%' : '50% 100%');
      h += `<div class="${cls}" role="button" tabindex="0" data-n="${n}" data-tail="${tail}" style="left:${b.x}%;top:${b.y}%;${b.w ? `width:${b.w}%;` : ''}--d:${t.toFixed(2)}s;--o:${o}">
        <span class="en" lang="${HL}">${esc(b.en)}</span></div>`;
      t += .5;
    });
    el.innerHTML = h;
    const cap = (p.say || []).filter(b => b.vi).map(b => `<span><b>${esc(NAME[b.who] || b.who)}:</b> ${b.rom ? `<i class="rom">${esc(b.rom)}</i> ` : ''}${esc(b.vi)}</span>`).join('');
    if (cap) cell.insertAdjacentHTML('beforeend', `<figcaption class="cap">${cap}</figcaption>`);
    comic.appendChild(cell);
  });

  // hiện dần khi cuộn tới
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .25 }) : null;
  document.querySelectorAll('.panel').forEach(p => io ? io.observe(p) : p.classList.add('in'));

  // lời thoại đầy đủ
  const script = $('#script');
  if (script) script.innerHTML = lines.filter(l => l.kind !== 'sfx' || l.script).map((l, i) =>
    `<li data-n="${lines.indexOf(l)}"><span class="who">${esc(NAME[l.who] || l.who)}</span><span><span class="en" lang="${HL}">${esc(l.en)}</span>${l.rom ? `<br><i class="rom">${esc(l.rom)}</i>` : ''}<br><span class="vi">${esc(l.vi || '')}</span></span><button class="say tts" type="button" data-line="${lines.indexOf(l)}" aria-label="Nghe">${SAY}</button></li>`).join('');

  // câu nói hay
  const ph = $('#phrases');
  if (ph) ph.innerHTML = st.phrases.map(p => `<div class="ph"><div class="en" lang="${HL}"><span>${esc(p.en)}</span><button class="say tts" type="button" data-say="${esc(p.say || p.en)}" aria-label="Nghe">${SAY}</button></div>${p.rom ? `<div class="rom">${esc(p.rom)}</div>` : ''}<div class="mean">${esc(p.vi)}</div><div class="note">${p.note}</div></div>`).join('');
  const vs = $('#vs');
  if (vs) vs.innerHTML = st.vs.map(v => `<div class="vs-row"><div class="vn"><small>Bà Việt nói</small>${esc(v.vn)}</div><div class="bad"><small>Dịch từng chữ</small><span lang="en">${esc(v.bad)}</span></div><div class="good"><small>Người Anh/Mỹ nói</small><span lang="en">${esc(v.good)}</span></div></div>`).join('');
  const cu = $('#culture');
  if (cu) cu.innerHTML = st.culture.map(c => `<div>${c}</div>`).join('');
  const qz = $('#quiz');
  if (qz) qz.innerHTML = st.quiz.map((q, qi) => `<div class="q" data-a="${q.a}"><p>${qi + 1}. ${q.q}</p><div class="opts">${q.opts.map((o, oi) => `<button type="button" data-i="${oi}" lang="${HL}">${esc(o)}</button>`).join('')}</div><div class="why">${q.why}</div></div>`).join('');
  qz && qz.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const q = b.closest('.q'); if (q.classList.contains('done')) return;
    const ok = +b.dataset.i === +q.dataset.a;
    b.classList.add(ok ? 'ok' : 'no');
    if (ok) { q.classList.add('done'); speak({ en: b.textContent, who: 'ngoai' }); }
  });

  /* ---------- Giọng đọc ---------- */
  const synth = window.speechSynthesis;
  if (!synth) document.documentElement.classList.add('no-tts');
  let voices = [];
  const loadVoices = () => { voices = synth ? synth.getVoices().filter(v => LCFG.re.test(v.lang)) : []; };
  loadVoices(); synth && synth.addEventListener && synth.addEventListener('voiceschanged', loadVoices);
  const kidPitch = a => Math.max(1.05, 1.65 - (a - 4) * .07);
  const VOICE = { bin: { pitch: kidPitch(st.age || 4), rate: .95 }, su: { pitch: kidPitch(st.age || 4) + .1, rate: .95 }, khoa: { pitch: kidPitch(st.age || 4) - .1, rate: 1 }, na: { pitch: 1.75, rate: .92 },
    mom: { pitch: 1.1, rate: .95 }, dad: { pitch: .7, rate: .95 }, lan: { pitch: 1.25, rate: .98 }, ba: { pitch: .8, rate: .85 }, ong: { pitch: .55, rate: .85 }, ngoai: { pitch: .9, rate: .86 }, mai: { pitch: 1.35, rate: .98 }, sen: { pitch: 1.5, rate: 1.02 }, long: { pitch: .8, rate: .95 }, mebe: { pitch: 1.6, rate: .95 }, bobe: { pitch: 1.5, rate: .95 }, teacher: { pitch: 1.15, rate: .92 }, nurse: { pitch: 1.2, rate: .92 },
    muc: { pitch: .6, rate: 1.1 }, muop: { pitch: 1.9, rate: .9 }, kitten: { pitch: 2, rate: 1 }, hen: { pitch: 1.6, rate: 1.1 }, gecko: { pitch: 1.4, rate: 1.2 }, mosquito: { pitch: 2, rate: 1.4 } };
  const pickVoice = () => {
    const us = voices.filter(v => LCFG.pref.test(v.lang));
    const pool = us.length ? us : voices;
    return pool.find(v => LCFG.nice.test(v.name)) || pool[0] || null;
  };
  const rateSel = $('#rate');
  function speak(l) {
    return new Promise(res => {
      if (!synth) return setTimeout(res, 600 + l.en.length * 900 / LCFG.cps);
      synth.cancel();
      const u = new SpeechSynthesisUtterance(l.say || l.en);
      const v = pickVoice(); if (v) u.voice = v;
      u.lang = (v && v.lang) || LCFG.bcp;
      const cfg = VOICE[l.who] || {};
      u.pitch = cfg.pitch || 1; u.rate = (cfg.rate || 1) * (rateSel ? +rateSel.value : 1);
      let done = false; const fin = () => { if (!done) { done = true; res(); } };
      u.onend = fin; u.onerror = fin;
      setTimeout(fin, 2500 + l.en.length * 2200 / LCFG.cps);   // phòng khi trình duyệt không báo xong
      synth.speak(u);
    });
  }
  const mark = (n, on) => {
    const l = lines[n]; if (!l) return;
    const bub = document.querySelector(`.bubble[data-n="${n}"]`);
    const panel = bub && bub.closest('.panel');
    bub && bub.classList.toggle('now', on);
    const row = document.querySelector(`#script li[data-n="${n}"]`); row && row.classList.toggle('now', on);
    if (panel) panel.querySelectorAll(`.chr[data-id="${l.who}"]`).forEach(c => c.classList.toggle('speaking', on));
  };
  async function sayLine(n) { mark(n, true); await speak(lines[n]); mark(n, false); }

  let playing = false;
  const playBtn = $('#play');
  const setPlay = on => { playing = on; if (playBtn) playBtn.querySelector('span').textContent = on ? 'Dừng' : 'Đọc cả truyện'; };
  playBtn && playBtn.addEventListener('click', async () => {
    if (playing) { setPlay(false); synth && synth.cancel(); return; }
    setPlay(true);
    for (let n = 0; n < lines.length && playing; n++) {
      const bub = document.querySelector(`.bubble[data-n="${n}"]`);
      const panel = bub.closest('.panel');
      if (!panel.classList.contains('in')) panel.classList.add('in');
      if (n === 0 || lines[n - 1].panel !== lines[n].panel) {
        panel.scrollIntoView({ behavior: 'smooth', block: 'center' });
        await new Promise(r => setTimeout(r, 650));
      }
      if (!playing) break;
      await sayLine(n);
      await new Promise(r => setTimeout(r, 280));
    }
    setPlay(false);
  });
  document.addEventListener('click', e => {
    const b = e.target.closest('.bubble'); if (b) { sayLine(+b.dataset.n); return; }
    const s = e.target.closest('[data-line]'); if (s) { sayLine(+s.dataset.line); return; }
    const p = e.target.closest('[data-say]'); if (p) speak({ en: p.dataset.say, who: 'ngoai' });
  });
  document.addEventListener('keydown', e => { const b = e.target.closest && e.target.closest('.bubble'); if (b && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); sayLine(+b.dataset.n); } });

  const viBtn = $('#vi');
  viBtn && viBtn.addEventListener('click', () => {
    const on = document.body.classList.toggle('show-vi');
    viBtn.setAttribute('aria-pressed', on);
  });
  const cast = $('#cast');
  if (cast) cast.innerHTML = st.cast.map(c => `<li>${avatar(c.who, c.age, c.outfit)}${esc(c.name)} <small>${esc(c.role || '')}</small></li>`).join('');
})();

/* sáng / tối */
(() => {
  const root = document.documentElement, btn = document.getElementById('theme-btn');
  if (!btn) return;
  btn.addEventListener('click', () => {
    const dark = root.getAttribute('data-theme') !== 'dark';
    root.setAttribute('data-theme', dark ? 'dark' : 'light');
    try { localStorage.setItem('ddn:theme', JSON.stringify(dark ? 'dark' : 'light')); } catch (e) {}
  });
})();
