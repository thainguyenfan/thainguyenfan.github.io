/* Chữ Nôm: vẽ chữ, hoạt hình thứ tự nét, bảng từng nét, ô tập tô.
   Cần window.NOM_STROKES (nom-strokes.js). Toạ độ chữ: ô 1024×1024. */
(() => {
  'use strict';
  const D = window.NOM_STROKES || {};
  const NS = 'http://www.w3.org/2000/svg';
  let uid = 0;

  const grid = `<g class="nw-grid"><rect x="8" y="8" width="1008" height="1008" rx="24"/>
    <path d="M512 8V1016M8 512H1016M8 8L1016 1016M1016 8L8 1016"/></g>`;

  const medPath = m => 'M' + m.map(p => p.join(' ')).join('L');

  /* Chữ tĩnh. opt.roles: tô màu phần nghĩa/âm. opt.hi: nét tô đỏ. opt.upto: chỉ hiện tới nét này */
  function glyph(ch, opt = {}) {
    const g = D[ch];
    if (!g) return `<span class="nw-miss">${ch}</span>`;
    const paths = g.s.map((d, i) => {
      let cls = '';
      if (opt.roles && g.k) { const r = opt.roles[+g.k[i]]; cls = r === 'y' ? 'r-y' : r === 'a' ? 'r-a' : ''; }
      if (opt.upto != null) cls = i < opt.upto ? 'done' : i === opt.upto ? 'hi' : 'todo';
      if (opt.hi != null) cls = i === opt.hi ? 'hi' : 'dim';
      return `<path d="${d}"${cls ? ` class="${cls}"` : ''}/>`;
    }).join('');
    return `<svg class="nw-glyph" viewBox="0 0 1024 1024" aria-hidden="true">${opt.grid ? grid : ''}${paths}</svg>`;
  }

  /* Hoạt hình: mỗi nét là một đường dày chạy dọc trục nét, bị cắt theo đường viền nét */
  function writer(el) {
    const ch = el.dataset.c, g = D[ch];
    if (!g) return;
    const id = 'nw' + (++uid);
    const n = g.s.length;
    el.innerHTML = `
      <div class="nw-stage">
        <svg viewBox="0 0 1024 1024" role="img" aria-label="Thứ tự nét chữ ${ch}, ${n} nét">
          ${grid}
          <defs>${g.s.map((d, i) => `<clipPath id="${id}c${i}"><path d="${d}"/></clipPath>`).join('')}</defs>
          <g class="nw-ghost">${g.s.map(d => `<path d="${d}"/>`).join('')}</g>
          <g class="nw-ink">${g.m.map((m, i) => `<path d="${medPath(m)}" clip-path="url(#${id}c${i})"/>`).join('')}</g>
          <g class="nw-num"></g>
        </svg>
        <canvas class="nw-pad" width="600" height="600" hidden></canvas>
      </div>
      <div class="nw-ctl">
        <button type="button" data-a="play" class="pri"><svg viewBox="0 0 24 24"><path d="M7 5v14l12-7z"/></svg>Viết mẫu</button>
        <button type="button" data-a="prev" aria-label="Nét trước"><svg viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <span class="nw-count" aria-live="polite">0 / ${n}</span>
        <button type="button" data-a="next" aria-label="Nét tiếp"><svg viewBox="0 0 24 24"><path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <button type="button" data-a="pad" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M4 20l4-1 11-11-3-3L5 16z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Tập tô</button>
        <button type="button" data-a="clear" hidden>Xoá</button>
      </div>`;
    const ink = [...el.querySelectorAll('.nw-ink path')];
    const nums = el.querySelector('.nw-num');
    const count = el.querySelector('.nw-count');
    const lens = ink.map(p => p.getTotalLength());
    let shown = 0, anims = [], token = 0;

    const setStroke = (i, on, color) => {
      const L = lens[i] + 300;
      ink[i].style.strokeDasharray = `${L} ${L}`;
      ink[i].style.strokeDashoffset = on ? 0 : L + 100;
      ink[i].classList.toggle('cur', !!color);
    };
    const label = () => {
      count.textContent = `${shown} / ${n}`;
      nums.innerHTML = g.m.slice(0, shown).map((m, i) =>
        `<g><circle cx="${m[0][0]}" cy="${m[0][1]}" r="40"/><text x="${m[0][0]}" y="${m[0][1] + 15}">${i + 1}</text></g>`).join('');
    };
    const stopAll = () => { token++; anims.forEach(a => a.cancel()); anims = []; };
    const showUpTo = k => {
      stopAll(); shown = Math.max(0, Math.min(n, k));
      ink.forEach((_, i) => setStroke(i, i < shown, i === shown - 1));
      label();
    };
    const animate = async (i, t) => {
      const L = lens[i] + 300;
      ink[i].style.strokeDasharray = `${L} ${L}`;
      ink[i].classList.add('cur');
      const a = ink[i].animate([{ strokeDashoffset: L + 100 }, { strokeDashoffset: 0 }],
        { duration: 250 + lens[i] * 0.9, easing: 'ease-in-out', fill: 'forwards' });
      anims.push(a);
      try { await a.finished; } catch (e) { return false; }
      if (t !== token) return false;
      ink[i].style.strokeDashoffset = 0;
      a.cancel();
      return true;
    };
    const play = async () => {
      showUpTo(0);
      const t = token;
      for (let i = 0; i < n; i++) {
        if (i) ink[i - 1].classList.remove('cur');
        if (!(await animate(i, t))) return;
        shown = i + 1; label();
        await new Promise(r => setTimeout(r, 160));
        if (t !== token) return;
      }
      ink[n - 1].classList.remove('cur');
    };
    const step = async d => {
      if (d < 0) return showUpTo(shown - 1);
      if (shown >= n) return;
      showUpTo(shown);
      const t = token;
      if (shown) ink[shown - 1].classList.remove('cur');
      if (await animate(shown, t)) { shown++; label(); }
    };

    /* ô tập tô */
    const pad = el.querySelector('.nw-pad'), ctx = pad.getContext('2d');
    const clearBtn = el.querySelector('[data-a=clear]');
    let drawing = false;
    const pos = e => { const r = pad.getBoundingClientRect(); return [(e.clientX - r.left) * pad.width / r.width, (e.clientY - r.top) * pad.height / r.height]; };
    pad.addEventListener('pointerdown', e => {
      drawing = true; pad.setPointerCapture(e.pointerId);
      const [x, y] = pos(e); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + .1, y); ctx.stroke();
    });
    pad.addEventListener('pointermove', e => { if (!drawing) return; const [x, y] = pos(e); ctx.lineTo(x, y); ctx.stroke(); });
    ['pointerup', 'pointercancel'].forEach(t => pad.addEventListener(t, () => { drawing = false; }));
    const padStyle = () => {
      ctx.lineCap = ctx.lineJoin = 'round'; ctx.lineWidth = 26;
      ctx.strokeStyle = getComputedStyle(el).getPropertyValue('--nw-pen').trim() || '#1d1530';
    };

    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const a = b.dataset.a;
      if (a === 'play') play();
      else if (a === 'prev') step(-1);
      else if (a === 'next') step(1);
      else if (a === 'clear') ctx.clearRect(0, 0, pad.width, pad.height);
      else if (a === 'pad') {
        const on = pad.hidden;
        pad.hidden = !on; clearBtn.hidden = !on; b.setAttribute('aria-pressed', on);
        el.classList.toggle('padding', on);
        if (on) { showUpTo(0); padStyle(); }
      }
    });
    showUpTo(n);
    ink[n - 1].classList.remove('cur'); nums.innerHTML = '';
    el._play = play;
  }

  /* Bảng từng nét: ô k hiện các nét đã viết, nét thứ k tô đỏ */
  function strip(el) {
    const ch = el.dataset.c, g = D[ch];
    if (!g) return;
    el.innerHTML = g.s.map((_, k) =>
      `<figure>${glyph(ch, { upto: k, grid: true })}<figcaption>${k + 1}</figcaption></figure>`).join('');
  }

  function init(root = document) {
    root.querySelectorAll('.ng[data-c]').forEach(el => {
      const o = {};
      if (el.dataset.hi) o.hi = +el.dataset.hi;
      if (el.dataset.roles) o.roles = el.dataset.roles;
      if ('grid' in el.dataset) o.grid = true;
      el.innerHTML = [...el.dataset.c].map(c => glyph(c, o)).join('');
      if (!el.hasAttribute('aria-label') && !el.closest('[aria-hidden]')) el.setAttribute('aria-label', el.dataset.c);
      el.setAttribute('role', 'img');
    });
    root.querySelectorAll('.nw[data-c]').forEach(writer);
    root.querySelectorAll('.nw-strip[data-c]').forEach(strip);
  }

  window.NOM = { glyph, init };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => init());
  else init();
})();
