/* TOEIC Nghe (Part 1–4) · sáng/tối, giọng đọc trình duyệt nhiều vai và nhiều giọng,
   bài tập tương tác (kéo thả, nối, phân loại…) và các kiểu bài nghe: chọn tranh, hỏi đáp,
   hội thoại / bài nói, phân biệt âm, chép chính tả, điền từ khi nghe, nhại theo.
   Dữ liệu: window.TN = {id, part, lv, tasks, items}  ·  window.TN_BANK (trang đề) */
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
  $$('.toc__it[data-id]').forEach(a => { const v = store.get('tn:best:' + a.dataset.id); if (v) a.querySelector('em').textContent = '✓ ' + v; });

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
    const secs = t.secs || 45, key = 'tn:speed:' + (window.TN && TN.part + '-' + TN.id) + ':' + n;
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

  /* ================= GIỌNG ĐỌC ================= */
  const TTS = (() => {
    const synth = window.speechSynthesis;
    const BAD = /bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|albert|fred|junior|ralph|kathy|grandma|grandpa|rocko|hysterical|deranged|princess/i;
    const FEM = /samantha|karen|moira|tessa|\bflo\b|sandy|shelley|\bava\b|allison|susan|zoe|serena|\bkate\b|martha|catherine|victoria|fiona|veena|nicky|female|aria|jenny|libby|sonia|natasha|clara|michelle|emma|zira|hazel|heera|google us english|\bnora\b|\blisa\b/i;
    const MAL = /daniel|rishi|eddy|reed|\balex\b|\btom\b|evan|nathan|oliver|arthur|gordon|\blee\b|aaron|\bmale\b|\bguy\b|ryan|william|david|\bmark\b|george|christopher|\beric\b|brian|thomas|james|liam/i;
    const ACC = { us: /en[-_]US/i, uk: /en[-_]GB/i, au: /en[-_]AU/i, ca: /en[-_](CA|US)/i };
    const ACCN = { us: 'Mỹ', uk: 'Anh', au: 'Úc', ca: 'Canada' };
    let voices = [], cache = {}, token = 0, current = null;
    const gen = v => FEM.test(v.name) ? 'W' : MAL.test(v.name) ? 'M' : '?';
    const load = () => {
      voices = synth ? synth.getVoices().filter(v => /^en[-_]/i.test(v.lang) && !BAD.test(v.name)) : [];
      // giọng máy (local) trước, giọng mạng sau (giọng mạng hay bị cắt khi câu dài)
      voices.sort((a, b) => (b.localService - a.localService));
      cache = {};
      $$('.vstat').forEach(e => {
        const acc = Object.keys(ACCN).filter(k => k !== 'ca' && voices.some(v => ACC[k].test(v.lang)));
        e.textContent = !synth ? 'Trình duyệt này không hỗ trợ đọc to. Hãy thử Chrome, Edge hoặc Safari.'
          : voices.length ? `Đang có ${voices.length} giọng tiếng Anh (${acc.map(k => ACCN[k]).join(', ') || 'chưa rõ'}).` : 'Chưa thấy giọng tiếng Anh. Trên điện thoại, hãy cài thêm giọng tiếng Anh trong phần Cài đặt › Trợ năng › Nội dung được đọc.';
      });
    };
    const pick = (role, acc) => {
      const key = role + acc; if (cache[key]) return cache[key];
      const g = role[0] === 'N' ? 'W' : role[0], second = role.length > 1;
      const tiers = [v => gen(v) === g && ACC[acc || 'us'].test(v.lang), v => gen(v) === g && /en[-_](US|GB|AU)/i.test(v.lang), v => gen(v) === g, v => gen(v) === '?' && ACC[acc || 'us'].test(v.lang), () => true];
      let list = [];
      for (const t of tiers) { list = voices.filter(t); if (list.length) break; }
      const firstPick = cache[g + acc] && cache[g + acc].v;
      let v = list[0] || null;
      if (second && list.length > 1) v = list.find(x => x !== firstPick) || v;
      let pitch = 1;
      if (v && gen(v) !== g) pitch = g === 'M' ? 0.78 : 1.25;
      if (second && v === firstPick) pitch += g === 'M' ? -0.12 : 0.12;
      return (cache[key] = { v, pitch });
    };
    const mult = () => +(store.get('tn:speed') || 1);
    const stop = () => { token++; if (synth) synth.cancel(); if (current && current.done) current.done(true); current = null; };
    // seq: [[vai, giọng, chữ, nghỉ_sau_ms?], …]
    const play = (seq, o) => {
      o = o || {}; stop();
      if (!synth) { if (o.onEnd) o.onEnd(); return; }
      const my = ++token, rate = (o.rate || 1) * mult();
      let i = 0;
      const fin = (cut) => { if (current && current.my === my) current = null; if (o.onEnd) o.onEnd(cut); };
      current = { my, done: fin };
      const next = () => {
        if (my !== token) return;
        if (i >= seq.length) return fin(false);
        const [role, acc, text, gap] = seq[i];
        if (o.onLine) o.onLine(i);
        const parts = String(text).match(/[^.!?]+[.!?]*["”’']?\s*/g) || [text];
        let k = 0;
        const sayPart = () => {
          if (my !== token) return;
          if (k >= parts.length) { i++; setTimeout(next, gap != null ? gap : 380); return; }
          const u = new SpeechSynthesisUtterance(parts[k++].trim());
          const P = pick(role, acc);
          if (P.v) { u.voice = P.v; u.lang = P.v.lang; } else u.lang = 'en-US';
          u.pitch = P.pitch; u.rate = Math.max(0.5, Math.min(1.6, rate));
          let ended = false;
          const go = () => { if (ended) return; ended = true; sayPart(); };
          u.onend = go; u.onerror = go;
          // an toàn: có trình duyệt không gọi onend
          setTimeout(() => { if (!ended && my === token && !synth.speaking) go(); }, 400 + u.text.length * 120 / u.rate);
          synth.speak(u);
        };
        sayPart();
      };
      next();
    };
    if (synth) { load(); if (synth.addEventListener) synth.addEventListener('voiceschanged', load); else synth.onvoiceschanged = load; }
    return { play, stop, load, ok: !!synth };
  })();

  /* nút nghe: bấm để phát, bấm lần nữa để dừng. o.once: chỉ được nghe một lần (chế độ thi) */
  function playBtn(getSeq, o) {
    o = o || {};
    const b = h('button', 'play', `<span class="play__i">▶</span><span class="play__t">${o.label || 'Nghe'}</span>`); b.type = 'button';
    let on = false;
    const reset = cut => {
      on = false; b.classList.remove('on'); $('.play__i', b).textContent = '▶';
      if (o.once && !cut) { b.disabled = true; $('.play__t', b).textContent = 'Đã nghe'; }
      if (o.onEnd) o.onEnd(cut);
    };
    b.onclick = () => {
      if (on) { TTS.stop(); return; }
      $$('.play.on').forEach(x => x !== b && x.click());
      on = true; b.classList.add('on'); $('.play__i', b).textContent = '■';
      if (o.once) { b.dataset.used = 1; }
      TTS.play(getSeq(), { rate: o.rate, onLine: o.onLine, onEnd: reset });
    };
    return b;
  }
  const RATE = lv => ({ 500: 0.84, 600: 0.93, 700: 1.0, 800: 1.08 })[lv] || 1;
  const pageRate = () => RATE(window.TN ? TN.lv : 700);

  /* ---- bảng điều khiển nghe ---- */
  $$('.nctl').forEach(c => {
    const sp = store.get('tn:speed') || '1';
    c.innerHTML = `<div class="nctl__row"><span class="nctl__k">Tốc độ</span><div class="seg">${[['0.85', 'Chậm'], ['1', 'Chuẩn'], ['1.15', 'Nhanh']].map(([v, t]) => `<button type="button" data-sp="${v}" class="${v === sp ? 'on' : ''}">${t}</button>`).join('')}</div>
      <label class="nctl__chk"><input type="checkbox" id="show-txt"> Hiện lời trước khi trả lời</label>
      <button class="btn nctl__test" type="button">🔊 Thử giọng</button></div><p class="vstat"></p>`;
    $$('[data-sp]', c).forEach(b => b.onclick = () => { store.set('tn:speed', b.dataset.sp); $$('[data-sp]', c).forEach(x => x.classList.toggle('on', x === b)); });
    const chk = $('#show-txt', c); chk.checked = store.get('tn:txt') === '1';
    const apply = () => { document.body.classList.toggle('show-txt', chk.checked); store.set('tn:txt', chk.checked ? '1' : '0'); };
    chk.onchange = apply; apply();
    $('.nctl__test', c).onclick = () => TTS.play([['W', 'us', 'Hello. This is an American voice.'], ['M', 'uk', 'And this is a British voice.'], ['W', 'au', 'And this one is Australian.']], { rate: pageRate() });
    TTS.load();
  });
  if ($('.nctl')) setTimeout(TTS.load, 800);

  /* ================= KIỂU BÀI NGHE ================= */
  Object.assign(KIND, { ear: 'Nghe · chọn', dict: 'Nghe · chép chính tả', gapl: 'Nghe · điền từ', shadow: 'Nghe · nhại theo' });
  Object.assign(HINT, {
    ear: 'Bấm ▶ để nghe, rồi chọn đáp án. Nghe lại bao nhiêu lần cũng được.',
    dict: 'Bấm ▶ nghe câu, gõ lại đúng những gì nghe được rồi bấm Enter. Từ đúng hiện xanh, từ sai hiện đỏ kèm từ đúng, từ thiếu hiện gạch chân.',
    gapl: 'Bấm ▶ nghe cả đoạn, vừa nghe vừa gõ từ còn thiếu. Không cần viết hoa. Xong bấm Kiểm tra.',
    shadow: 'Nghe từng câu, nói to theo ngay sau giọng đọc (nhại). Bật “Ẩn chữ” khi đã quen để luyện tai thật sự.',
  });
  const frameBase = frame;
  frame = function (t, n) { // thêm nút nghe nếu bài có âm thanh
    const box = frameBase(t, n);
    if (t.audio) {
      const row = h('div', 'task__aud');
      row.appendChild(playBtn(() => t.audio, { label: 'Nghe đoạn này', rate: pageRate() }));
      box.appendChild(row);
    }
    return box;
  };

  function earTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'ears'); box.appendChild(wrap);
    let ok = 0, done = 0;
    const say = bar(box, null, () => build());
    function build() {
      wrap.innerHTML = ''; ok = 0; done = 0; say('');
      shuffle(t.items).forEach((it, i) => {
        const d = h('div', 'ear');
        const opts = it.o || t.o;
        d.appendChild(h('span', 'p5q__n', (i + 1) + '.'));
        d.appendChild(playBtn(() => it.say, { label: '', rate: pageRate() }));
        const o = h('div', 'ear__o');
        opts.forEach((x, j) => { const b = h('button', '', x); b.type = 'button'; b.onclick = () => {
          if (d.classList.contains('done')) return;
          d.classList.add('done'); done++; const good = j === it.a; if (good) ok++;
          $$('button', o).forEach((y, k) => { y.disabled = true; if (k === it.a) y.classList.add('ok'); });
          if (!good) b.classList.add('no');
          fb.hidden = false; fb.innerHTML = `«${it.say.map(s => s[2]).join(' ')}»` + (it.why ? ` · ${it.why}` : '');
          if (done === t.items.length) say(`Đúng ${ok}/${done}.`, ok === done);
        }; o.appendChild(b); });
        const fb = h('div', 'ear__fb'); fb.hidden = true;
        d.append(o, fb); wrap.appendChild(d);
      });
    }
    build(); return box;
  }

  const words = s => s.toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9'$%\s-]/g, ' ').replace(/-/g, ' ').split(/\s+/).filter(Boolean);
  function diffWords(want, got) { // LCS để tô từ đúng / sai / thiếu
    const a = words(want), b = words(got), m = a.length, k = b.length;
    const L = Array.from({ length: m + 1 }, () => new Array(k + 1).fill(0));
    for (let i = m - 1; i >= 0; i--) for (let j = k - 1; j >= 0; j--) L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
    const out = []; let i = 0, j = 0, hit = 0;
    while (i < m || j < k) {
      if (i < m && j < k && a[i] === b[j]) { out.push(`<span class="dw ok">${a[i]}</span>`); i++; j++; hit++; }
      else if (j < k && (i >= m || L[i][j + 1] >= L[i + 1][j])) { out.push(`<span class="dw no">${b[j]}</span>`); j++; }
      else { out.push(`<span class="dw miss">${a[i]}</span>`); i++; }
    }
    return { html: out.join(' '), pct: m ? Math.round(hit / m * 100) : 0 };
  }
  function dictTask(t, n) {
    const box = frame(t, n);
    const wrap = h('div', 'dicts'); box.appendChild(wrap);
    const rows = t.items.map((it, i) => {
      const d = h('div', 'dict');
      const top = h('div', 'dict__top');
      top.append(h('span', 'p5q__n', (i + 1) + '.'), playBtn(() => it.say, { label: '', rate: pageRate() }), playBtn(() => it.say, { label: 'Chậm', rate: 0.7 }));
      if (it.hint) top.appendChild(h('span', 'dict__hint', it.hint));
      const inp = h('textarea'); inp.rows = 1; inp.placeholder = 'Gõ lại câu bạn nghe được…'; inp.setAttribute('aria-label', 'Câu ' + (i + 1)); inp.spellcheck = false;
      const fb = h('div', 'dict__fb'); fb.hidden = true;
      const check = () => {
        if (!inp.value.trim()) return null;
        const want = it.say.map(s => s[2]).join(' ');
        const r = diffWords(want, inp.value);
        fb.hidden = false; fb.innerHTML = `<div class="dict__diff">${r.html}</div><div class="dict__ans"><b>${r.pct}%</b> · Câu gốc: «${want}»</div>`;
        inp.classList.toggle('ok', r.pct === 100); return r.pct;
      };
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); check(); const nx = rows[i + 1]; if (nx) nx.inp.focus(); } });
      d.append(top, inp, fb); wrap.appendChild(d);
      return { inp, fb, check };
    });
    const say = bar(box, () => {
      const r = rows.map(r => r.check()).filter(x => x != null);
      if (!r.length) return say('Hãy nghe và gõ ít nhất một câu.', false);
      const avg = Math.round(r.reduce((a, b) => a + b, 0) / r.length);
      say(`Trung bình ${avg}% số từ đúng (${r.length}/${rows.length} câu).`, avg >= 90);
    }, () => { rows.forEach(r => { r.inp.value = ''; r.inp.className = ''; r.fb.hidden = true; }); say(''); });
    return box;
  }

  function gaplTask(t, n) {
    t = Object.assign({}, t, { audio: t.lines.map(l => [l[0], l[1], l[2].replace(/\*/g, '')]) });
    const box = frame(t, n);
    const tx = h('div', 'gapl');
    t.lines.forEach((l, i) => {
      const d = h('div', 'gapl__l'); d.dataset.i = i;
      const who = l[0] === 'N' ? '' : `<b class="who who--${l[0][0]}">${l[0][0] === 'M' ? 'Nam' : 'Nữ'}${l[0].length > 1 ? ' 2' : ''}</b>`;
      d.innerHTML = who + l[2].replace(/\*([^*]+)\*/g, (_, w) => `<input type="text" data-a="${w.replace(/"/g, '&quot;')}" size="${Math.max(4, w.length + 1)}" autocomplete="off" autocapitalize="off" spellcheck="false">`);
      tx.appendChild(d);
    });
    box.appendChild(tx);
    const inputs = $$('input', tx);
    const say = bar(box, () => {
      let ok = 0, empty = 0;
      inputs.forEach(x => { if (!x.value.trim()) { empty++; x.className = ''; return; } const g = norm(x.value) === norm(x.dataset.a); x.className = g ? 'ok' : 'no'; if (g) ok++; else x.title = x.dataset.a; });
      say(empty ? `Đúng ${ok}. Còn ${empty} ô trống.` : ok === inputs.length ? `Chính xác cả ${ok} từ!` : `Đúng ${ok}/${inputs.length}. Di chuột / chạm giữ ô đỏ để xem đáp án, hoặc bấm Xem đáp án.`, !empty && ok === inputs.length);
    }, () => { inputs.forEach(x => { x.value = ''; x.className = ''; }); say(''); });
    const show = h('button', 'btn', 'Xem đáp án'); show.type = 'button';
    show.onclick = () => inputs.forEach(x => { if (norm(x.value) !== norm(x.dataset.a)) { x.value = x.dataset.a; x.className = 'shown'; } });
    $('.task__bar', box).insertBefore(show, $('.task__res', box));
    return box;
  }

  function shadowTask(t, n) {
    const box = frame(t, n);
    const tx = h('div', 'shadow');
    const tog = h('label', 'nctl__chk', '<input type="checkbox"> Ẩn chữ (chỉ nghe)');
    $('input', tog).onchange = e => tx.classList.toggle('blur', e.target.checked);
    box.appendChild(tog);
    t.lines.forEach((l, i) => {
      const d = h('div', 'shadow__l');
      d.appendChild(playBtn(() => [l], { label: '', rate: pageRate() }));
      d.appendChild(playBtn(() => [l], { label: 'Chậm', rate: 0.72 }));
      d.appendChild(h('span', 'shadow__t', l[2] + (l[3] ? `<small>${l[3]}</small>` : '')));
      tx.appendChild(d);
    });
    box.appendChild(tx);
    const all = h('div', 'task__bar'); all.appendChild(playBtn(() => t.lines.map(l => [l[0], l[1], l[2], 1600]), { label: 'Phát cả bài, có khoảng nghỉ để nhại', rate: pageRate() }));
    box.appendChild(all);
    return box;
  }

  const T = window.TN, tasksHost = $('#tasks');
  if (T && tasksHost && T.tasks) {
    const F = { sort: sortTask, fill: fillTask, order: orderTask, fix: fixTask, match: matchTask, flip: flipTask, speed: speedTask, type: typeTask, spot: spotTask, insert: insertTask, ear: earTask, dict: dictTask, gapl: gaplTask, shadow: shadowTask };
    T.tasks.forEach((t, i) => tasksHost.appendChild(F[t.type](t, i + 1)));
  }

  /* ================= CÂU HỎI KIỂU ĐỀ (Part 1–4) ================= */
  const LT = 'ABCD';
  const LVN = { 500: '500', 600: '600', 700: '700', 800: '800+' };
  function seqOf(it) {
    if (it.k === 'p1') return it.o.flatMap((s, i) => [[it.sp[0], it.sp[1], LT[i] + '.', 250], [it.sp[0], it.sp[1], s, 900]]);
    if (it.k === 'p2') return [[it.qs[0], it.qs[1], it.q, 1100]].concat(it.o.flatMap((s, i) => [[it.rs[0], it.rs[1], LT[i] + '.', 250], [it.rs[0], it.rs[1], s, 900]]));
    return it.lines.map(l => [l[0], l[1], l[2], it.k === 'p4' ? 300 : 420]);
  }
  const whoName = r => r === 'N' ? '' : (r[0] === 'M' ? 'Nam' : 'Nữ') + (r.length > 1 ? ' 2' : '');
  function transcript(it) {
    if (it.k === 'p1') return '';
    if (it.k === 'p2') return '';
    return `<div class="trs">${it.lines.map((l, i) => `<p data-i="${i}">${it.k === 'p3' ? `<b class="who who--${l[0][0]}">${whoName(l[0])}</b>` : ''}${l[2]}</p>`).join('')}</div>`;
  }
  /* mode: 'learn' (chấm ngay) | 'exam' (nghe 1 lần, chấm khi nộp) */
  function itemCard(it, n0, mode, QT) {
    const exam = mode === 'exam';
    const c = h('div', 'li li--' + it.k + (exam ? ' li--exam' : ''));
    const qn = it.k === 'p3' || it.k === 'p4' ? it.qs.length : 1;
    const head = h('div', 'li__h');
    head.appendChild(h('span', 'li__n', qn > 1 ? `${n0}–${n0 + qn - 1}` : `${n0}.`));
    const trsBox = h('div', 'li__trs'); trsBox.innerHTML = transcript(it);
    const lines = () => $$('.trs p', trsBox);
    const pb = playBtn(() => seqOf(it), { label: exam ? 'Nghe (1 lần)' : 'Nghe', once: exam, rate: RATE(it.lv), onLine: i => { lines().forEach((p, k) => p.classList.toggle('now', k === i)); }, onEnd: () => lines().forEach(p => p.classList.remove('now')) });
    head.appendChild(pb);
    if (it.lv && (exam || T == null)) head.appendChild(h('span', 'lvchip', LVN[it.lv]));
    if (it.k === 'p3' || it.k === 'p4') head.appendChild(h('span', 'li__lab', `Questions ${n0}–${n0 + qn - 1} refer to the following ${it.k === 'p3' ? (it.three ? 'conversation with three speakers' : 'conversation') : (it.kind || 'talk')}.`));
    c.appendChild(head);
    if (it.svg) c.appendChild(h('div', 'li__pic', it.svg));
    if (it.g) c.appendChild(h('div', 'li__g', `<div class="li__gt">Hình / bảng đi kèm</div>${it.g}`));
    const qcards = [];
    const mkQ = (q, k, letters) => {
      const d = h('div', 'lq');
      if (q.q) d.appendChild(h('div', 'lq__q', `<span class="p5q__n">${n0 + k}.</span>${q.q}`));
      const o = h('div', 'lq__o' + (letters ? ' lq__o--l' : ''));
      q.o.forEach((x, i) => { const b = h('button', '', `<i>(${LT[i]})</i><span class="lq__x">${x}</span>`); b.type = 'button'; b.dataset.i = i; o.appendChild(b); });
      d.appendChild(o);
      const why = h('div', 'p5q__why'); why.hidden = true; why.innerHTML = `<b>Đáp án (${LT[q.a]}).</b> ${q.why || ''}${q.t && QT && QT[q.t] ? ` <span class="p6q__t">${QT[q.t]}</span>` : ''}`;
      d.appendChild(why);
      d.q = q; d.pick = i => $$('button', o).forEach(b => b.classList.toggle('pick', +b.dataset.i === i));
      d.reveal = picked => {
        $$('button', o).forEach(b => { b.disabled = true; b.classList.remove('pick'); if (+b.dataset.i === q.a) b.classList.add('ok'); });
        if (picked != null && picked !== q.a) o.children[picked].classList.add('no');
        why.hidden = false; c.classList.add('shown');
      };
      qcards.push(d); return d;
    };
    if (it.k === 'p1' || it.k === 'p2') {
      if (it.k === 'p2') c.appendChild(h('div', 'li__p2q', `<b>Câu hỏi:</b> <span class="lq__x">${it.q}</span>`));
      c.appendChild(mkQ({ o: it.o, a: it.a, why: it.why, t: it.t }, 0, true));
    } else {
      const qs = h('div', 'li__qs'); it.qs.forEach((q, k) => qs.appendChild(mkQ(q, k))); c.appendChild(qs);
    }
    if (it.k === 'p3' || it.k === 'p4') c.appendChild(trsBox);
    if (it.vn && !exam) c.appendChild(h('details', 'pg__vn', `<summary>Dịch / tóm tắt tiếng Việt</summary><p>${it.vn}</p>`));
    c.qcards = qcards; c.it = it; c.pb = pb;
    return c;
  }

  const IT = T && T.items, pHost = $('#lt');
  if (IT && pHost) {
    const statR = $('#st-right'), statN = $('#st-done'), clock = $('#st-time'), meter = $('#st-meter');
    const N = IT.reduce((s, it) => s + (it.qs ? it.qs.length : 1), 0);
    let right, done, t0, timer;
    const tick = () => { const s = Math.floor((Date.now() - t0) / 1000); clock.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
    const start = () => {
      TTS.stop(); pHost.innerHTML = ''; right = 0; done = 0; t0 = null; clearInterval(timer); clock.textContent = '0:00';
      statR.textContent = 0; statN.textContent = `0/${N}`; meter.style.width = 0; $('#lt-end').textContent = '';
      let n = 1;
      (T.part >= 3 ? shuffle(IT) : shuffle(IT)).forEach(it => {
        const c = itemCard(it, n, 'learn', T.qt); n += c.qcards.length;
        c.qcards.forEach(d => $('.lq__o', d).addEventListener('click', e => {
          const b = e.target.closest('button'); if (!b || b.disabled) return;
          if (!t0) { t0 = Date.now(); timer = setInterval(tick, 1000); }
          const k = +b.dataset.i; d.reveal(k); done++; if (k === d.q.a) right++;
          statR.textContent = right; statN.textContent = `${done}/${N}`; meter.style.width = (done / N * 100) + '%';
          if (done === N) {
            clearInterval(timer); tick();
            const key = 'tn:best:' + T.part + '-' + T.id, prev = store.get(key), pr = prev ? +prev.split('/')[0] : -1;
            if (right > pr) store.set(key, `${right}/${N}`);
            const pct = right / N;
            $('#lt-end').textContent = `Bạn đúng ${right}/${N} câu. ` + (pct >= .85 ? 'Rất tốt! Bạn đã sẵn sàng lên cấp độ tiếp theo.' : pct >= .65 ? 'Khá. Bật “Hiện lời” và nghe lại các câu sai, rồi làm lại nhé.' : 'Hãy chọn tốc độ “Chậm”, làm lại phần bài tập nghe phía trên rồi quay lại.');
          }
        }));
        pHost.appendChild(c);
      });
    };
    $('#lt-reset').onclick = () => { start(); $('#luyen-tap').scrollIntoView({ behavior: 'smooth' }); };
    start();
  }
  $$('.toc__it[data-k]').forEach(a => { const v = store.get('tn:best:' + a.dataset.k); if (v) a.querySelector('em').textContent = '✓ ' + v; });

  /* ================= ĐỀ TỔNG HỢP ================= */
  const BANK = window.TN_BANK, exam = $('#exam');
  if (BANK && exam) {
    const setup = $('#ex-setup'), run = $('#ex-run'), qHost = $('#ex-qs'), result = $('#ex-result');
    const cnt = $('#ex-count'), meter = $('#ex-meter');
    let cards = [], qcs = [], picks = [];
    let lvSel = store.get('tn:exlv:' + BANK.part) || 'all';
    $$('[data-lv]', setup).forEach(b => { b.classList.toggle('on', b.dataset.lv === lvSel); b.onclick = () => { lvSel = b.dataset.lv; store.set('tn:exlv:' + BANK.part, lvSel); $$('[data-lv]', setup).forEach(x => x.classList.toggle('on', x === b)); }; });
    const pickSet = n => {
      let pool = BANK.items.filter(it => lvSel === 'all' || String(it.lv) === lvSel);
      if (lvSel === 'all') { // tăng dần độ khó như đề thật
        const out = shuffle(pool).slice(0, n); return out.sort((a, b) => a.lv - b.lv);
      }
      return shuffle(pool).slice(0, n);
    };
    const finish = () => {
      TTS.stop();
      run.hidden = true; result.hidden = false;
      let right = 0; const per = {}, perT = {};
      qcs.forEach((d, i) => {
        const ok = picks[i] === d.q.a; if (ok) right++;
        const lv = d.lv, p = per[lv] = per[lv] || { t: 'Cấp ' + LVN[lv], href: BANK.lv[lv], ok: 0, n: 0, s: lv }; p.n++; if (ok) p.ok++;
        if (d.q.t && BANK.qt[d.q.t]) { const q = perT[d.q.t] = perT[d.q.t] || { t: BANK.qt[d.q.t], ok: 0, n: 0 }; q.n++; if (ok) q.ok++; }
        d.reveal(picks[i]);
        if (picks[i] == null) $('.p5q__why', d).insertAdjacentHTML('afterbegin', '<b style="color:var(--r700)">Bỏ trống. </b>');
      });
      cards.forEach(c => { c.pb.disabled = false; $('.play__t', c.pb).textContent = 'Nghe lại'; });
      $('#ex-score').innerHTML = `${right}<small> / ${qcs.length} câu</small>`;
      $('#ex-note').textContent = right / qcs.length >= .85 ? 'Rất tốt! Hãy thử cấp độ cao hơn.' : right / qcs.length >= .65 ? 'Khá. Xem biểu đồ để biết cấp độ và dạng câu cần luyện thêm.' : 'Hãy luyện lại các bài ở cấp độ có thanh ngắn nhất.';
      const bars = $('#ex-bars'); bars.innerHTML = '';
      const row = (p, link) => { const pc = p.ok / p.n, col = pc >= .8 ? '#16A34A' : pc >= .5 ? '#F59E0B' : '#DC2626'; return `<div class="bars__r">${link ? `<a href="${p.href}">${p.t}</a>` : `<span>${p.t}</span>`}<div class="bars__t"><i style="width:${Math.max(4, pc * 100)}%;background:${col}"></i></div><span class="bars__v">${p.ok}/${p.n}</span></div>`; };
      Object.values(per).sort((a, b) => a.s - b.s).forEach(p => bars.insertAdjacentHTML('beforeend', row(p, true)));
      const tb = Object.values(perT).sort((a, b) => a.ok / a.n - b.ok / b.n);
      if (tb.length > 1) { bars.insertAdjacentHTML('beforeend', '<h4 class="bars__h">Theo dạng câu hỏi</h4>'); tb.forEach(p => bars.insertAdjacentHTML('beforeend', row(p, false))); }
      const key = 'tn:exam:' + BANK.part, best = +(store.get(key) || 0); if (right / qcs.length * 100 > best) store.set(key, Math.round(right / qcs.length * 100));
      result.scrollIntoView({ behavior: 'smooth' });
    };
    const begin = n => {
      const items = pickSet(n);
      if (!items.length) return;
      cards = []; qcs = [];
      setup.hidden = true; result.hidden = true; run.hidden = false; qHost.hidden = false; qHost.innerHTML = '';
      let no = BANK.start;
      items.forEach(it => { const c = itemCard(it, no, 'exam', BANK.qt); no += c.qcards.length; c.qcards.forEach(d => { d.lv = it.lv; qcs.push(d); }); cards.push(c); qHost.appendChild(c); });
      picks = new Array(qcs.length).fill(null);
      cnt.textContent = `0/${qcs.length}`; meter.style.width = 0;
      qcs.forEach((d, i) => $('.lq__o', d).addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b || b.disabled) return;
        picks[i] = +b.dataset.i; d.pick(picks[i]);
        const k = picks.filter(x => x != null).length; cnt.textContent = `${k}/${qcs.length}`; meter.style.width = (k / qcs.length * 100) + '%';
      }));
      exam.scrollIntoView({ behavior: 'smooth' });
    };
    $$('[data-n]', setup).forEach(b => b.onclick = () => begin(+b.dataset.n));
    $('#ex-submit').onclick = () => {
      const blanks = picks.filter(x => x == null).length;
      if (blanks && !$('#ex-submit').dataset.sure) { $('#ex-submit').dataset.sure = 1; $('#ex-submit').textContent = `Còn ${blanks} câu trống, bấm lần nữa để nộp`; return; }
      delete $('#ex-submit').dataset.sure; $('#ex-submit').textContent = 'Nộp bài'; finish();
    };
    $('#ex-again').onclick = () => { result.hidden = true; qHost.hidden = true; setup.hidden = false; exam.scrollIntoView({ behavior: 'smooth' }); };
    const best = store.get('tn:exam:' + BANK.part); if (best) $('#ex-best').textContent = `Điểm cao nhất của bạn: ${best}%.`;
  }
})();
