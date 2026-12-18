/* TOEIC Part 6 · sáng/tối, bài tập tương tác (kéo thả, điền, sắp xếp, chèn câu, tìm lỗi, nối cặp…),
   đoạn văn kiểu Part 6 có chỗ trống sống và đề tổng hợp có đồng hồ.
   Dữ liệu: window.T6 = {id, tasks, ps, qt}  ·  window.T6_BANK = {ps, qt} (trang đề tổng hợp) */
(() => {
  'use strict';
  const root = document.documentElement, $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const h = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const store = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  const blank = s => s.replace(/_{3,}/g, '<span class="bl">-------</span>');

  /* ---- sáng / tối ---- */
  const tbtn = $('#theme-btn');
  if (tbtn) {
    let saved = 'light';
    try { saved = JSON.parse(localStorage.getItem('ddn:theme')) || 'light'; } catch (e) {}
    const setTheme = dark => { root.setAttribute('data-theme', dark ? 'dark' : 'light'); tbtn.setAttribute('aria-pressed', dark ? 'true' : 'false'); };
    setTheme(saved === 'dark');
    tbtn.addEventListener('click', () => {
      const dark = root.getAttribute('data-theme') !== 'dark';
      setTheme(dark);
      store.set('ddn:theme', JSON.stringify(dark ? 'dark' : 'light'));
    });
  }

  /* ---- đánh dấu bài đã làm trong mục lục ---- */
  $$('.toc__it[data-id]').forEach(a => { const v = store.get('t6:best:' + a.dataset.id); if (v) a.querySelector('em').textContent = '✓ ' + v; });

  /* ================= BỘ MÁY KÉO THẢ =================
     Thẻ .tok nằm trong một .task có controller (ctl). Kéo thẻ thả vào [data-drop],
     hoặc chạm thẻ (chọn) rồi chạm chỗ đặt. ctl.drop(tok, zone, ref) quyết định. */
  const CTL = new WeakMap();
  let sel = null, drag = null;
  const clearSel = () => { if (sel) sel.classList.remove('sel'); sel = null; };
  const zoneAt = (x, y, task) => {
    const el = document.elementFromPoint(x, y);
    if (!el) return {};
    const zone = el.closest('[data-drop]');
    if (!zone || !task.contains(zone)) return {};
    const ref = el.closest('.tok');
    return { zone, ref: ref && zone.contains(ref) ? ref : null };
  };
  document.addEventListener('pointerdown', e => {
    const tok = e.target.closest('.tok');
    if (!tok || tok.dataset.lock || e.button > 0) return;
    const task = tok.closest('.task'); if (!task || !CTL.get(task)) return;
    drag = { tok, task, x: e.clientX, y: e.clientY, ghost: null, id: e.pointerId };
  });
  document.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    if (!drag.ghost) {
      if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 6) return;
      const r = drag.tok.getBoundingClientRect();
      drag.dx = drag.x - r.left; drag.dy = drag.y - r.top;
      drag.ghost = drag.tok.cloneNode(true); drag.ghost.classList.add('ghost'); drag.ghost.classList.remove('sel');
      drag.ghost.style.width = r.width + 'px';
      document.body.appendChild(drag.ghost); drag.tok.classList.add('lift'); clearSel();
    }
    e.preventDefault();
    drag.ghost.style.left = (e.clientX - drag.dx) + 'px'; drag.ghost.style.top = (e.clientY - drag.dy) + 'px';
    $$('.over', drag.task).forEach(z => z.classList.remove('over'));
    const { zone } = zoneAt(e.clientX, e.clientY, drag.task); if (zone) zone.classList.add('over');
  }, { passive: false });
  const endDrag = e => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = drag; drag = null;
    if (!d.ghost) return; // là một cú chạm: để sự kiện click xử lý
    d.ghost.remove(); d.tok.classList.remove('lift');
    $$('.over', d.task).forEach(z => z.classList.remove('over'));
    d.tok.dataset.dragged = '1'; setTimeout(() => delete d.tok.dataset.dragged, 0);
    const { zone, ref } = zoneAt(e.clientX, e.clientY, d.task);
    if (zone && ref !== d.tok) CTL.get(d.task).drop(d.tok, zone, ref);
  };
  document.addEventListener('pointerup', endDrag);
  document.addEventListener('pointercancel', e => { if (drag && drag.ghost) { drag.ghost.remove(); drag.tok.classList.remove('lift'); } drag = null; });
  document.addEventListener('click', e => {
    const tok = e.target.closest('.tok');
    if (tok && tok.dataset.dragged) return;
    const task = e.target.closest('.task'); const ctl = task && CTL.get(task);
    if (!ctl) return;
    if (tok && !tok.dataset.lock) {
      // chạm thẻ trong dòng sắp xếp khi đang chọn thẻ khác → chèn trước nó
      if (sel && sel !== tok && tok.parentElement.dataset.drop === 'line' && sel.closest('.task') === task) { ctl.drop(sel, tok.parentElement, tok); clearSel(); return; }
      if (ctl.tap && ctl.tap(tok)) return;
      if (sel === tok) { clearSel(); return; }
      clearSel(); sel = tok; tok.classList.add('sel'); return;
    }
    const zone = e.target.closest('[data-drop]');
    if (zone && sel && sel.closest('.task') === task) { ctl.drop(sel, zone, null); clearSel(); }
  });
  const mkTok = (w, extra) => { const t = h('button', 'tok', w); t.type = 'button'; t.dataset.w = w; Object.assign(t.dataset, extra || {}); return t; };

  /* ---- khung chung của một bài tập ---- */
  const KIND = { sort: 'Kéo thả · phân loại', fill: 'Kéo thả · điền từ', order: 'Kéo thả · sắp xếp câu', fix: 'Bấm chọn · tìm lỗi sai', match: 'Bấm chọn · nối cặp', flip: 'Thẻ lật · ghi nhớ', speed: 'Thử thách tốc độ', type: 'Gõ đáp án · tự nhớ lại', spot: 'Săn manh mối', insert: 'Kéo thả · chèn câu' };
  const HINT = {
    sort: 'Kéo từng thẻ vào đúng nhóm (trên điện thoại: chạm thẻ rồi chạm nhóm). Xong bấm Kiểm tra.',
    fill: 'Kéo thẻ từ vào chỗ trống, hoặc chạm thẻ rồi chạm chỗ trống. Chạm thẻ đã đặt để gỡ ra.',
    order: 'Kéo các thẻ lên dòng trên theo đúng thứ tự. Thả lên một thẻ để chèn trước nó; chạm thẻ trên dòng để trả xuống.',
    fix: 'Mỗi câu có đúng một chỗ sai. Bấm vào từ sai.',
    match: 'Bấm một ô bên trái rồi bấm ô hợp với nó bên phải.',
    flip: 'Đọc mặt trước, tự trả lời trong đầu, bấm thẻ để lật. “Chưa nhớ” đưa thẻ về cuối hàng để gặp lại.',
    speed: 'Bấm Bắt đầu, rồi chọn nhóm đúng nhanh nhất có thể (có thể dùng phím số). Kỷ lục được lưu trên máy bạn.',
    type: 'Tự gõ đáp án, Enter để chấm từng câu, hoặc bấm Kiểm tra để chấm tất cả.',
    spot: 'Bấm vào mọi từ là “manh mối” quyết định đáp án. Số bên cạnh cho biết còn bao nhiêu manh mối.',
    insert: 'Kéo câu màu cam vào đúng khe ⊕ trong đoạn (hoặc chạm câu rồi chạm khe). Câu đúng phải “bắt tay” được cả câu trước và câu sau.',
  };
  function frame(t, n) {
    const box = h('div', 'task');
    box.innerHTML = `<div class="task__h"><span class="task__k">${KIND[t.type]}</span><span class="task__t">${n}. ${t.title}</span></div><p class="task__hint">${t.hint || HINT[t.type]}</p>`;
    return box;
  }
  function bar(box, onCheck, onReset) {
    const b = h('div', 'task__bar');
    if (onCheck) { const c = h('button', 'btn btn--main', 'Kiểm tra'); c.type = 'button'; c.onclick = onCheck; b.appendChild(c); }
    const r = h('button', 'btn', 'Làm lại'); r.type = 'button'; r.onclick = onReset; b.appendChild(r);
    const res = h('span', 'task__res'); b.appendChild(res); box.appendChild(b);
    return (txt, good) => { res.textContent = txt; res.className = 'task__res' + (txt ? (good ? ' good' : ' bad') : ''); };
  }

  /* ---- 1. phân loại ---- */
  function sortTask(t, n) {
    const box = frame(t, n);
    const pool = h('div', 'pool'); pool.dataset.drop = 'pool';
    const bk = h('div', 'buckets');
    const zones = t.buckets.map((b, i) => { const z = h('div', 'bucket pos-' + (b.pos || 'x'), `<div class="bucket__h">${b.name}</div><div class="bucket__in"></div>`); z.dataset.drop = 'b'; z.dataset.i = i; bk.appendChild(z); return z; });
    box.append(pool, bk);
    const fill = () => { pool.innerHTML = ''; zones.forEach(z => $('.bucket__in', z).innerHTML = ''); shuffle(t.items).forEach(it => pool.appendChild(mkTok(it.w, { b: it.b }))); };
    const say = bar(box, () => {
      const left = $$('.tok', pool).length; let ok = 0, all = 0;
      zones.forEach((z, i) => $$('.tok', z).forEach(tk => { all++; const good = +tk.dataset.b === i; tk.classList.toggle('ok', good); tk.classList.toggle('no', !good); if (good) ok++; }));
      say(left ? `Còn ${left} thẻ chưa đặt. Đúng ${ok}/${all} thẻ đã đặt.` : (ok === all ? `Chính xác cả ${all} thẻ!` : `Đúng ${ok}/${all}. Thẻ đỏ đang nằm sai nhóm, kéo lại rồi kiểm tra tiếp.`), !left && ok === all);
    }, () => { fill(); say(''); });
    CTL.set(box, { drop(tok, zone) { tok.classList.remove('ok', 'no'); (zone.dataset.drop === 'b' ? $('.bucket__in', zone) : pool).appendChild(tok); } });
    fill(); return box;
  }

  /* ---- 2. điền từ ---- */
  function fillTask(t, n) {
    const box = frame(t, n);
    const pool = h('div', 'pool'); pool.dataset.drop = 'pool';
    const lines = h('div', 'fills');
    t.lines.forEach((ln, i) => {
      const d = h('div', 'fl');
      d.innerHTML = `<span class="fl__n">${i + 1}.</span>` + ln.s.replace(/_{3,}/, `<span class="slot" data-drop="slot" data-a="${ln.a.replace(/"/g, '&quot;')}"></span>`) + '<span class="fl__fix"></span>';
      lines.appendChild(d);
    });
    box.append(lines, pool);
    const fillPool = () => { pool.innerHTML = ''; $$('.slot', lines).forEach(s => { s.innerHTML = ''; s.className = 'slot'; }); $$('.fl__fix', lines).forEach(f => f.textContent = ''); shuffle(t.lines.map(l => l.a).concat(t.extra || [])).forEach(w => pool.appendChild(mkTok(w))); };
    const say = bar(box, () => {
      let ok = 0, empty = 0;
      $$('.slot', lines).forEach(s => {
        const tk = $('.tok', s); const fx = s.parentElement.querySelector('.fl__fix');
        if (!tk) { empty++; s.className = 'slot'; fx.textContent = ''; return; }
        const good = tk.dataset.w === s.dataset.a; s.className = 'slot ' + (good ? 'ok' : 'no'); if (good) ok++;
        fx.textContent = good ? '' : '';
      });
      const all = t.lines.length;
      say(empty ? `Còn ${empty} chỗ trống. Đúng ${ok}/${all - empty}.` : (ok === all ? `Chính xác cả ${all} câu!` : `Đúng ${ok}/${all}. Ô viền đỏ chưa đúng.`), !empty && ok === all);
    }, () => { fillPool(); say(''); });
    const showAns = h('button', 'btn', 'Xem đáp án'); showAns.type = 'button';
    showAns.onclick = () => $$('.slot', lines).forEach(s => { const fx = s.parentElement.querySelector('.fl__fix'); fx.textContent = '→ ' + s.dataset.a; });
    $('.task__bar', box).insertBefore(showAns, $('.task__res', box));
    CTL.set(box, {
      drop(tok, zone) {
        if (zone.dataset.drop === 'slot') { const old = $('.tok', zone); if (old && old !== tok) pool.appendChild(old); zone.className = 'slot'; zone.appendChild(tok); }
        else pool.appendChild(tok);
      },
      tap(tok) { if (tok.parentElement.classList.contains('slot')) { tok.parentElement.className = 'slot'; pool.appendChild(tok); return true; } return false; },
    });
    fillPool(); return box;
  }

  /* ---- 3. sắp xếp câu ---- */
  function orderTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'orders' + (t.vert ? ' orders--vert' : ''));
    const rows = t.items.map((it, i) => {
      const r = h('div', 'or');
      r.innerHTML = `<div class="or__n">Câu ${i + 1}</div>`;
      const line = h('div', 'or__line'); line.dataset.drop = 'line';
      const pool = h('div', 'pool'); pool.dataset.drop = 'pool';
      const vn = h('div', 'or__vn', it.vn || ''); const ans = h('div', 'or__ans'); ans.hidden = true;
      r.append(line, vn, pool, ans); wrap.appendChild(r);
      return { it, line, pool, ans };
    });
    box.appendChild(wrap);
    const reset = () => rows.forEach(R => {
      R.line.innerHTML = ''; R.line.className = 'or__line'; R.pool.innerHTML = ''; R.ans.hidden = true;
      let order = shuffle(R.it.w.map((w, i) => i)); if (order.every((v, i) => v === i) && order.length > 1) order.reverse();
      order.forEach(i => R.pool.appendChild(mkTok(R.it.w[i])));
    });
    const say = bar(box, () => {
      let ok = 0;
      rows.forEach(R => {
        const got = $$('.tok', R.line).map(x => x.dataset.w).join(' '), want = R.it.w.join(' ');
        const done = !$$('.tok', R.pool).length, good = got === want || (R.it.alt || []).includes(got);
        R.line.className = 'or__line' + (done ? (good ? ' ok' : ' no') : '');
        R.ans.hidden = !done || good; R.ans.textContent = '✓ ' + (t.vert ? R.it.w.map((x, k) => (k + 1) + '. ' + x).join('  ') : want) + (R.it.why ? ' · ' + R.it.why : '');
        if (done && good) ok++;
      });
      say(ok === rows.length ? `Chính xác cả ${ok} câu!` : `Đúng ${ok}/${rows.length} câu.`, ok === rows.length);
    }, () => { reset(); say(''); });
    CTL.set(box, {
      drop(tok, zone, ref) {
        const R = rows.find(R => R.line === zone || R.pool === zone);
        if (!R || !R.line.parentElement.contains(tok)) return; // chỉ trong cùng câu
        R.line.classList.remove('ok', 'no');
        if (zone === R.line && ref) zone.insertBefore(tok, ref); else zone.appendChild(tok);
      },
      tap(tok) {
        const R = rows.find(R => R.line.parentElement.contains(tok));
        if (!R) return false;
        R.line.classList.remove('ok', 'no');
        if (tok.parentElement === R.line) { if (!sel) { R.pool.appendChild(tok); return true; } return false; }
        R.line.appendChild(tok); clearSel(); return true; // chạm thẻ dưới → nối vào cuối câu
      },
    });
    reset(); return box;
  }

  /* ---- 4. tìm lỗi sai ---- */
  function fixTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'fixes'); box.appendChild(wrap);
    let ok = 0, done = 0;
    const say = bar(box, null, () => build());
    function build() {
      wrap.innerHTML = ''; ok = 0; done = 0; say('');
      t.items.forEach((it, i) => {
        const d = h('div', 'fx');
        const s = h('div', 'fx__s', `<span class="p5q__n">${i + 1}.</span>`);
        let tries = 0;
        it.t.forEach((w, j) => {
          const sp = h('span', 'fx__w', w); sp.tabIndex = 0; sp.setAttribute('role', 'button');
          const pick = () => {
            if (d.classList.contains('done')) return;
            if (j === it.bad) {
              sp.classList.add('ok'); sp.insertAdjacentHTML('afterend', `<span class="fx__fix">${it.fix}</span>`);
              d.classList.add('done'); d.appendChild(h('div', 'fx__why', it.why)); done++; if (!tries) ok++;
            } else {
              tries++; sp.classList.remove('no'); void sp.offsetWidth; sp.classList.add('no');
              if (tries >= 2) { s.children[it.bad + 1].click(); }
            }
            if (done === t.items.length) say(`Tìm đúng ngay lần đầu ${ok}/${done} câu.`, ok === done);
          };
          sp.onclick = pick; sp.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } };
          s.appendChild(sp); s.appendChild(document.createTextNode(' '));
        });
        d.appendChild(s); wrap.appendChild(d);
      });
    }
    build(); return box;
  }

  /* ---- 5. nối cặp ---- */
  const PAIRC = ['--n', '--a', '--d', '--pr', '--c', '--pn', '--v', '--x'];
  function matchTask(t, n) {
    const box = frame(t, n);
    const m = h('div', 'match'); box.appendChild(m);
    const say = bar(box, null, () => build());
    function build() {
      m.innerHTML = ''; say('');
      const L = h('div', 'match__col'), R = h('div', 'match__col'); m.append(L, R);
      let pick = null, made = 0, miss = 0;
      const mk = (txt, side, i) => { const b = h('button', 'mt', txt); b.type = 'button'; b.dataset.i = i; b.dataset.side = side; return b; };
      t.pairs.forEach((p, i) => L.appendChild(mk(p[0], 'L', i)));
      shuffle(t.pairs.map((p, i) => [p[1], i])).forEach(([txt, i]) => R.appendChild(mk(txt, 'R', i)));
      m.onclick = e => {
        const b = e.target.closest('.mt'); if (!b || b.disabled) return;
        if (!pick || pick.dataset.side === b.dataset.side) { if (pick) pick.classList.remove('sel'); pick = b; b.classList.add('sel'); return; }
        if (pick.dataset.i === b.dataset.i) {
          const c = `var(${PAIRC[made % PAIRC.length]})`;
          [pick, b].forEach(x => { x.classList.remove('sel'); x.disabled = true; x.dataset.pair = made; x.style.borderColor = c; x.style.background = `color-mix(in srgb, ${c} 14%, transparent)`; });
          made++; pick = null;
          if (made === t.pairs.length) say(miss ? `Xong! Nhầm ${miss} lần.` : 'Hoàn hảo, không nhầm lần nào!', !miss);
        } else { miss++; b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); }
      };
    }
    build(); return box;
  }

  /* ---- 6. thẻ lật: nhớ thì bỏ ra, chưa nhớ thì quay lại cuối hàng ---- */
  function flipTask(t, n) {
    const box = frame(t, n);
    const w = h('div', 'flip'); box.appendChild(w);
    const card = h('button', 'flip__card', '<div class="flip__in"><div class="flip__f"></div><div class="flip__b"></div></div>'); card.type = 'button';
    const left = h('div', 'flip__left');
    const btns = h('div', 'flip__btns');
    const no = h('button', 'btn btn--no', '↺ Chưa nhớ'), ok = h('button', 'btn btn--ok', '✓ Nhớ rồi'); no.type = ok.type = 'button';
    btns.append(no, ok); w.append(card, left, btns);
    let deck, seen;
    const show = () => {
      card.classList.remove('on');
      if (!deck.length) { $('.flip__f', card).innerHTML = '<small>Xong</small>Bạn đã nhớ hết bộ thẻ! 🎉'; $('.flip__b', card).innerHTML = ''; btns.hidden = true; left.textContent = `Lật tổng cộng ${seen} lần.`; say('Hoàn thành bộ thẻ.', true); return; }
      btns.hidden = false;
      setTimeout(() => { $('.flip__f', card).innerHTML = '<small>Mặt trước · bấm để lật</small>' + deck[0].f; $('.flip__b', card).innerHTML = '<small>Mặt sau</small>' + deck[0].b; }, card.classList.contains('on') ? 250 : 0);
      left.textContent = `Còn ${deck.length} thẻ`;
    };
    card.onclick = () => { if (deck.length) card.classList.toggle('on'); };
    no.onclick = () => { seen++; deck.push(deck.shift()); show(); };
    ok.onclick = () => { seen++; deck.shift(); show(); };
    const say = bar(box, null, () => { deck = shuffle(t.cards); seen = 0; say(''); show(); });
    deck = shuffle(t.cards); seen = 0; show();
    return box;
  }

  /* ---- 7. thử thách tốc độ ---- */
  function speedTask(t, n) {
    const box = frame(t, n);
    const secs = t.secs || 45, key = 't6:speed:' + (T && T.id) + ':' + n;
    const w = h('div', 'speed');
    w.innerHTML = `<div class="speed__top"><span>Điểm <b class="sp-s">0</b> · Chuỗi <b class="sp-k">0</b></span><span>Kỷ lục <b class="sp-b">${store.get(key) || 0}</b></span><span><b class="sp-t">${secs}</b> giây</span></div><div class="speed__time"><i style="width:100%"></i></div><div class="speed__w"><div><small>Sẵn sàng?</small>Bấm “Bắt đầu”</div></div><div class="speed__cats"></div>`;
    box.appendChild(w);
    const cats = $('.speed__cats', w), word = $('.speed__w', w), tl = $('.speed__time i', w);
    const cb = t.cats.map((c, i) => { const b = h('button', 'pos-' + (c.pos || 'x'), `${c.name}<kbd>phím ${i + 1}</kbd>`); b.type = 'button'; b.disabled = true; b.dataset.i = i; cats.appendChild(b); return b; });
    let on = false, deck = [], cur, score = 0, streak = 0, left = secs, timer, lock = false;
    const next = () => { if (!deck.length) deck = shuffle(t.items); cur = deck.pop(); word.className = 'speed__w'; word.innerHTML = `<div>${cur.w}</div>`; lock = false; };
    const stop = () => {
      on = false; clearInterval(timer); cb.forEach(b => b.disabled = true);
      const best = +(store.get(key) || 0); if (score > best) store.set(key, score);
      $('.sp-b', w).textContent = Math.max(best, score);
      word.className = 'speed__w'; word.innerHTML = `<div>Hết giờ! ${score} điểm${score > best ? ' · kỷ lục mới 🏆' : ''}<small>Bấm Bắt đầu để chơi lại</small></div>`;
      go.disabled = false;
    };
    const answer = i => {
      if (!on || lock) return; lock = true;
      const good = i === cur.c;
      if (good) { score++; streak++; } else streak = 0;
      $('.sp-s', w).textContent = score; $('.sp-k', w).textContent = streak;
      word.classList.add(good ? 'ok' : 'no');
      if (!good) word.innerHTML = `<div>${cur.w}<small>→ ${t.cats[cur.c].name}${cur.why ? ' · ' + cur.why : ''}</small></div>`;
      setTimeout(() => on && next(), good ? 220 : 1300);
    };
    cats.onclick = e => { const b = e.target.closest('button'); if (b) answer(+b.dataset.i); };
    box.addEventListener('keydown', e => { const k = +e.key; if (on && k >= 1 && k <= t.cats.length) { e.preventDefault(); answer(k - 1); } });
    const bb = h('div', 'task__bar'); const go = h('button', 'btn btn--main', 'Bắt đầu'); go.type = 'button'; bb.appendChild(go); box.appendChild(bb);
    go.onclick = () => {
      on = true; score = 0; streak = 0; left = secs; deck = []; go.disabled = true;
      $('.sp-s', w).textContent = 0; $('.sp-k', w).textContent = 0; $('.sp-t', w).textContent = left; tl.style.width = '100%';
      cb.forEach(b => b.disabled = false); cb[0].focus(); next();
      timer = setInterval(() => { left--; $('.sp-t', w).textContent = left; tl.style.width = (left / secs * 100) + '%'; if (left <= 0) stop(); }, 1000);
    };
    return box;
  }

  /* ---- 8. gõ đáp án ---- */
  const norm = s => s.trim().toLowerCase().replace(/\s+/g, ' ').replace(/[’']/g, "'");
  function typeTask(t, n) {
    const box = frame(t, n);
    const w = h('div', 'types'); box.appendChild(w);
    const rows = t.items.map((it, i) => {
      const d = h('div', 'ty');
      d.innerHTML = `<div class="ty__q"><span class="p5q__n">${i + 1}.</span>${blank(it.q)}</div><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Đáp án câu ${i + 1}" placeholder="${it.ph || 'gõ đáp án'}"><div class="ty__fb" hidden></div>`;
      const inp = $('input', d), fb = $('.ty__fb', d);
      const check = () => {
        if (!inp.value.trim()) return null;
        const good = it.a.map(norm).includes(norm(inp.value));
        inp.className = good ? 'ok' : 'no'; fb.hidden = false;
        fb.innerHTML = (good ? '✓ ' : `✗ Đáp án: <b>${it.a[0]}</b>. `) + (it.why || '');
        return good;
      };
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); check(); const nx = rows[i + 1]; if (nx) nx.inp.focus(); } });
      w.appendChild(d); return { inp, fb, check };
    });
    const say = bar(box, () => {
      const r = rows.map(r => r.check()); const ok = r.filter(x => x).length, empty = r.filter(x => x == null).length;
      say(empty ? `Đúng ${ok}. Còn ${empty} ô chưa gõ.` : ok === rows.length ? `Chính xác cả ${ok} câu!` : `Đúng ${ok}/${rows.length}.`, !empty && ok === rows.length);
    }, () => { rows.forEach(r => { r.inp.value = ''; r.inp.className = ''; r.fb.hidden = true; }); say(''); });
    return box;
  }

  /* ---- 9. săn dấu hiệu: bấm mọi từ là manh mối ---- */
  function spotTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'fixes'); box.appendChild(wrap);
    const say = bar(box, null, () => build());
    function build() {
      wrap.innerHTML = ''; say(''); let done = 0, miss = 0;
      t.items.forEach((it, i) => {
        const d = h('div', 'fx'); const s = h('div', 'fx__s', `<span class="p5q__n">${i + 1}.</span>`);
        let found = 0; const cnt = h('span', 'fx__cnt', `0/${it.hit.length}`);
        it.t.forEach((w, j) => {
          const sp = h('span', 'fx__w', w); sp.tabIndex = 0; sp.setAttribute('role', 'button');
          const pick = () => {
            if (d.classList.contains('done') || sp.classList.contains('hit')) return;
            if (it.hit.includes(j)) {
              sp.classList.add('hit'); found++; cnt.textContent = `${found}/${it.hit.length}`;
              if (found === it.hit.length) { d.classList.add('done'); d.appendChild(h('div', 'fx__why', it.why)); done++; if (done === t.items.length) say(miss ? `Xong! Bấm nhầm ${miss} lần.` : 'Hoàn hảo, không bấm nhầm lần nào!', !miss); }
            } else { miss++; sp.classList.remove('no'); void sp.offsetWidth; sp.classList.add('no'); }
          };
          sp.onclick = pick; sp.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } };
          s.appendChild(sp); s.appendChild(document.createTextNode(' '));
        });
        s.appendChild(cnt); d.appendChild(s); wrap.appendChild(d);
      });
    }
    build(); return box;
  }

  /* ---- 10. chèn câu: kéo câu vào đúng khe trong đoạn ---- */
  function insertTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'ins'); box.appendChild(wrap);
    let done = 0, miss = 0;
    const say = bar(box, null, () => build());
    function build() {
      wrap.innerHTML = ''; done = 0; miss = 0; say('');
      t.items.forEach((it, i) => {
        const d = h('div', 'in'); d.dataset.i = i;
        const para = h('div', 'in__p', `<span class="p5q__n">${i + 1}.</span>`);
        const zone = j => { const z = h('span', 'in__z', '<i>⊕</i>'); z.dataset.drop = 'z'; z.dataset.j = j; z.setAttribute('role', 'button'); z.setAttribute('aria-label', 'Khe số ' + (j + 1)); return z; };
        it.ss.forEach((x, j) => { para.appendChild(zone(j)); para.appendChild(h('span', 'in__s', x + ' ')); });
        para.appendChild(zone(it.ss.length));
        const pool = h('div', 'pool in__pool'); pool.dataset.drop = 'pool';
        pool.appendChild(mkTok(it.s));
        const why = h('div', 'fx__why'); why.hidden = true; why.innerHTML = it.why;
        d.append(para, pool, why); wrap.appendChild(d);
      });
    }
    CTL.set(box, {
      drop(tok, zone) {
        const d = tok.closest('.in'); if (!d || !d.contains(zone) || zone.dataset.drop !== 'z') return;
        const it = t.items[+d.dataset.i];
        if (+zone.dataset.j === it.at) {
          zone.className = 'in__z ok'; zone.innerHTML = ''; tok.dataset.lock = 1; tok.classList.add('ok'); zone.appendChild(tok);
          $$('.in__z:not(.ok)', d).forEach(z => z.remove());
          $('.fx__why', d).hidden = false; $('.in__pool', d).remove(); done++;
          if (done === t.items.length) say(miss ? `Xong! Đặt nhầm ${miss} lần.` : 'Hoàn hảo, không đặt nhầm lần nào!', !miss);
        } else {
          miss++; zone.classList.remove('no'); void zone.offsetWidth; zone.classList.add('no');
        }
      },
    });
    build(); return box;
  }

  const T = window.T6, tasksHost = $('#tasks');
  if (T && tasksHost && T.tasks) {
    const F = { sort: sortTask, fill: fillTask, order: orderTask, fix: fixTask, match: matchTask, flip: flipTask, speed: speedTask, type: typeTask, spot: spotTask, insert: insertTask };
    T.tasks.forEach((t, i) => tasksHost.appendChild(F[t.type](t, i + 1)));
  }

  /* ================= ĐOẠN VĂN PART 6 ================= */
  const L = 'ABCD';
  const strip = s => { const d = document.createElement('div'); d.innerHTML = s; return d.textContent; };
  function passageCard(P, n0, QT, opts) {
    opts = opts || {};
    const w = h('div', 'pg');
    const head = P.head.length ? `<dl class="doc__head">${P.head.map(([a, b]) => `<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl>` : '';
    w.innerHTML = `<div class="pg__lab">Questions ${n0}–${n0 + 3} refer to the following ${P.kind}.</div>
      <article class="doc doc--${P.kind.replace(/\s+/g, '-')}"><div class="doc__top"><span class="doc__ic">${P.ic}</span><span class="doc__k">${P.kind}</span></div>${head}${P.title ? `<h4 class="doc__title">${P.title}</h4>` : ''}<div class="doc__body">${P.body}</div></article>
      <div class="pg__qs"></div>${P.vn && !opts.exam ? `<details class="pg__vn"><summary>Tóm tắt nội dung bằng tiếng Việt</summary><p>${P.vn}</p></details>` : ''}`;
    const qs = $('.pg__qs', w), gaps = [];
    $$('.gap', w).forEach(g => { const k = +g.dataset.k; g.innerHTML = `<b>${n0 + k}</b><span class="gap__t">-------</span>`; g.tabIndex = 0; g.setAttribute('role', 'button'); gaps[k] = g; });
    w.cards = P.qs.map((q, k) => {
      const c = h('div', 'p6q' + (q.t === 'chen' ? ' p6q--s' : ''));
      const long = q.t === 'chen' || q.o.some(o => strip(o).length > 34);
      c.innerHTML = `<div class="p6q__h"><span class="p5q__n">${n0 + k}.</span><span class="p6q__t" hidden>${QT[q.t] || ''}</span></div><div class="p5q__o${long ? ' p5q__o--1' : ''}"></div>`;
      const o = $('.p5q__o', c);
      q.o.forEach((op, i) => { const b = h('button', '', `<i>(${L[i]})</i><span>${op}</span>`); b.type = 'button'; b.dataset.i = i; o.appendChild(b); });
      const why = h('div', 'p5q__why'); why.hidden = true;
      why.innerHTML = `<b>Đáp án (${L[q.a]}).</b> ${q.why}` + (opts.link && opts.link[q.t] ? `<a class="p5q__tag" href="${opts.link[q.t].href}">Ôn dạng: ${opts.link[q.t].t} →</a>` : '');
      c.appendChild(why);
      const g = gaps[k], gt = $('.gap__t', g);
      g.onclick = () => { c.scrollIntoView({ behavior: 'smooth', block: 'center' }); c.classList.remove('flash'); void c.offsetWidth; c.classList.add('flash'); };
      g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); g.onclick(); } };
      c.onmouseenter = () => g.classList.add('on'); c.onmouseleave = () => g.classList.remove('on');
      c.pick = i => { $$('button', o).forEach(b => b.classList.toggle('pick', +b.dataset.i === i)); g.className = 'gap pick' + (q.t === 'chen' ? ' gap--s' : ''); gt.innerHTML = q.o[i]; };
      c.reveal = picked => {
        $$('button', o).forEach(b => { b.disabled = true; b.classList.remove('pick'); if (+b.dataset.i === q.a) b.classList.add('ok'); });
        if (picked != null && picked !== q.a) o.children[picked].classList.add('no');
        why.hidden = false; $('.p6q__t', c).hidden = false;
        const good = picked === q.a;
        g.className = 'gap ' + (good ? 'ok' : 'no') + (q.t === 'chen' ? ' gap--s' : '');
        gt.innerHTML = (picked != null && !good ? `<s>${q.o[picked]}</s> ` : '') + q.o[q.a];
      };
      c.q = q; qs.appendChild(c); return c;
    });
    return w;
  }

  const PS = T && T.ps, pHost = $('#p6');
  if (PS && pHost) {
    const statR = $('#st-right'), statN = $('#st-done'), clock = $('#st-time'), avg = $('#st-avg'), meter = $('#st-meter');
    const N = PS.length * 4;
    let right, done, t0, timer;
    const tick = () => { const s = Math.floor((Date.now() - t0) / 1000); clock.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
    const start = () => {
      pHost.innerHTML = ''; right = 0; done = 0; t0 = null; clearInterval(timer); clock.textContent = '0:00'; avg.textContent = '–';
      statR.textContent = 0; statN.textContent = `0/${N}`; meter.style.width = 0; $('#p6-end').textContent = '';
      shuffle(PS).forEach((P, pi) => {
        const w = passageCard(P, pi * 4 + 1, T.qt);
        w.cards.forEach(c => $('.p5q__o', c).addEventListener('click', e => {
          const b = e.target.closest('button'); if (!b || b.disabled) return;
          if (!t0) { t0 = Date.now(); timer = setInterval(tick, 1000); }
          const k = +b.dataset.i; c.reveal(k); done++; if (k === c.q.a) right++;
          statR.textContent = right; statN.textContent = `${done}/${N}`; meter.style.width = (done / N * 100) + '%';
          avg.textContent = Math.round((Date.now() - t0) / 1000 / done) + ' giây';
          if (done === N) {
            clearInterval(timer); tick();
            const prev = store.get('t6:best:' + T.id); const pr = prev ? +prev.split('/')[0] : -1;
            if (right > pr) store.set('t6:best:' + T.id, `${right}/${N}`);
            const pct = right / N;
            $('#p6-end').textContent = `Bạn đúng ${right}/${N} câu. ` + (pct >= .9 ? 'Rất chắc tay! Dạng này bạn đã nắm vững.' : pct >= .7 ? 'Khá tốt. Đọc lại giải thích các câu sai rồi làm lại nhé.' : 'Xem lại phần hình minh hoạ phía trên, rồi bấm Làm lại.');
          }
        }));
        pHost.appendChild(w);
      });
    };
    $('#p6-reset').onclick = () => { start(); $('#luyen-tap').scrollIntoView({ behavior: 'smooth' }); };
    start();
  }

  /* ================= ĐỀ TỔNG HỢP ================= */
  const BANK = window.T6_BANK, exam = $('#exam');
  if (BANK && exam) {
    const setup = $('#ex-setup'), run = $('#ex-run'), qHost = $('#ex-qs'), result = $('#ex-result');
    const clock = $('#ex-clock'), cnt = $('#ex-count'), meter = $('#ex-meter');
    const QT = Object.fromEntries(Object.entries(BANK.qt).map(([k, v]) => [k, v.t]));
    let cards = [], picks = [], timer, left, total;
    const pickSet = n => { // ưu tiên đoạn từ các dạng khác nhau
      const by = {}; shuffle(BANK.ps).forEach(p => (by[p.lid] = by[p.lid] || []).push(p));
      const groups = shuffle(Object.values(by)); const out = [];
      while (out.length < n && groups.some(g => g.length)) groups.forEach(g => { if (g.length && out.length < n) out.push(g.pop()); });
      return out;
    };
    const fmt = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    const finish = () => {
      clearInterval(timer);
      run.hidden = true; result.hidden = false;
      let right = 0; const per = {};
      cards.forEach((c, i) => {
        const ok = picks[i] === c.q.a; if (ok) right++;
        const p = per[c.q.t] = per[c.q.t] || { t: BANK.qt[c.q.t].t, href: BANK.qt[c.q.t].href, ok: 0, n: 0 }; p.n++; if (ok) p.ok++;
        c.reveal(picks[i]);
        if (picks[i] == null) $('.p5q__why', c).insertAdjacentHTML('afterbegin', '<b style="color:var(--r700)">Bỏ trống. </b>');
      });
      $('#ex-score').innerHTML = `${right}<small> / ${cards.length} câu</small>`;
      const used = total - left;
      $('#ex-note').textContent = `Thời gian dùng ${fmt(Math.max(0, used))} · trung bình ${Math.round(Math.max(0, used) / cards.length)} giây/câu. ` +
        (right / cards.length >= .9 ? 'Part 6 của bạn đã ở mức rất cao.' : right / cards.length >= .7 ? 'Khá tốt. Xem biểu đồ dưới để biết dạng nào cần ôn lại.' : 'Hãy ôn lại các dạng có thanh ngắn nhất ở biểu đồ dưới.');
      const bars = $('#ex-bars'); bars.innerHTML = '';
      Object.values(per).sort((a, b) => a.ok / a.n - b.ok / b.n).forEach(p => {
        const pc = p.ok / p.n, col = pc >= .8 ? '#16A34A' : pc >= .5 ? '#F59E0B' : '#DC2626';
        bars.insertAdjacentHTML('beforeend', `<div class="bars__r"><a href="${p.href}">${p.t}</a><div class="bars__t"><i style="width:${Math.max(4, pc * 100)}%;background:${col}"></i></div><span class="bars__v">${p.ok}/${p.n}</span></div>`);
      });
      const best = +(store.get('t6:exam') || 0); if (right / cards.length * 100 > best) store.set('t6:exam', Math.round(right / cards.length * 100));
      result.scrollIntoView({ behavior: 'smooth' });
    };
    const begin = n => {
      const ps = pickSet(n); cards = []; total = left = ps.length * 4 * 30;
      setup.hidden = true; result.hidden = true; run.hidden = false; qHost.hidden = false; qHost.innerHTML = '';
      ps.forEach((P, pi) => {
        const w = passageCard(P, 131 + pi * 4, QT, { exam: true, link: BANK.qt });
        w.cards.forEach(c => cards.push(c)); qHost.appendChild(w);
      });
      picks = new Array(cards.length).fill(null);
      cnt.textContent = `0/${cards.length}`; meter.style.width = 0; clock.textContent = fmt(left); clock.classList.remove('low');
      cards.forEach((c, i) => $('.p5q__o', c).addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b || b.disabled) return;
        picks[i] = +b.dataset.i; c.pick(picks[i]);
        const k = picks.filter(x => x != null).length; cnt.textContent = `${k}/${cards.length}`; meter.style.width = (k / cards.length * 100) + '%';
      }));
      clearInterval(timer);
      timer = setInterval(() => { left--; clock.textContent = fmt(Math.max(0, left)); clock.classList.toggle('low', left <= 60); if (left <= 0) finish(); }, 1000);
      exam.scrollIntoView({ behavior: 'smooth' });
    };
    $$('[data-n]', setup).forEach(b => b.onclick = () => begin(+b.dataset.n));
    $('#ex-submit').onclick = () => {
      const blanks = picks.filter(x => x == null).length;
      if (blanks && !$('#ex-submit').dataset.sure) { $('#ex-submit').dataset.sure = 1; $('#ex-submit').textContent = `Còn ${blanks} câu trống, bấm lần nữa để nộp`; return; }
      delete $('#ex-submit').dataset.sure; $('#ex-submit').textContent = 'Nộp bài'; finish();
    };
    $('#ex-again').onclick = () => { result.hidden = true; qHost.hidden = true; setup.hidden = false; exam.scrollIntoView({ behavior: 'smooth' }); };
    const best = store.get('t6:exam'); if (best) $('#ex-best').textContent = `Điểm cao nhất của bạn: ${best}%.`;
  }
})();
