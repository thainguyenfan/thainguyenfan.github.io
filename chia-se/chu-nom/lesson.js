/* Chữ Nôm · giao diện sáng/tối và phần ôn tập của mỗi bài (dữ liệu: window.NOM_QUIZ) */
(() => {
  'use strict';
  const root = document.documentElement, btn = document.getElementById('theme-btn');
  if (btn) {
    let saved = 'light';
    try { saved = JSON.parse(localStorage.getItem('ddn:theme')) || 'light'; } catch (e) {}
    const setTheme = dark => { root.setAttribute('data-theme', dark ? 'dark' : 'light'); btn.setAttribute('aria-pressed', dark ? 'true' : 'false'); };
    setTheme(saved === 'dark');
    btn.addEventListener('click', () => {
      const dark = root.getAttribute('data-theme') !== 'dark';
      setTheme(dark);
      try { localStorage.setItem('ddn:theme', JSON.stringify(dark ? 'dark' : 'light')); } catch (e) {}
    });
  }

  const Q = window.NOM_QUIZ, host = document.getElementById('quiz');
  if (!Q || !host || !window.NOM) return;
  const G = c => `<span class="ng">${NOM.glyph(c)}</span>`;
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const scoreEl = document.getElementById('score');
  let right = 0, total = 0, orderMsg = '';
  const tally = () => { scoreEl.textContent = (total ? `Đúng ${right} / ${total} câu trắc nghiệm. ` : '') + orderMsg; };

  const block = (title, hint) => {
    const h = document.createElement('h3'); h.textContent = title; host.appendChild(h);
    if (hint) { const p = document.createElement('p'); p.style.marginTop = '4px'; p.textContent = hint; host.appendChild(p); }
    const d = document.createElement('div'); d.className = 'quiz'; host.appendChild(d); return d;
  };
  const mk = (box, ask, opts, ans, why) => {
    const q = document.createElement('div'); q.className = 'q';
    q.innerHTML = `<div class="q__ask">${ask}</div><div class="q__opts"></div><p class="q__why" hidden></p>`;
    const o = q.querySelector('.q__opts');
    shuffle(opts).forEach(op => {
      const b = document.createElement('button'); b.type = 'button'; b.innerHTML = op.html; b.dataset.v = op.v;
      b.addEventListener('click', () => {
        o.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.v === ans) x.classList.add('ok'); });
        total++;
        if (op.v === ans) right++; else b.classList.add('no');
        const w = q.querySelector('.q__why'); w.hidden = false; w.textContent = (op.v === ans ? 'Đúng rồi! ' : 'Chưa đúng. ') + why;
        tally();
      });
      o.appendChild(b);
    });
    box.appendChild(q);
  };

  let n = 0;
  if (Q.read && Q.read.length) {
    const box = block(`${++n}. Nhìn chữ, chọn cách đọc`);
    const all = Q.read.map(x => x[1]);
    shuffle(Q.read).forEach(([c, r, why]) => {
      const pool = shuffle([...new Set(all.concat(Q.extra || []))].filter(x => x !== r)).slice(0, 3).concat(r);
      mk(box, `${G(c)}<span>Chữ này đọc là gì?</span>`, pool.map(v => ({ v, html: v })), r, why);
    });
  }
  if (Q.sound && Q.sound.length) {
    const box = block(`${++n}. Phần nào gợi âm?`);
    Q.sound.forEach(([c, r, y, a, why]) => {
      mk(box, `${G(c)}<span>Chữ “${r}”: phần nào gợi âm?</span>`,
        [y, a].map(([g, hv]) => ({ v: g, html: `${G(g)} ${hv}` })), a[0], why);
    });
  }
  if (Q.fill && Q.fill.length) {
    const box = block(`${++n}. Điền chữ còn thiếu vào câu`);
    const pool = [...new Set(Q.fill.map(f => f[1]).concat(Q.read.map(r => r[0])))];
    Q.fill.forEach(([line, ch, j, qn]) => {
      const shown = [...line].map((c, k) => k === j ? '<span class="gap">?</span>' : G(c)).join('');
      const opts = shuffle(pool.filter(x => x !== ch)).slice(0, 3).concat(ch);
      mk(box, `<span class="fill-line">${shown}</span><span class="fill-qn">${qn}</span>`,
        opts.map(v => ({ v, html: G(v) })), ch, `Câu đầy đủ: ${qn}`);
    });
  }
  if (Q.order && Q.order.chars) {
    const box = block(`${++n}. Xếp chữ thành câu “${Q.order.qn}”`, 'Bấm các chữ theo đúng thứ tự. Bấm vào chữ đã xếp để bỏ ra.');
    const line = document.createElement('div'); line.className = 'order-line'; line.setAttribute('aria-label', 'Câu đang xếp');
    const bank = document.createElement('div'); bank.className = 'order-bank';
    const msg = document.createElement('p'); msg.className = 'order-msg'; msg.setAttribute('aria-live', 'polite');
    box.append(line, bank, msg);
    const LINE = [...Q.order.chars];
    const SYL = Q.order.qn.split(/\s+/);
    const tile = (c, i) => { const b = document.createElement('button'); b.type = 'button'; b.dataset.i = i; b.setAttribute('aria-label', c); b.innerHTML = NOM.glyph(c); return b; };
    shuffle(LINE.map((c, i) => [c, i])).forEach(([c, i]) => bank.appendChild(tile(c, i)));
    const check = () => {
      const placed = [...line.children];
      [...bank.children].forEach(b => b.classList.remove('ok', 'no'));
      let good = 0;
      placed.forEach((b, k) => {
        const ok = LINE[+b.dataset.i] === LINE[k];
        b.classList.toggle('ok', ok); b.classList.toggle('no', !ok);
        if (ok) good++;
      });
      const full = placed.length === LINE.length;
      const win = full && good === LINE.length;
      line.classList.toggle('win', win);
      line.classList.toggle('lose', full && !win);
      if (win) msg.textContent = `✓ Chính xác: “${Q.order.qn}”.`;
      else if (full) msg.textContent = `Còn ${LINE.length - good} chữ sai chỗ (viền đỏ). Bấm vào chữ đó để bỏ ra rồi xếp lại.`;
      else if (placed.length && good < placed.length) msg.textContent = 'Chữ viền đỏ đang đứng sai chỗ.';
      else if (placed.length) msg.textContent = `Đúng rồi, tiếp tục: ${SYL.slice(0, placed.length).join(' ')}…`;
      else msg.textContent = '';
      msg.className = 'order-msg' + (win ? ' ok' : (full || good < placed.length) ? ' no' : '');
      orderMsg = win ? `Bạn đã xếp đúng: ${Q.order.qn}!` : '';
      tally();
    };
    bank.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { line.appendChild(b); check(); } });
    line.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { bank.appendChild(b); check(); } });
  }
})();
