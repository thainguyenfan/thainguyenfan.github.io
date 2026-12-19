/* Chuyện dân IT — vẽ nhân vật văn phòng, dựng khung truyện, đọc thoại bằng giọng trình duyệt.
   Mỗi bài khai báo window.STORY (do _src/build.py sinh ra). Khung truyện: 400 × 300.
   Nhân vật đặt theo điểm chân (x, y). Nguyen đổi áo khi lên senior (outfit: senior). */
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
        case 'anger':   return `<g class="pulse" transform="translate(${-r * .78} ${-r * .62})" stroke="#E2343B" stroke-width="4" fill="none" stroke-linecap="round"><path d="M-10 -3 q7 -1 7 -7M3 -10 q1 7 7 7M10 3 q-7 1 -7 7M-3 10 q-1 -7 -7 -7"/></g>`;
        case 'sparkle': return [[r * .95, -r * .75, 9], [r * 1.25, -r * .25, 6], [-r * 1.05, -r * .7, 7]].map(([x, y, s], i) =>
          `<path class="twinkle" style="animation-delay:${i * .25}s" d="M${x} ${y - s} Q${x} ${y} ${x + s} ${y} Q${x} ${y} ${x} ${y + s} Q${x} ${y} ${x - s} ${y} Q${x} ${y} ${x} ${y - s}Z" fill="#FFD43B" stroke="#E0A100" stroke-width="1.4"/>`).join('');
        case 'blush':   return `<g stroke="#F0627A" stroke-width="2" stroke-linecap="round"><path d="M${-r * .62} ${r * .3} l4 -6M${-r * .52} ${r * .3} l4 -6M${r * .42} ${r * .3} l4 -6M${r * .52} ${r * .3} l4 -6"/></g>`;
        case 'q':       return `<text class="pulse" x="${r * .85}" y="${-r * .7}" font-family="Baloo 2,system-ui" font-weight="800" font-size="34" fill="#3E7CB1" stroke="${O}" stroke-width="1.2">?</text>`;
        case 'idea':    return `<g class="pulse" transform="translate(${r * .95} ${-r * .95})"><circle r="11" fill="#FFE066" stroke="${O}" stroke-width="2.2"/><rect x="-5" y="10" width="10" height="7" fill="#BDB6C4" stroke="${O}" stroke-width="2"/><path d="M-18 -12 l-6 -6M18 -12 l6 -6M0 -18 v-8" stroke="#E0A100" stroke-width="2.6" stroke-linecap="round"/></g>`;
        case 'heart':   return `<path class="pulse" transform="translate(${r * .9} ${-r * .8})" d="M0 4 C-8 -4 -14 4 0 14 C14 4 8 -4 0 4Z" fill="#F0627A" stroke="${O}" stroke-width="2"/>`;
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
      shrug: [[-sx - 26, sy + len * .25], [sx + 26, sy + len * .25]],
      facepalm: [[-sx - 6, sy + len], [6, sy - len * .95]],
      panic: [[-sx - 12, sy - len * 1.25], [sx + 12, sy - len * 1.25]] }[pose] || [[-sx - 6, sy + len], [sx + 6, sy + len]];
    return arm(-sx, sy, A[0][0], A[0][1], sleeve) + arm(sx, sy, A[1][0], A[1][1], sleeve);
  }

  /* ---------- Người đi làm: Nguyen và đồng nghiệp ---------- */
  // top: hoodie | polo | shirt | blazer | suit | tee | uniform | cardigan
  const PEOPLE = {
    nguyen: { top: 'hoodie', shirt: '#3F5A8C', pants: '#3B3F4E', hair: '#221B19', style: 'messy', glasses: 'rect', lanyard: '#3E7CB1', hold: 'laptop' },
    thao:   { top: 'blazer', shirt: '#C2405A', inner: '#FFF4E8', pants: '#2F2A36', hair: '#3A2520', style: 'bob', lanyard: '#E8577E', hold: 'tablet', skirt: true, earring: true },
    tuan:   { top: 'shirt', shirt: '#6B8E4E', plaid: '#577A3C', pants: '#3B3530', hair: '#2A221E', style: 'short', stubble: true, lanyard: '#3E7CB1', hold: 'mug', grey: true },
    linh:   { top: 'tee', shirt: '#F5B83D', logo: '#E2343B', pants: '#3E6FA8', hair: '#2E1F1A', style: 'pony', lanyard: '#3E7CB1', hold: 'magnifier' },
    bao:    { top: 'tee', shirt: '#E8577E', logo: '#FFD34E', pants: '#4A5D7A', hair: '#1E1816', style: 'cap', cap: '#3FA7A0', lanyard: '#F5B83D', hold: 'phone', young: true },
    vy:     { top: 'cardigan', shirt: '#9B7BC4', inner: '#FFFFFF', pants: '#3B3F4E', hair: '#2B1D1A', style: 'long', glasses: 'round', lanyard: '#F5B83D', hold: 'notebook', skirt: true, young: true },
    coba:   { top: 'uniform', shirt: '#6BB3D6', pants: '#3E5F7A', hair: '#BDB6C0', style: 'bun', wrinkles: true, hold: 'mop', short: true },
    park:   { top: 'suit', shirt: '#2F3A52', inner: '#FFFFFF', tie: '#C92A31', pants: '#2F3A52', hair: '#1A1517', style: 'side', glasses: 'thin', hold: 'phone' },
  };
  function stubble() {
    return `<path d="M-34 14 Q-30 46 0 50 Q30 46 34 14 Q22 30 0 32 Q-22 30 -34 14Z" fill="#6E625E" opacity=".22"/>`;
  }
  function heldItem(name) {
    switch (name) {
      case 'laptop':    return `<rect x="-34" y="-30" width="68" height="44" rx="5" fill="#C9CED6" ${line}/><circle cx="0" cy="-8" r="7" fill="#FFD34E" stroke="${O}" stroke-width="1.6"/><path d="M4 -9 l5 1 -5 2z" fill="#F29E38"/>`;
      case 'tablet':    return `<rect x="-24" y="-34" width="48" height="58" rx="6" fill="#3B3F4E" ${line}/><rect x="-18" y="-28" width="36" height="44" rx="2" fill="#BFE0F2"/><path d="M-12 -18 H12M-12 -9 H6M-12 0 H10" stroke="#5B8FD9" stroke-width="3"/>`;
      case 'mug':       return `<g transform="translate(26 -6)"><path d="M-12 -20 H12 V8 Q12 14 6 14 H-6 Q-12 14 -12 8Z" fill="#fff" ${line}/><path d="M12 -12 q12 0 10 10 q-2 6 -10 4" fill="none" ${line} stroke-width="2.6"/><path d="M-6 -6 h12" stroke="#3E7CB1" stroke-width="4"/><path class="steam" d="M-4 -26 q-5 -8 0 -14 M5 -26 q-5 -8 0 -14" stroke="#BDB6C4" stroke-width="2.4" fill="none"/></g>`;
      case 'magnifier': return `<g transform="translate(30 -14) rotate(-30)"><circle r="16" fill="rgba(191,224,242,.7)" ${line} stroke-width="3.4"/><path d="M0 16 V40" ${line} stroke-width="8"/></g>`;
      case 'phone':     return `<rect x="-11" y="-22" width="22" height="38" rx="4" fill="#2B2330" ${line} stroke-width="2.4"/><rect x="-8" y="-18" width="16" height="28" rx="1.5" fill="#8CCBF0"/>`;
      case 'notebook':  return `<rect x="-22" y="-30" width="44" height="52" rx="3" fill="#F4B6A0" ${line}/><path d="M-22 -30 V22" stroke="#C0563F" stroke-width="5"/><path d="M-12 -14 H14M-12 -4 H14M-12 6 H8" stroke="#fff" stroke-width="2.4"/>`;
      case 'mop':       return `<g transform="translate(-30 0)"><path d="M0 -110 V60" stroke="#9A6B3A" stroke-width="6"/><path d="M-20 60 H20 L26 86 H-26Z" fill="#E7E2D6" ${line}/><path d="M-16 66 V84M-6 66 V86M4 66 V86M14 66 V84" stroke="#BDB6AD" stroke-width="2.4"/></g>`;
      case 'coffee':    return `<path d="M-12 -26 H12 L9 14 H-9Z" fill="#F7EBD8" ${line}/><rect x="-14" y="-32" width="28" height="8" rx="3" fill="#6B4A3A" ${line} stroke-width="2"/><rect x="-10" y="-10" width="20" height="10" fill="#B87A48"/>`;
      case 'box':       return `<rect x="-40" y="-40" width="80" height="58" fill="#D9A35B" ${line}/><path d="M-40 -40 L-30 -54 H30 L40 -40" fill="#E7C56C" ${line} stroke-width="2.4"/><circle cx="-14" cy="-52" r="9" fill="#5DBB63" ${line} stroke-width="2"/><rect x="6" y="-62" width="22" height="18" fill="#fff" ${line} stroke-width="2"/><g transform="translate(-18 -10)"><ellipse rx="10" ry="8" fill="#FFD34E" stroke="${O}" stroke-width="1.8"/></g>`;
      case 'envelope':  return `<rect x="-18" y="-26" width="36" height="46" rx="3" fill="#E2343B" ${line}/><circle cx="0" cy="-4" r="8" fill="#FFD43B" stroke="#C99A1A" stroke-width="1.6"/>`;
      case 'cake':      return `<rect x="-28" y="-24" width="56" height="30" rx="4" fill="#FCE2EC" ${line}/><path d="M-28 -14 Q-20 -6 -14 -14 T0 -14 T14 -14 T28 -14" fill="none" stroke="#E8577E" stroke-width="3"/><rect x="-3" y="-40" width="6" height="16" fill="#7FB7E8" ${line} stroke-width="2"/><path class="pulse" d="M0 -52 q6 6 0 10 q-6 -4 0 -10z" fill="#F5B83D"/>`;
      case 'paper':     return `<rect x="-22" y="-32" width="44" height="56" fill="#fff" ${line} stroke-width="2.4"/><path d="M-14 -20 H14M-14 -10 H14M-14 0 H8M-14 10 H12" stroke="#BDB2C8" stroke-width="2.4"/>`;
      case 'umbrella':  return `<g transform="translate(26 0)"><path d="M0 -150 V10 q0 8 -8 6" fill="none" ${line} stroke-width="3.4"/><path d="M-60 -140 Q0 -200 60 -140 Q45 -150 30 -140 Q15 -150 0 -140 Q-15 -150 -30 -140 Q-45 -150 -60 -140Z" fill="#5B8FD9" ${line}/></g>`;
      default: return '';
    }
  }
  function person(c) {
    const P = PEOPLE[c.who];
    const k = P.short ? .92 : 1;
    let top = P.top, shirt = P.shirt;
    if (c.who === 'nguyen' && c.outfit === 'senior') { top = 'polo'; shirt = '#2F8F83'; }
    if (c.outfit === 'rain') { top = 'raincoat'; shirt = '#F5D33D'; }
    const T = -190 * k, B = -88 * k;
    const torso = `M-36 ${T} Q-46 ${-130 * k} -36 ${B} H36 Q46 ${-130 * k} 36 ${T} Q0 ${T - 12} -36 ${T}Z`;
    let legs = `<ellipse cx="0" cy="-2" rx="44" ry="6" fill="rgba(0,0,0,.12)"/>
      <ellipse cx="-14" cy="-5" rx="14" ry="6" fill="${P.skirt ? '#3B2F2A' : '#6B4A3A'}" ${line}/><ellipse cx="14" cy="-5" rx="14" ry="6" fill="${P.skirt ? '#3B2F2A' : '#6B4A3A'}" ${line}/>`;
    if (P.skirt) legs += `<rect x="-22" y="${-60 * k}" width="13" height="${54 * k}" fill="${SKIN}" ${line}/><rect x="9" y="${-60 * k}" width="13" height="${54 * k}" fill="${SKIN}" ${line}/>
      <path d="M-34 ${-98 * k} H34 L40 ${-52 * k} H-40Z" fill="${P.pants}" ${line}/>`;
    else legs += `<path d="M-26 ${-95 * k} L-25 -6 H-4 L0 ${-70 * k} L4 -6 H25 L26 ${-95 * k}Z" fill="${P.pants}" ${line}/>`;
    let deco = '';
    const neckV = `<path d="M-15 ${T - 6} L0 ${T + 14} L15 ${T - 6}" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>`;
    switch (top) {
      case 'hoodie':
        deco = `<path d="M-30 ${T - 2} Q0 ${T + 26} 30 ${T - 2} Q34 ${T - 18} 22 ${T - 16} Q0 ${T + 4} -22 ${T - 16} Q-34 ${T - 18} -30 ${T - 2}Z" fill="${shade(shirt)}" ${line} stroke-width="2.4"/>
          <path d="M-8 ${T + 8} v26M8 ${T + 8} v26" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>
          <path d="M-24 ${-122 * k} H24 L28 ${-96 * k} H-28Z" fill="${shade(shirt)}" stroke="${O}" stroke-width="2"/>`; break;
      case 'raincoat':
        deco = `<path d="M-40 ${T + 4} L-50 ${-70 * k} H50 L40 ${T + 4}" fill="${shirt}" ${line}/><path d="M0 ${T + 4} V${-72 * k}" stroke="${O}" stroke-width="2"/>`; break;
      case 'polo':
        deco = `<path d="M-16 ${T - 8} L-2 ${T + 10} L-6 ${T - 10}Z M16 ${T - 8} L2 ${T + 10} L6 ${T - 10}Z" fill="${shade(shirt)}" ${line} stroke-width="2"/><path d="M0 ${T + 10} V${T + 34}" stroke="${O}" stroke-width="2" opacity=".5"/><circle cx="3" cy="${T + 18}" r="2" fill="#fff"/><circle cx="3" cy="${T + 28}" r="2" fill="#fff"/>`; break;
      case 'shirt':
        deco = (P.plaid ? `<g stroke="${P.plaid}" stroke-width="4" opacity=".8">${[-24, -8, 8, 24].map(x => `<path d="M${x} ${T + 2} V${B - 2}"/>`).join('')}${[-170, -146, -122, -100].map(y => `<path d="M-38 ${y * k} H38"/>`).join('')}</g>` : '') +
          `<path d="M-16 ${T - 8} L-2 ${T + 10} L-6 ${T - 10}Z M16 ${T - 8} L2 ${T + 10} L6 ${T - 10}Z" fill="#F4F1EA" ${line} stroke-width="2"/><path d="M0 ${T + 10} V${B}" stroke="${O}" stroke-width="2" opacity=".5"/>`; break;
      case 'blazer': case 'suit': case 'cardigan':
        deco = `<path d="M-14 ${T - 6} L0 ${top === 'cardigan' ? -128 * k : -140 * k} L14 ${T - 6}Z" fill="${P.inner}" ${line} stroke-width="2"/>` +
          (P.tie ? `<path d="M0 ${T + 2} L-5 ${T + 8} L-3 ${-150 * k} L0 ${-142 * k} L3 ${-150 * k} L5 ${T + 8}Z" fill="${P.tie}" stroke="${O}" stroke-width="1.6"/>` : '') +
          (top === 'cardigan' ? `<g fill="#fff" stroke="${O}" stroke-width="1.4"><circle cx="3" cy="${-118 * k}" r="2.6"/><circle cx="3" cy="${-102 * k}" r="2.6"/></g>`
            : `<path d="M-14 ${T - 6} L-22 ${-160 * k} L-10 ${-154 * k} L0 ${-140 * k}M14 ${T - 6} L22 ${-160 * k} L10 ${-154 * k} L0 ${-140 * k}" fill="none" stroke="${O}" stroke-width="2.2" stroke-linejoin="round"/><circle cx="0" cy="${-120 * k}" r="3" fill="${O}"/>`); break;
      case 'uniform':
        deco = `<path d="M0 ${T - 2} V${B}" stroke="${O}" stroke-width="2" opacity=".5"/><g fill="#fff" stroke="${O}" stroke-width="1.5">${[-170, -145, -120].map(y => `<circle cx="4" cy="${y * k}" r="2.6"/>`).join('')}</g><rect x="-28" y="${-166 * k}" width="16" height="14" fill="${shade(shirt)}" stroke="${O}" stroke-width="1.8"/>`; break;
      default: // tee
        deco = neckV + (P.logo ? `<g transform="translate(0 ${-140 * k})"><path d="M-10 -6 L-16 0 L-10 6M10 -6 L16 0 L10 6M3 -9 L-3 9" fill="none" stroke="${P.logo}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></g>` : '');
    }
    const lan = P.lanyard && c.lanyard !== 0 && top !== 'raincoat' ? `<path d="M-16 ${T - 4} L-2 ${-146 * k} M16 ${T - 4} L2 ${-146 * k}" stroke="${P.lanyard}" stroke-width="3.4" fill="none"/>
      <g transform="translate(0 ${-136 * k})"><rect x="-11" y="-11" width="22" height="28" rx="3" fill="#fff" ${line} stroke-width="2"/><rect x="-11" y="-11" width="22" height="7" rx="2" fill="${P.lanyard}"/><circle cx="0" cy="5" r="4" fill="#BDB6C4"/></g>` : '';
    const body = legs + `<path d="${torso}" fill="${shirt}" ${line}/>${deco}<path d="${torso}" fill="none" ${line}/>${lan}
      <rect x="-9" y="${-206 * k}" width="18" height="14" fill="${SKIN}" ${line}/>`;
    const sy = -190 * k + 14;
    const item = c.item || P.hold;
    let armsSvg, hold = '';
    if (c.pose === 'call') {
      armsSvg = arm(-30, sy + 10, -40, sy + 74, shirt) + arm(30, sy + 10, 40, -228 * k, shirt);
      hold = `<g transform="translate(46 ${-236 * k}) rotate(10)">${heldItem('phone')}</g>`;
    } else armsSvg = arms(c.pose, 30, sy + 10, 64, shirt);
    if (c.pose === 'hold' && item) hold = `<g transform="translate(0 ${sy + 10 + 52})">${heldItem(item)}</g>`;
    if (c.pose === 'type') armsSvg = arm(-30, sy + 10, -26, sy + 74, shirt) + arm(30, sy + 10, 26, sy + 74, shirt);
    const R = 46;
    let back = '', front = '';
    const H = P.hair;
    switch (P.style) {
      case 'messy':
        front = `<path d="M-47 4 Q-54 -50 -8 -55 Q46 -60 48 4 Q42 -22 30 -28 L26 -16 L14 -32 L4 -18 L-8 -34 L-18 -18 L-28 -32 Q-42 -24 -47 4Z" fill="${H}" ${line}/><path d="M2 -54 Q-2 -76 14 -74 Q4 -66 12 -56" fill="${H}" ${line} stroke-width="2.4"/>`; break;
      case 'bob':
        back = `<path d="M-52 -14 Q-60 40 -44 54 H44 Q60 40 52 -14Z" fill="${H}" ${line}/>`;
        front = `<path d="M-50 10 Q-56 -56 0 -54 Q56 -56 50 10 Q46 -22 30 -30 Q4 -18 -10 -34 Q-28 -22 -40 -24 Q-48 -10 -50 10Z" fill="${H}" ${line}/>`; break;
      case 'pony':
        back = `<path d="M38 -30 Q74 -30 70 20 Q66 52 52 62 Q60 24 44 -8Z" fill="${H}" ${line}/>`;
        front = `<path d="M-48 4 Q-54 -54 0 -52 Q52 -54 48 2 Q40 -28 18 -34 Q-2 -20 -24 -32 Q-42 -22 -48 4Z" fill="${H}" ${line}/><circle cx="44" cy="-30" r="7" fill="#E8577E" ${line} stroke-width="2"/>`; break;
      case 'long':
        back = `<path d="M-46 -10 Q-62 60 -44 92 H44 Q62 60 46 -10Z" fill="${H}" ${line}/>`;
        front = `<path d="M-48 6 Q-54 -54 0 -52 Q52 -54 48 6 Q44 -24 26 -36 Q-10 -14 -40 -24 Q-46 -10 -48 6Z" fill="${H}" ${line}/>`; break;
      case 'short':
        front = `<path d="M-47 2 Q-52 -56 0 -54 Q52 -56 47 2 Q44 -26 34 -30 Q10 -44 -16 -30 Q-40 -26 -47 2Z" fill="${H}" ${line}/>` + (P.grey ? `<path d="M-44 -6 q2 -10 6 -14M40 -8 q-2 -8 -6 -12" stroke="#BDB6C4" stroke-width="3" fill="none"/>` : ''); break;
      case 'side':
        front = `<path d="M-47 4 Q-52 -56 -4 -55 Q52 -56 47 4 Q46 -22 36 -32 Q0 -40 -14 -36 Q-40 -28 -47 4Z" fill="${H}" ${line}/><path d="M-14 -36 Q-8 -50 -4 -54" stroke="#4A4048" stroke-width="2" fill="none"/>`; break;
      case 'cap':
        front = `<path d="M-46 6 Q-50 -18 -40 -26 L-34 -10 L-26 -24 Q-34 -6 -38 8Z M46 6 Q50 -18 40 -26 L36 -8 Q42 -2 40 8Z" fill="${H}" ${line} stroke-width="2.2"/>
          <path d="M-48 -18 Q-50 -62 0 -62 Q50 -62 48 -18 Q0 -30 -48 -18Z" fill="${P.cap}" ${line}/><path d="M-48 -20 Q-70 -22 -74 -10 Q-58 -12 -46 -12Z" fill="${shade(P.cap)}" ${line} stroke-width="2.4"/><circle cx="0" cy="-60" r="4" fill="${shade(P.cap)}" ${line} stroke-width="1.6"/>`; break;
      case 'bun':
        back = `<circle cx="0" cy="-48" r="20" fill="${H}" ${line}/>`;
        front = `<path d="M-47 4 Q-52 -50 0 -48 Q52 -50 47 4 Q40 -26 0 -32 Q-40 -26 -47 4Z" fill="${H}" ${line}/>`; break;
    }
    const wr = P.wrinkles ? `<path d="M-38 -4 q4 3 8 0M30 -4 q4 3 8 0M-12 -30 q12 -4 24 0" stroke="#D6A38F" stroke-width="2" fill="none"/>` : '';
    let gl = '';
    if (P.glasses === 'rect') gl = `<g fill="rgba(255,255,255,.22)" stroke="#1E1A22" stroke-width="3.2"><rect x="-31" y="-6" width="26" height="20" rx="5"/><rect x="5" y="-6" width="26" height="20" rx="5"/><path d="M-5 2 H5M-31 2 L-44 -2M31 2 L44 -2" fill="none"/></g>`;
    else if (P.glasses === 'round') gl = `<g fill="rgba(255,255,255,.22)" stroke="#9A5B3A" stroke-width="2.8"><circle cx="-17" cy="4" r="14"/><circle cx="17" cy="4" r="14"/><path d="M-3 3 H3M-31 2 L-44 -2M31 2 L44 -2" fill="none"/></g>`;
    else if (P.glasses === 'thin') gl = `<g fill="rgba(255,255,255,.15)" stroke="#6E6A86" stroke-width="2"><rect x="-30" y="-3" width="25" height="15" rx="4"/><rect x="5" y="-3" width="25" height="15" rx="4"/><path d="M-5 3 H5M-30 3 L-44 0M30 3 L44 0" fill="none"/></g>`;
    const ear = P.earring ? `<circle cx="-45" cy="20" r="3.4" fill="#FFD34E" stroke="${O}" stroke-width="1.4"/><circle cx="45" cy="20" r="3.4" fill="#FFD34E" stroke="${O}" stroke-width="1.4"/>` : '';
    const ry = P.young ? R : R + 2;
    const head = `<g transform="translate(0 ${-206 * k - 34})">${back}
      <circle cx="-45" cy="8" r="9" fill="${SKIN}" ${line}/><circle cx="45" cy="8" r="9" fill="${SKIN}" ${line}/>${ear}
      <ellipse rx="${R}" ry="${ry}" fill="${SKIN}" ${line}/>${P.stubble ? stubble() : ''}
      ${face(c.expr, { ex: 17, ey: 6, er: 9, by: -12, bl: 8, cx: 28, cy: 22, my: 24, mk: .9 })}${wr}${gl}${front}
      ${c.headset ? `<path d="M-48 0 Q-50 -62 0 -62 Q50 -62 48 0" fill="none" stroke="#2B2330" stroke-width="6"/><rect x="-56" y="-8" width="14" height="24" rx="6" fill="#3B3F4E" ${line} stroke-width="2"/><rect x="42" y="-8" width="14" height="24" rx="6" fill="#3B3F4E" ${line} stroke-width="2"/><path d="M-50 14 Q-44 40 -16 38" fill="none" stroke="#2B2330" stroke-width="3"/>` : ''}
      ${fx(c.fx, R)}</g>`;
    return body + armsSvg + hold + head;
  }
  function shade(hex, f = .8) {
    const n = parseInt(hex.slice(1), 16);
    const r = Math.round((n >> 16) * f), g = Math.round(((n >> 8) & 255) * f), b = Math.round((n & 255) * f);
    return '#' + ((1 << 24) + (r << 16) + (g << 8) + b).toString(16).slice(1);
  }

  /* ---------- Vịt cao su, bot AI, con bug ---------- */
  function duck(c) {   // vịt cao su: bạn debug thân thiết
    const e = c.expr || 'smile';
    const eyes = e === 'happy' || e === 'laugh' ? `<path d="M10 -50 q4 -6 8 0" fill="none" ${line} stroke-width="2.4"/>`
      : e === 'shock' ? `<circle cx="14" cy="-50" r="5" fill="#fff" ${line} stroke-width="2"/><circle cx="14" cy="-50" r="1.6" fill="${O}"/>`
      : e === 'deadpan' ? `<path d="M9 -50 h10" ${line} stroke-width="2.6"/>`
      : `<circle cx="14" cy="-50" r="3.4" fill="${O}"/><circle cx="13" cy="-51.5" r="1.2" fill="#fff"/>`;
    return `<ellipse cx="0" cy="-2" rx="30" ry="5" fill="rgba(0,0,0,.12)"/>
      <path d="M-30 -20 Q-34 -40 -22 -36 Q-6 -46 14 -34 Q32 -30 30 -14 Q26 0 0 0 Q-26 0 -30 -20Z" fill="#FFD43B" ${line}/>
      <path d="M-14 -22 Q0 -12 12 -22" fill="none" stroke="#E0A100" stroke-width="3"/>
      <circle cx="8" cy="-46" r="17" fill="#FFD43B" ${line}/>
      <path d="M22 -44 Q36 -44 36 -38 Q30 -32 20 -36Z" fill="#F29E38" ${line} stroke-width="2.4"/>${eyes}
      <ellipse cx="2" cy="-40" rx="4" ry="2.4" fill="${CHEEK}" opacity=".7"/>${fx(c.fx, 18).replace(/<g /, '<g transform="translate(8 -46)" ')}`;
  }
  function bot(c) {    // trợ lý AI, đầu là màn hình
    const e = c.expr || 'smile';
    return `<ellipse cx="0" cy="-2" rx="34" ry="5" fill="rgba(0,0,0,.1)"/>
      <g class="bob" style="--b:.4s">
      <path d="M-26 -74 Q-30 -30 -18 -24 H18 Q30 -30 26 -74Z" fill="#E6ECF5" ${line}/><circle cx="0" cy="-50" r="8" fill="#7FD0B0" ${line} stroke-width="2"/>
      <path d="M-26 -64 q-16 6 -14 22M26 -64 q16 6 14 22" fill="none" ${line} stroke-width="6"/><path d="M-26 -64 q-16 6 -14 22M26 -64 q16 6 14 22" fill="none" stroke="#E6ECF5" stroke-width="2.4"/>
      <path d="M0 -150 V-166" ${line}/><circle class="twinkle" cx="0" cy="-170" r="6" fill="#F5B83D" ${line} stroke-width="2"/>
      <rect x="-46" y="-152" width="92" height="74" rx="20" fill="#E6ECF5" ${line}/>
      <rect x="-36" y="-142" width="72" height="54" rx="14" fill="#23304A"/>
      <g transform="translate(0 -116)">${botFace(e)}</g>
      <g transform="translate(0 -116)">${fx(c.fx, 40)}</g></g>`;
  }
  function botFace(e) {
    const C = '#7FF0D0';
    const eyes = {
      happy: `<path d="M-22 -2 q8 -10 16 0M6 -2 q8 -10 16 0" fill="none" stroke="${C}" stroke-width="4" stroke-linecap="round"/>`,
      shock: `<circle cx="-14" cy="-4" r="7" fill="none" stroke="${C}" stroke-width="3.4"/><circle cx="14" cy="-4" r="7" fill="none" stroke="${C}" stroke-width="3.4"/>`,
      deadpan: `<path d="M-22 -4 h14M8 -4 h14" stroke="${C}" stroke-width="4" stroke-linecap="round"/>`,
      sad: `<path d="M-22 -8 l12 4M22 -8 l-12 4" stroke="${C}" stroke-width="4" stroke-linecap="round"/><circle cx="-14" cy="0" r="4" fill="${C}"/><circle cx="14" cy="0" r="4" fill="${C}"/>`,
      love: `<path d="M-14 4 c-10 -8 -8 -16 0 -10 c8 -6 10 2 0 10z M14 4 c-10 -8 -8 -16 0 -10 c8 -6 10 2 0 10z" fill="#F0627A"/>`,
    }[e] || `<rect class="blink" x="-19" y="-10" width="10" height="13" rx="4" fill="${C}"/><rect class="blink" x="9" y="-10" width="10" height="13" rx="4" fill="${C}"/>`;
    const m = e === 'sad' ? `<path d="M-8 16 q8 -6 16 0" fill="none" stroke="${C}" stroke-width="3.4" stroke-linecap="round"/>`
      : e === 'shock' ? `<circle cx="0" cy="14" r="4" fill="none" stroke="${C}" stroke-width="3"/>`
      : e === 'deadpan' ? `<path d="M-6 14 h12" stroke="${C}" stroke-width="3.4" stroke-linecap="round"/>`
      : `<path d="M-10 10 q10 10 20 0" fill="none" stroke="${C}" stroke-width="3.4" stroke-linecap="round"/>`;
    return eyes + `<g class="mouth">${m}</g>`;
  }
  function bug(c) {    // con bug: bọ cánh cứng tinh nghịch
    return `<ellipse cx="0" cy="-2" rx="34" ry="5" fill="rgba(0,0,0,.12)"/>
      <path d="M-20 -14 l-14 12M0 -12 v14M20 -14 l14 12" ${line} stroke-width="3.4"/>
      <ellipse cx="0" cy="-26" rx="30" ry="22" fill="#E2343B" ${line}/><path d="M0 -48 V-4" stroke="${O}" stroke-width="2.6"/>
      <g fill="${O}"><circle cx="-14" cy="-30" r="4.4"/><circle cx="14" cy="-22" r="4.4"/><circle cx="-10" cy="-14" r="3.2"/><circle cx="12" cy="-38" r="3"/></g>
      <circle cx="0" cy="-54" r="15" fill="#2B2330" ${line}/><path d="M-6 -66 Q-14 -84 -22 -84M6 -66 Q14 -84 22 -84" fill="none" ${line} stroke-width="2.6"/>
      <circle cx="-22" cy="-84" r="3.4" fill="#FFD34E" stroke="${O}" stroke-width="1.6"/><circle cx="22" cy="-84" r="3.4" fill="#FFD34E" stroke="${O}" stroke-width="1.6"/>
      <circle cx="-6" cy="-56" r="5" fill="#fff"/><circle cx="6" cy="-56" r="5" fill="#fff"/><circle cx="-5" cy="-55" r="2.4" fill="${O}"/><circle cx="7" cy="-55" r="2.4" fill="${O}"/>
      <path d="M-5 -47 q5 ${c.expr === 'sly' || c.expr === 'happy' || c.expr === 'laugh' ? 5 : -2} 10 0" fill="none" stroke="#fff" stroke-width="2"/>`;
  }

  /* ---------- Đồ vật ---------- */
  const codeLines = (x, y, w, n) => Array.from({ length: n }, (_, i) => `<rect x="${x + (i % 3) * 8}" y="${y + i * 9}" width="${w * (.45 + ((i * 37) % 50) / 100)}" height="4" rx="2" fill="${['#7FD0B0', '#F5B83D', '#8CCBF0', '#F48FB1'][i % 4]}"/>`).join('');
  const PROP = {
    desk: `<rect x="-170" y="-74" width="340" height="16" rx="4" fill="#E2C9A0" ${line}/><rect x="-164" y="-58" width="328" height="70" fill="#B8A688" ${line}/><path d="M-164 -36 H164" stroke="#A39274" stroke-width="2"/>`,
    keyboard: `<path d="M-40 -4 L-34 -16 H34 L40 -4Z" fill="#E6ECF5" ${line} stroke-width="2.4"/><path d="M-28 -12 H28M-32 -8 H32" stroke="#BDB6C4" stroke-width="2" stroke-dasharray="4 2"/>`,
    monitor: `<path d="M-8 -6 h16 l4 -24 h-24z" fill="#9AA3B0" ${line} stroke-width="2.4"/><rect x="-26" y="-8" width="52" height="8" rx="3" fill="#9AA3B0" ${line} stroke-width="2.4"/>
      <rect x="-62" y="-104" width="124" height="78" rx="6" fill="#2B2330" ${line}/><rect x="-56" y="-98" width="112" height="66" rx="2" fill="#1E2A40"/>{{screen}}`,
    laptop: `<path d="M-44 -2 H44 L50 4 H-50Z" fill="#BDC3CC" ${line} stroke-width="2.4"/><path d="M-40 -4 L-36 -54 H36 L40 -4Z" fill="#C9CED6" ${line}/><circle cx="0" cy="-30" r="8" fill="#FFD34E" stroke="${O}" stroke-width="1.6"/><path d="M5 -31 l5 1 -5 2z" fill="#F29E38"/><rect x="18" y="-48" width="12" height="9" rx="2" fill="#E8577E"/>`,
    mug: `<path d="M-12 -28 H12 V-6 Q12 0 6 0 H-6 Q-12 0 -12 -6Z" fill="#fff" ${line}/><path d="M12 -22 q12 0 10 9 q-2 5 -10 4" fill="none" ${line} stroke-width="2.6"/><path d="M-6 -16 h12" stroke="#3E7CB1" stroke-width="4"/><path class="steam" d="M-4 -34 q-5 -8 0 -14 M5 -34 q-5 -8 0 -14" stroke="#BDB6C4" stroke-width="2.4" fill="none"/>`,
    milktea: `<path d="M-13 -46 H13 L9 0 H-9Z" fill="#E8D2B0" ${line}/><path d="M-13 -46 Q0 -56 13 -46" fill="#F7F3EA" ${line} stroke-width="2.4"/><path d="M4 -52 L10 -72" stroke="#E8577E" stroke-width="5" stroke-linecap="round"/><g fill="#3B2620">${[[-5, -8], [3, -10], [-1, -15], [6, -5], [-6, -16]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2.8"/>`).join('')}</g>`,
    phone: `<rect x="-12" y="-42" width="24" height="42" rx="4" fill="#2B2330" ${line} stroke-width="2.4"/><rect x="-9" y="-38" width="18" height="32" rx="1.5" fill="#8CCBF0"/>{{screen}}`,
    sticky: `${[[-30, -60, '#FFE066', -6], [0, -66, '#F48FB1', 4], [30, -58, '#8FD3B6', -3], [-14, -30, '#9CCAF0', 5], [18, -28, '#FFE066', -4]].map(([x, y, c, r]) => `<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-14" y="-14" width="28" height="28" fill="${c}" stroke="${O}" stroke-width="2"/><path d="M-8 -4 H8M-8 3 H4" stroke="rgba(0,0,0,.35)" stroke-width="2"/></g>`).join('')}`,
    plant: `<path d="M-14 0 L-18 -26 H18 L14 0Z" fill="#C9694A" ${line}/><path d="M0 -26 Q-24 -60 -6 -70 Q0 -48 0 -26 Q4 -54 22 -64 Q24 -40 0 -26" fill="#5DBB63" ${line} stroke-width="2.4"/>`,
    cake: `<rect x="-30" y="-34" width="60" height="32" rx="4" fill="#FCE2EC" ${line}/><path d="M-30 -24 Q-22 -16 -15 -24 T0 -24 T15 -24 T30 -24" fill="none" stroke="#E8577E" stroke-width="3"/><rect x="-3" y="-52" width="6" height="18" fill="#7FB7E8" ${line} stroke-width="2"/><path class="pulse" d="M0 -64 q6 6 0 10 q-6 -4 0 -10z" fill="#F5B83D"/>`,
    gift: `<rect x="-22" y="-34" width="44" height="34" fill="#7FB7E8" ${line}/><rect x="-26" y="-42" width="52" height="10" fill="#9CCAF0" ${line}/><path d="M0 -42 V0" stroke="#E2343B" stroke-width="6"/><path d="M0 -42 q-16 -14 -12 0 M0 -42 q16 -14 12 0" fill="none" stroke="#E2343B" stroke-width="3.4"/>`,
    envelope: `<rect x="-16" y="-44" width="32" height="44" rx="3" fill="#E2343B" ${line}/><circle cx="0" cy="-22" r="8" fill="#FFD43B" stroke="#C99A1A" stroke-width="1.6"/>`,
    suitcase: `<rect x="-30" y="-56" width="60" height="54" rx="8" fill="#5B8FD9" ${line}/><path d="M-10 -56 V-66 H10 V-56" fill="none" ${line}/><path d="M-30 -30 H30" stroke="#3F6FB8" stroke-width="3"/>`,
    moto: `<circle cx="-40" cy="-22" r="20" fill="#3A3438" ${line}/><circle cx="40" cy="-22" r="20" fill="#3A3438" ${line}/><circle cx="-40" cy="-22" r="8" fill="#BDB6C4"/><circle cx="40" cy="-22" r="8" fill="#BDB6C4"/><path d="M-50 -40 Q-20 -70 20 -52 L44 -40 L30 -22 H-30Z" fill="#E2343B" ${line}/><path d="M-30 -58 H6" stroke="${O}" stroke-width="9" stroke-linecap="round"/><path d="M40 -42 L30 -78 H44" fill="none" ${line} stroke-width="4"/>`,
    trophy: `<path d="M-16 -50 H16 Q16 -24 0 -20 Q-16 -24 -16 -50Z" fill="#FFD43B" ${line}/><path d="M-16 -44 q-12 0 -8 10 q4 6 10 4M16 -44 q12 0 8 10 q-4 6 -10 4" fill="none" ${line} stroke-width="2.4"/><rect x="-4" y="-20" width="8" height="10" fill="#E0A100"/><rect x="-14" y="-10" width="28" height="8" fill="#8B5E3C" ${line} stroke-width="2"/>`,
    paper: `<rect x="-22" y="-30" width="44" height="30" fill="#fff" ${line} stroke-width="2.4"/><text x="0" y="-9" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="15" fill="#E2343B">{{n}}</text>`,
    clock: `<circle cx="0" cy="-30" r="28" fill="#fff" ${line}/><circle cx="0" cy="-30" r="22" fill="none" stroke="#EADFD3" stroke-width="2"/><path d="{{hands}}" ${line} stroke-width="3.4" fill="none"/><circle cx="0" cy="-30" r="3" fill="${O}"/>`,
    server: `<rect x="-36" y="-150" width="72" height="150" rx="4" fill="#2F3A52" ${line}/>${Array.from({ length: 6 }, (_, i) => `<rect x="-28" y="${-142 + i * 23}" width="56" height="17" rx="2" fill="#3B4866" stroke="#1E1A22" stroke-width="1.6"/><circle class="twinkle" style="animation-delay:${i * .3}s" cx="18" cy="${-133 + i * 23}" r="2.6" fill="${i === 3 ? '{{led}}' : '#7FF0D0'}"/><path d="M-22 ${-133 + i * 23} H4" stroke="#56628A" stroke-width="2"/>`).join('')}`,
    chair: `<path d="M-30 -150 Q-34 -100 -28 -70 H28 Q34 -100 30 -150 Q0 -160 -30 -150Z" fill="#3B3F4E" ${line}/><path d="M0 -70 V-20M-30 -4 L0 -20 L30 -4" stroke="${O}" stroke-width="5" fill="none"/>`,
    banhmi: `<path d="M-34 -8 Q-36 -26 -10 -28 Q24 -30 36 -16 Q36 -2 10 -2 Q-26 -2 -34 -8Z" fill="#E5A858" ${line}/><path d="M-20 -20 l6 -4M-4 -22 l6 -4M12 -20 l6 -4" stroke="#B87A30" stroke-width="2.4"/><path d="M-30 -8 Q0 -4 32 -12" stroke="#5DBB63" stroke-width="4" fill="none"/>`,
    pizza: `<path d="M0 -4 L-30 -50 Q0 -64 30 -50Z" fill="#F5C26B" ${line}/><path d="M-30 -50 Q0 -64 30 -50 L26 -44 Q0 -56 -26 -44Z" fill="#C9894A"/><g fill="#E2343B"><circle cx="-6" cy="-36" r="5"/><circle cx="8" cy="-24" r="4"/><circle cx="10" cy="-44" r="4"/></g>`,
    mic: `<path d="M0 0 V-90" stroke="#3B3F4E" stroke-width="5"/><ellipse cx="0" cy="-2" rx="22" ry="5" fill="#3B3F4E" ${line} stroke-width="2"/><rect x="-9" y="-118" width="18" height="30" rx="9" fill="#9AA3B0" ${line}/>`,
    screen: `<rect x="-90" y="-150" width="180" height="110" rx="6" fill="#fff" ${line}/><rect x="-82" y="-142" width="164" height="94" fill="#EAF2F8"/><text x="0" y="-104" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="20" fill="#3E7CB1">{{n}}</text><path d="M-50 -80 H50M-40 -68 H40" stroke="#BDB2C8" stroke-width="3"/><path d="M0 -40 V0M-30 0 L0 -40 L30 0" stroke="#9AA3B0" stroke-width="4" fill="none"/>`,
  };
  function prop(c) {
    let s = PROP[c.name] || '';
    const t = c.text != null ? String(c.text) : '';
    if (c.name === 'paper' || c.name === 'screen') s = s.replace('{{n}}', escX(t || '10'));
    if (c.name === 'monitor') {
      const scr = t ? `<text x="0" y="-58" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="${t.length > 6 ? 17 : 24}" fill="${/error|fail|500|404|down|bug|x/i.test(t) ? '#FF6B6B' : '#7FF0D0'}">${escX(t)}</text>` : codeLines(-50, -92, 70, 6);
      s = s.replace('{{screen}}', scr);
    }
    if (c.name === 'phone') s = s.replace('{{screen}}', t ? `<text x="0" y="-18" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="9" fill="#2B2330">${escX(t)}</text>` : '');
    if (c.name === 'server') s = s.split('{{led}}').join(c.alert ? '#FF4D4D' : '#7FF0D0');
    if (c.name === 'clock') {
      const [h, m] = (t || '3:00').split(':').map(Number);
      const a = ((h % 12) + m / 60) * 30 * Math.PI / 180, b = m * 6 * Math.PI / 180;
      s = s.replace('{{hands}}', `M0 -30 L${(Math.sin(a) * 12).toFixed(1)} ${(-30 - Math.cos(a) * 12).toFixed(1)}M0 -30 L${(Math.sin(b) * 18).toFixed(1)} ${(-30 - Math.cos(b) * 18).toFixed(1)}`);
    }
    return s;
  }
  function escX(s) { return String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch])); }
  const DRAW = { duck, bot, bug, prop };
  Object.keys(PEOPLE).forEach(k => { DRAW[k] = person; });

  /* ---------- Bối cảnh ---------- */
  const sky = (W, c = '#CFE8F5') => `<rect width="${W}" height="300" fill="${c}"/><g fill="#fff" opacity=".9"><ellipse cx="70" cy="34" rx="26" ry="9"/><ellipse cx="92" cy="28" rx="16" ry="9"/><ellipse cx="${W - 90}" cy="22" rx="22" ry="7"/></g>`;
  const floor = (y, c, l, step = 46) => `<rect y="${y}" width="400" height="${300 - y}" fill="${c}"/><path d="M0 ${y} H400" stroke="${O}" stroke-width="2.5"/>` + Array.from({ length: 10 }, (_, i) => `<path d="M${i * step} ${y} L${i * step - 26} 300" stroke="${l}" stroke-width="2"/>`).join('');
  const skyline = (x, y, w, h, night) => {
    const cols = night ? ['#2E3A5C', '#3A4670', '#28324F'] : ['#9EC3DE', '#B5D3E8', '#8DB4D2'];
    let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${night ? '#1B2038' : '#D7ECF8'}"/>`;
    const bs = [[0, .55, .18], [.16, .3, .2], [.34, .62, .14], [.46, .2, .22], [.66, .5, .16], [.8, .36, .22]];
    bs.forEach(([bx, by, bw], i) => {
      const X = x + bx * w, Y = y + by * h, Wd = bw * w;
      s += `<rect x="${X}" y="${Y}" width="${Wd}" height="${y + h - Y}" fill="${cols[i % 3]}"/>`;
      for (let yy = Y + 8; yy < y + h - 6; yy += 12) for (let xx = X + 5; xx < X + Wd - 6; xx += 10)
        if (!night || ((xx * 7 + yy * 3) % 5 < 2)) s += `<rect x="${xx}" y="${yy}" width="4" height="5" fill="${night ? '#FFE59A' : '#E9F4FB'}"/>`;
    });
    return s;
  };
  const bigWin = (x, y, w, h, night) => `${skyline(x, y, w, h, night)}<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="#5E6B7E" stroke-width="7"/><path d="M${x + w / 2} ${y} V${y + h}" stroke="#5E6B7E" stroke-width="5"/>`;
  const backDesks = (y, night) => Array.from({ length: 3 }, (_, i) => { const x = 236 + i * 56; return `<rect x="${x}" y="${y - 30}" width="40" height="26" rx="3" fill="${night ? '#1E1A22' : '#2B2330'}" stroke="${O}" stroke-width="2"/><rect x="${x + 3}" y="${y - 27}" width="34" height="20" fill="${night ? (i === 1 ? '#8CCBF0' : '#2E3A5C') : '#8CCBF0'}"/><path d="M${x + 20} ${y - 4} V${y}" stroke="${O}" stroke-width="3"/>`; }).join('') + `<rect x="226" y="${y}" width="174" height="10" fill="${night ? '#4A4458' : '#E2C9A0'}" stroke="${O}" stroke-width="2"/>`;
  function bg(name) {
    const W = 400;
    switch (name) {
      case 'office': return `<rect width="${W}" height="300" fill="#EAF1F3"/>${bigWin(20, 30, 170, 130)}
        ${backDesks(176)}<g transform="translate(206 236) scale(.9)">${PROP.plant}</g>
        <rect x="236" y="40" width="120" height="70" rx="4" fill="#fff" stroke="${O}" stroke-width="2.5"/><path d="M248 58 H300M248 72 H330M248 86 H316" stroke="#BDB2C8" stroke-width="3"/><circle cx="336" cy="58" r="7" fill="#7FD0B0"/>
        ${floor(236, '#B9C6D2', '#A7B5C2', 56)}`;
      case 'desk': return `<rect width="${W}" height="300" fill="#EAF1F3"/>${bigWin(240, 24, 140, 120)}
        <g transform="translate(60 60)">${PROP.sticky.replace(/translate\(/g, 'translate(')}</g>
        <rect x="120" y="40" width="80" height="54" rx="3" fill="#fff" stroke="${O}" stroke-width="2.5"/><path d="M130 56 h40M130 68 h56M130 80 h30" stroke="#BDB2C8" stroke-width="3"/>
        ${floor(236, '#B9C6D2', '#A7B5C2', 56)}`;
      case 'meeting': return `<rect width="${W}" height="300" fill="#F3EEE6"/>
        <rect x="70" y="26" width="260" height="140" rx="6" fill="#fff" stroke="#8A93A3" stroke-width="7"/>
        <g stroke="#3E7CB1" stroke-width="3" fill="none"><rect x="96" y="50" width="56" height="30" rx="4"/><rect x="186" y="50" width="56" height="30" rx="4"/><rect x="186" y="108" width="56" height="30" rx="4"/><path d="M152 65 H182M214 80 V104"/><path d="M176 60 l6 5 -6 5M209 98 l5 6 5 -6"/></g>
        ${[[276, 54, '#FFE066'], [300, 60, '#F48FB1'], [282, 92, '#8FD3B6'], [306, 100, '#FFE066'], [104, 110, '#9CCAF0']].map(([x, y, c]) => `<rect x="${x}" y="${y}" width="20" height="20" fill="${c}" stroke="${O}" stroke-width="1.6"/>`).join('')}
        <path d="M90 166 H310" stroke="#8A93A3" stroke-width="6"/><g transform="translate(30 236)">${PROP.plant}</g><g transform="translate(372 236)">${PROP.plant}</g>
        ${floor(236, '#CDBFA8', '#B9AA92', 56)}`;
      case 'pantry': return `<rect width="${W}" height="300" fill="#F2EBDD"/>
        ${Array.from({ length: 9 }, (_, i) => `<path d="M${i * 46 + 12} 60 V170" stroke="#E4D9C4" stroke-width="2"/>`).join('')}<path d="M0 60 H400M0 100 H400M0 140 H400" stroke="#E4D9C4" stroke-width="2"/>
        <rect x="20" y="20" width="110" height="34" rx="4" fill="#D9A35B" stroke="${O}" stroke-width="2.5"/><rect x="270" y="30" width="110" height="200" rx="6" fill="#E6ECF5" stroke="${O}" stroke-width="2.5"/><path d="M270 110 H380M366 60 V90M366 130 V170" stroke="${O}" stroke-width="2.5"/>
        <rect x="0" y="170" width="250" height="16" fill="#C9A06B" stroke="${O}" stroke-width="2.5"/><rect x="0" y="186" width="250" height="50" fill="#A7774B" stroke="${O}" stroke-width="2.5"/>
        <g transform="translate(70 170)"><rect x="-30" y="-80" width="60" height="80" rx="6" fill="#3B3F4E" stroke="${O}" stroke-width="2.5"/><rect x="-20" y="-70" width="40" height="18" rx="3" fill="#7FD0B0"/><rect x="-14" y="-36" width="28" height="10" fill="#2B2330"/><path d="M-12 -18 H12 L9 0 H-9Z" fill="#fff" stroke="${O}" stroke-width="2"/></g>
        <g transform="translate(180 170)">${PROP.mug}</g>${floor(236, '#D8CBB5', '#C4B59C', 50)}`;
      case 'server': return `<rect width="${W}" height="300" fill="#1C2236"/>
        ${[30, 110, 290, 370].map(x => `<g transform="translate(${x} 240) scale(1.1)">${PROP.server.split('{{led}}').join('#7FF0D0')}</g>`).join('')}
        <path d="M0 18 H400" stroke="#3B4866" stroke-width="10"/>${floor(240, '#2B3350', '#3B4866', 40)}`;
      case 'home': return `<rect width="${W}" height="300" fill="#F6EBD8"/>
        <rect x="260" y="30" width="110" height="100" fill="#CDE9F7" stroke="#7A5A3A" stroke-width="7"/><path d="M315 30 V130M260 80 H370" stroke="#7A5A3A" stroke-width="4"/>
        <rect x="24" y="30" width="120" height="150" fill="#C9A06B" stroke="${O}" stroke-width="2.5"/>${[64, 108, 152].map(y => `<path d="M24 ${y} H144" stroke="${O}" stroke-width="2.5"/>`).join('')}
        ${[[30, 36, '#E8577E'], [44, 40, '#3E7CB1'], [58, 34, '#F5B83D'], [80, 80, '#5DBB63'], [96, 76, '#9B7BC4'], [34, 120, '#F4A259'], [52, 116, '#3E7CB1']].map(([x, y, c]) => `<rect x="${x}" y="${y}" width="12" height="${(y < 60 ? 64 : y < 100 ? 108 : 152) - y}" fill="${c}" stroke="${O}" stroke-width="1.6"/>`).join('')}
        <g transform="translate(116 152)"><ellipse cx="0" cy="0" rx="14" ry="10" fill="#FFD43B" stroke="${O}" stroke-width="1.6"/></g>
        ${floor(236, '#D8BE93', '#C4A87A', 50)}`;
      case 'homenight': return `<rect width="${W}" height="300" fill="#3A3558"/>
        <rect x="260" y="30" width="110" height="100" fill="#1B1838" stroke="#4B4675" stroke-width="7"/><circle cx="340" cy="60" r="14" fill="#FFE9A8"/><path d="M315 30 V130M260 80 H370" stroke="#4B4675" stroke-width="4"/>
        <rect x="24" y="30" width="120" height="150" fill="#4B4675" stroke="${O}" stroke-width="2.5"/><path d="M24 64 H144M24 108 H144M24 152 H144" stroke="${O}" stroke-width="2.5"/>
        <path d="M200 0 L160 300 H340 Z" fill="#FFE9A8" opacity=".12"/>${floor(236, '#2F2A46', '#3E3860', 50)}`;
      case 'night': return `<rect width="${W}" height="300" fill="#2A2E45"/>${bigWin(20, 30, 170, 130, true)}${backDesks(176, true)}
        <rect x="236" y="40" width="120" height="70" rx="4" fill="#3A3E58" stroke="${O}" stroke-width="2.5"/>${floor(236, '#3A4058', '#464D68', 56)}`;
      case 'call': case 'callmute': return `<rect width="${W}" height="300" fill="#2B2F3A"/>
        <rect x="8" y="8" width="384" height="248" rx="12" fill="#F2EBDD" stroke="#4A5068" stroke-width="3"/>
        
        <rect x="290" y="16" width="94" height="58" rx="8" fill="#3B4866" stroke="#7FD0B0" stroke-width="2.5"/><circle cx="337" cy="40" r="11" fill="#FFE4D2"/><path d="M318 74 Q337 52 356 74" fill="#C2405A"/><path d="M326 36 Q337 22 348 36" fill="#3A2520"/>
        <rect x="290" y="80" width="94" height="58" rx="8" fill="#4A5068"/><circle cx="337" cy="104" r="11" fill="#FFE4D2"/><path d="M318 138 Q337 116 356 138" fill="#6B8E4E"/><path d="M326 100 Q337 88 348 100" fill="#2A221E"/>
        <rect x="0" y="262" width="400" height="38" fill="#1E2230"/>
        <g transform="translate(150 281)"><circle r="13" fill="${name === 'callmute' ? '#E2343B' : '#4A5068'}"/><rect x="-4" y="-8" width="8" height="12" rx="4" fill="#fff"/><path d="M-7 1 q7 9 14 0M0 6 v4" stroke="#fff" stroke-width="2" fill="none"/>${name === 'callmute' ? '<path d="M-9 -9 L9 9" stroke="#fff" stroke-width="2.6"/>' : ''}</g>
        <g transform="translate(200 281)"><circle r="13" fill="#4A5068"/><rect x="-8" y="-5" width="11" height="10" rx="2" fill="#fff"/><path d="M3 -2 l6 -3 v10 l-6 -3z" fill="#fff"/></g>
        <g transform="translate(250 281)"><rect x="-18" y="-11" width="36" height="22" rx="11" fill="#E2343B"/><path d="M-9 2 q9 -8 18 0" stroke="#fff" stroke-width="3" fill="none"/></g>`;
      case 'cafe': return `<rect width="${W}" height="300" fill="#E9D3BC"/>
        ${Array.from({ length: 8 }, (_, r) => Array.from({ length: 9 }, (_, i) => `<rect x="${i * 46 - (r % 2) * 23}" y="${r * 22}" width="44" height="20" fill="#D9B08C" opacity=".55"/>`).join('')).join('')}
        <rect x="140" y="30" width="120" height="80" rx="4" fill="#2F3A2E" stroke="#8B5E3C" stroke-width="6"/><path d="M156 52 H220M156 68 H240M156 84 H210" stroke="#F3EEE6" stroke-width="3"/>
        ${[60, 340].map(x => `<path d="M${x} 0 V30" stroke="${O}" stroke-width="2"/><path d="M${x - 18} 48 Q${x} 18 ${x + 18} 48Z" fill="#3E7CB1" stroke="${O}" stroke-width="2.5"/><circle cx="${x}" cy="52" r="6" fill="#FFE9A8"/>`).join('')}
        ${floor(236, '#9A6B4A', '#86593A', 50)}`;
      case 'party': return `<rect width="${W}" height="300" fill="#3B2A5C"/>
        <path d="M0 30 Q100 60 200 30 T400 30" stroke="#FFE59A" stroke-width="2" fill="none"/>${Array.from({ length: 12 }, (_, i) => `<circle class="twinkle" style="animation-delay:${(i % 4) * .3}s" cx="${i * 36 + 10}" cy="${30 + Math.sin(i * 1.05) * 14 + 10}" r="5" fill="${['#FFD43B', '#F48FB1', '#7FD0B0'][i % 3]}"/>`).join('')}
        <rect x="70" y="70" width="260" height="70" rx="8" fill="#C92A31" stroke="#FFD43B" stroke-width="5"/><g fill="#FFD43B">${[100, 150, 200, 250, 300].map((x, i) => `<path transform="translate(${x} 105)" d="M0 -14 l4 10 11 1 -8 7 3 11 -10 -6 -10 6 3 -11 -8 -7 11 -1z" opacity="${i % 2 ? .6 : 1}"/>`).join('')}</g>
        ${Array.from({ length: 26 }, (_, i) => `<rect x="${(i * 61) % 400}" y="${(i * 43) % 200 + 20}" width="6" height="3" fill="${['#FFD43B', '#F48FB1', '#7FD0B0', '#8CCBF0'][i % 4]}" transform="rotate(${i * 27} ${(i * 61) % 400} ${(i * 43) % 200 + 20})"/>`).join('')}
        <rect y="236" width="400" height="64" fill="#5A3E86"/><path d="M0 236 H400" stroke="${O}" stroke-width="2.5"/>`;
      case 'lobby': return `<rect width="${W}" height="300" fill="#EEF0F4"/>
        <rect x="150" y="30" width="100" height="44" rx="8" fill="#2F3A52" stroke="${O}" stroke-width="2.5"/><text x="200" y="60" text-anchor="middle" font-family="Baloo 2,system-ui" font-weight="800" font-size="22" fill="#7FF0D0">&lt;/&gt;</text>
        <rect x="290" y="40" width="80" height="196" fill="#C9CED6" stroke="${O}" stroke-width="2.5"/><path d="M330 40 V236" stroke="${O}" stroke-width="2.5"/><rect x="318" y="24" width="24" height="12" rx="3" fill="#2B2330"/><text x="330" y="34" text-anchor="middle" font-size="9" font-weight="800" fill="#FF6B6B" font-family="system-ui">8</text>
        <rect x="20" y="150" width="200" height="86" fill="#B87A48" stroke="${O}" stroke-width="2.5"/><rect x="14" y="140" width="212" height="14" rx="4" fill="#D9A35B" stroke="${O}" stroke-width="2.5"/>
        <g transform="translate(50 140)">${PROP.plant}</g>${floor(236, '#D6D9E0', '#C3C7D0', 60)}`;
      case 'street': return `${sky(W)}
        <rect x="0" y="40" width="130" height="200" fill="#F4B6A0" stroke="${O}" stroke-width="2.5"/><rect x="130" y="70" width="120" height="170" fill="#BFD8B8" stroke="${O}" stroke-width="2.5"/><rect x="250" y="30" width="150" height="210" fill="#F6D776" stroke="${O}" stroke-width="2.5"/>
        ${[[20, 70], [80, 70], [20, 140], [80, 140], [150, 100], [200, 100], [270, 60], [340, 60], [270, 130], [340, 130]].map(([x, y]) => `<rect x="${x}" y="${y}" width="34" height="40" fill="#BFE0F2" stroke="${O}" stroke-width="2"/>`).join('')}
        <path d="M0 26 Q120 50 240 30 T400 40M0 36 Q140 60 260 40 T400 52" stroke="${O}" stroke-width="1.6" fill="none"/><rect x="236" y="20" width="8" height="220" fill="#9AA3B0" stroke="${O}" stroke-width="2"/>
        ${floor(240, '#BDB6AD', '#A69E94', 60)}`;
      case 'rain': return `<rect width="${W}" height="300" fill="#A9BCCD"/><g fill="#8DA0B3"><ellipse cx="80" cy="30" rx="70" ry="24"/><ellipse cx="300" cy="24" rx="90" ry="26"/></g>
        <rect x="0" y="70" width="150" height="170" fill="#C9B98C" stroke="${O}" stroke-width="2.5"/><rect x="250" y="50" width="150" height="190" fill="#B5A6C9" stroke="${O}" stroke-width="2.5"/>
        ${[[20, 96], [90, 96], [270, 80], [340, 80], [270, 150], [340, 150]].map(([x, y]) => `<rect x="${x}" y="${y}" width="34" height="40" fill="#BFE0F2" stroke="${O}" stroke-width="2"/>`).join('')}
        <rect y="230" width="400" height="70" fill="#7E9BB0"/><path d="M0 230 q25 -6 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0" stroke="#E6F1FA" stroke-width="3" fill="none"/>
        <g class="rain" stroke="#E6F1FA" stroke-width="2" opacity=".85">${Array.from({ length: 34 }, (_, i) => `<path d="M${(i * 53) % 400} ${(i * 37) % 280} l-6 16"/>`).join('')}</g>`;
      case 'beach': return `${sky(W, '#BDE6F7')}<rect y="120" width="${W}" height="80" fill="#4FB8D8"/><path d="M0 120 H${W}" stroke="#3E9ABA" stroke-width="2"/><path d="M0 150 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>
        <rect y="200" width="${W}" height="100" fill="#F4DFAA"/><path d="M0 200 Q100 190 200 200 T400 198" stroke="${O}" stroke-width="2.5" fill="none"/><circle cx="340" cy="48" r="22" fill="#FFD84A"/>
        <rect x="40" y="70" width="140" height="30" rx="4" fill="#fff" stroke="${O}" stroke-width="2.5"/><path d="M60 70 V200M160 70 V200" stroke="#8B5E3C" stroke-width="4"/><path d="M56 86 H164" stroke="#3E7CB1" stroke-width="5" stroke-dasharray="10 6"/>`;
      case 'tet': return `<rect width="${W}" height="300" fill="#FCE3C8"/>
        <rect x="30" y="30" width="34" height="150" fill="#D62828" stroke="${O}" stroke-width="2.5"/><rect x="336" y="30" width="34" height="150" fill="#D62828" stroke="${O}" stroke-width="2.5"/>
        ${['Phúc', 'Lộc', 'Thọ'].map((t, i) => `<text x="47" y="${70 + i * 40}" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#FFD43B">${t}</text><text x="353" y="${70 + i * 40}" text-anchor="middle" font-family="Be Vietnam Pro,system-ui" font-weight="800" font-size="11" fill="#FFD43B">${['An', 'Khang', 'Vui'][i]}</text>`).join('')}
        <g transform="translate(200 40)"><path d="M0 0 V14" stroke="${O}" stroke-width="2"/><ellipse cx="0" cy="34" rx="22" ry="20" fill="#E2343B" stroke="${O}" stroke-width="2.5"/><path d="M-10 54 h20 v8 h-20z M0 62 v12" fill="#FFD43B" stroke="${O}" stroke-width="2"/></g>
        ${[[110, 120], [290, 110]].map(([x, y]) => `<g transform="translate(${x} ${y})"><path d="M0 0 V-40 M0 -30 L-26 -70 M0 -40 L20 -84" stroke="#6B4A2E" stroke-width="4" fill="none"/>${[[-26, -70], [20, -84], [8, -64], [-10, -52], [14, -40]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="6" fill="#FFD43B" stroke="#E0A100" stroke-width="1.4"/>`).join('')}</g>`).join('')}
        ${floor(236, '#C9694A', '#AE5639')}`;
      case 'countryside': return `${sky(W)}<path d="M0 150 Q100 110 200 140 T400 130 V300 H0Z" fill="#9CCF7E"/><path d="M0 190 H400 V300 H0Z" fill="#B8DE8C"/>${Array.from({ length: 8 }, (_, i) => `<path d="M${i * 54} 300 L${i * 54 + 30} 190" stroke="#94C474" stroke-width="2"/>`).join('')}
        <path d="M260 150 L310 110 L360 150Z" fill="#C9694A" stroke="${O}" stroke-width="2.5"/><rect x="270" y="150" width="80" height="40" fill="#F1E4CC" stroke="${O}" stroke-width="2.5"/>
        ${[[40, 150], [90, 140]].map(([x, y]) => `<path d="M${x} ${y + 40} Q${x + 4} ${y} ${x} ${y - 40}" stroke="#8B5E3C" stroke-width="6" fill="none"/><path d="M${x} ${y - 40} q-30 -6 -40 10 M${x} ${y - 40} q30 -8 40 8 M${x} ${y - 40} q-10 -24 -30 -26 M${x} ${y - 40} q14 -24 30 -22" stroke="#4E8F3A" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}`;
      case 'pink': return `<rect width="${W}" height="300" fill="#F8E1E4"/><path d="M0 220 H${W}" stroke="#EFC9CF" stroke-width="3"/>`;
      case 'blue': return `<rect width="${W}" height="300" fill="#DDEBF7"/><path d="M0 220 H${W}" stroke="#C3D7EA" stroke-width="3"/>`;
      case 'dark': return `<rect width="${W}" height="300" fill="#1C2236"/><g fill="#fff" opacity=".6">${Array.from({ length: 20 }, (_, i) => `<circle cx="${(i * 71) % 400}" cy="${(i * 29) % 160}" r="${1 + i % 2}"/>`).join('')}</g>`;
      default: return `<rect width="${W}" height="300" fill="#EEF2F4"/><path d="M0 220 H${W}" stroke="#DCE3E8" stroke-width="3"/>`;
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
    return `<svg class="scene" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${bg(p.bg)}${back.map(character).join('')}${people.map(character).join('')}${props.map((c, i) => character(c, people.length + i)).join('')}</svg>`;
  }
  function avatar(who, age, outfit) {
    const c = { who, expr: 'smile', pose: 'down', outfit, lanyard: 0 };
    const box = { duck: '-34 -70 72 72', bot: '-56 -178 112 112', bug: '-40 -100 80 80' }[who] || (who === 'coba' ? '-72 -310 144 144' : '-72 -330 144 144');
    return `<svg viewBox="${box}" aria-hidden="true">${DRAW[who](c)}</svg>`;
  }
  window.DIT = { sceneSVG, avatar, DRAW };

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
    id: { re: /^(id|in)[-_]/i, pref: /(id|in)[-_]ID/i, nice: /damayanti|gadis|google bahasa/i, bcp: 'id-ID', cps: 13 },
    th: { re: /^th[-_]/i, pref: /th[-_]TH/i, nice: /kanya|narisa|premwadee|achara|google ไทย/i, bcp: 'th-TH', cps: 9 },
    km: { re: /^km[-_]/i, pref: /km[-_]KH/i, nice: /sreymom|piseth|google/i, bcp: 'km-KH', cps: 8 },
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
  if (vs) vs.innerHTML = st.vs.map(v => `<div class="vs-row"><div class="vn"><small>Dân IT Việt hay nói</small>${esc(v.vn)}</div><div class="bad"><small>Dịch từng chữ</small><span lang="en">${esc(v.bad)}</span></div><div class="good"><small>Người bản xứ nói</small><span lang="en">${esc(v.good)}</span></div></div>`).join('');
  const cu = $('#culture');
  if (cu) cu.innerHTML = st.culture.map(c => `<div>${c}</div>`).join('');
  const qz = $('#quiz');
  if (qz) qz.innerHTML = st.quiz.map((q, qi) => `<div class="q" data-a="${q.a}"><p>${qi + 1}. ${q.q}</p><div class="opts">${q.opts.map((o, oi) => `<button type="button" data-i="${oi}" lang="${HL}">${esc(o)}</button>`).join('')}</div><div class="why">${q.why}</div></div>`).join('');
  qz && qz.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const q = b.closest('.q'); if (q.classList.contains('done')) return;
    const ok = +b.dataset.i === +q.dataset.a;
    b.classList.add(ok ? 'ok' : 'no');
    if (ok) { q.classList.add('done'); speak({ en: b.textContent, who: 'x' }); }
  });

  /* ---------- Giọng đọc ---------- */
  const synth = window.speechSynthesis;
  if (!synth) document.documentElement.classList.add('no-tts');
  let voices = [];
  const loadVoices = () => { voices = synth ? synth.getVoices().filter(v => LCFG.re.test(v.lang)) : []; };
  loadVoices(); synth && synth.addEventListener && synth.addEventListener('voiceschanged', loadVoices);
  const VOICE = { nguyen: { pitch: .85, rate: .97 }, tuan: { pitch: .6, rate: .93 }, park: { pitch: .7, rate: .9 }, bao: { pitch: 1.05, rate: 1.05 },
    thao: { pitch: 1.1, rate: 1 }, linh: { pitch: 1.3, rate: 1.02 }, vy: { pitch: 1.2, rate: .95 }, coba: { pitch: .9, rate: .85 },
    duck: { pitch: 1.9, rate: 1.1 }, bot: { pitch: 1.5, rate: 1.08 }, bug: { pitch: 1.8, rate: 1.2 } };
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
    const p = e.target.closest('[data-say]'); if (p) speak({ en: p.dataset.say, who: 'x' });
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
