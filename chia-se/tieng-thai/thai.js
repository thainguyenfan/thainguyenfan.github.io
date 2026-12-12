/* Tiếng Thái · giao diện sáng/tối, giọng đọc th-TH, ẩn phiên âm/nghĩa, ôn tập (window.TH_QUIZ) và luyện tai (window.TH_GAME) */
(() => {
  'use strict';
  const root = document.documentElement, $ = s => document.querySelector(s);
  const store = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) {} return null; };

  /* ---- sáng / tối ---- */
  const btn = $('#theme-btn');
  if (btn) {
    let saved = 'light';
    try { saved = JSON.parse(store('ddn:theme')) || 'light'; } catch (e) {}
    const setTheme = dark => { root.setAttribute('data-theme', dark ? 'dark' : 'light'); btn.setAttribute('aria-pressed', dark ? 'true' : 'false'); };
    setTheme(saved === 'dark');
    btn.addEventListener('click', () => {
      const dark = root.getAttribute('data-theme') !== 'dark';
      setTheme(dark);
      store('ddn:theme', JSON.stringify(dark ? 'dark' : 'light'));
    });
  }

  /* ---- ẩn phiên âm / nghĩa ---- */
  [['#hide-rm', 'hide-rm', 'th:hide-rm'], ['#hide-vn', 'hide-vn', 'th:hide-vn']].forEach(([sel, cls, key]) => {
    const box = $(sel);
    if (!box) return;
    box.checked = store(key) === '1';
    root.classList.toggle(cls, box.checked);
    box.addEventListener('change', () => { root.classList.toggle(cls, box.checked); store(key, box.checked ? '1' : '0'); });
  });

  /* ---- giọng đọc tiếng Thái ---- */
  const synth = window.speechSynthesis;
  const vName = $('#voice-name'), vWarn = $('#voice-warn'), slowBox = $('#slow');
  let voice = null;
  if (slowBox) {
    slowBox.checked = store('th:slow') === '1';
    slowBox.addEventListener('change', () => store('th:slow', slowBox.checked ? '1' : '0'));
  }
  const pickVoice = () => {
    if (!synth) return;
    const vs = synth.getVoices().filter(v => /^th([-_]|$)/i.test(v.lang));
    voice = vs.find(v => /google/i.test(v.name)) || vs.find(v => /premium|enhanced/i.test(v.name)) || vs.find(v => v.localService) || vs[0] || null;
    if (vName) vName.textContent = voice ? voice.name : 'chưa có';
    if (vWarn) vWarn.hidden = !!voice || !synth.getVoices().length;
  };
  if (synth) { pickVoice(); synth.addEventListener && synth.addEventListener('voiceschanged', pickVoice); }
  else if (vWarn) { vWarn.hidden = false; vWarn.textContent = 'Trình duyệt này không hỗ trợ đọc to.'; }

  let playing = null;
  const say = (text, el) => {
    if (!synth || !text) return;
    synth.cancel();
    if (playing) playing.classList.remove('on');
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'th-TH';
    if (voice) u.voice = voice;
    u.rate = slowBox && slowBox.checked ? 0.55 : 0.85;
    if (el) { el.classList.add('on'); playing = el; u.onend = u.onerror = () => el.classList.remove('on'); }
    synth.speak(u);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-say]');
    if (b) { e.preventDefault(); say(b.dataset.say, b); }
  });
  window.TH = { say };

  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>';
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  /* ---- luyện tai ---- */
  const G = window.TH_GAME, gHost = $('#tone-game');
  if (G && gHost) {
    const play = gHost.querySelector('.game__play'), opts = gHost.querySelector('.game__opts'),
      msg = gHost.querySelector('.game__msg'), stat = gHost.querySelector('.game__stat');
    const label = play.querySelector('span');
    const buttons = [...opts.querySelectorAll('button')];
    let bag = [], cur = null, last = null, ok = 0, n = 0, streak = 0;
    buttons.forEach(b => b.addEventListener('click', () => {
      if (!cur) return;
      const i = +b.dataset.i, good = i === cur[2];
      buttons.forEach(x => { x.disabled = true; if (+x.dataset.i === cur[2]) x.classList.add('ok'); });
      if (!good) b.classList.add('no');
      n++; if (good) { ok++; streak++; } else streak = 0;
      msg.innerHTML = (good ? 'Đúng! ' : 'Chưa đúng. ') + `Đó là <span class="th" lang="th">${cur[0]}</span> ${cur[1]} · ${cur[3]}. <button class="say" type="button" data-say="${cur[0]}" aria-label="Nghe lại">${ICON}</button>`;
      stat.textContent = `Đúng ${ok} / ${n}` + (streak >= 5 ? ` · ${streak} câu liền, tai bạn đã quen rồi!` : '');
      label.textContent = ' Nghe từ tiếp theo';
      cur = null;
    }));
    play.addEventListener('click', () => {
      if (!cur) {
        if (!bag.length) bag = shuffle(G);
        cur = last = bag.pop();
        buttons.forEach(x => { x.disabled = false; x.classList.remove('ok', 'no'); });
        msg.textContent = gHost.dataset.ask || 'Từ này mang thanh gì?';
        label.textContent = ' Nghe lại';
      }
      say((cur || last)[0], play);
    });
  }

  /* ---- máy tính thanh ---- */
  const calc = $('#tone-calc');
  if (calc) {
    const [cS, sS, mS] = calc.querySelectorAll('select'), out = calc.querySelector('.calc__out');
    const NAME = { m: ['Thanh ngang', 't-m'], l: ['Thanh thấp', 't-l'], f: ['Thanh xuống', 't-f'], h: ['Thanh cao', 't-h'], r: ['Thanh lên', 't-r'] };
    const run = () => {
      const c = cS.value, sy = sS.value, mk = +mS.value;
      let t = null, why = '';
      if (sy !== 'live' && mk === 0) {
        t = c === 'l' ? (sy === 'ds' ? 'h' : 'f') : 'l';
        why = c === 'l' ? 'Âm tiết chết, phụ âm lớp thấp: ngắn thành thanh cao, dài thành thanh xuống.' : 'Âm tiết chết của lớp trung và lớp cao luôn mang thanh thấp.';
      } else if (mk === 0) {
        t = c === 'h' ? 'r' : 'm'; why = c === 'h' ? 'Âm tiết sống, lớp cao, không dấu: thanh lên.' : 'Âm tiết sống không dấu của lớp trung và lớp thấp: thanh ngang.';
      } else if (mk === 1) {
        t = c === 'l' ? 'f' : 'l'; why = c === 'l' ? 'Lớp thấp + ไม้เอก: thanh xuống.' : 'Lớp trung, lớp cao + ไม้เอก: thanh thấp.';
      } else if (mk === 2) {
        t = c === 'l' ? 'h' : 'f'; why = c === 'l' ? 'Lớp thấp + ไม้โท: thanh cao.' : 'Lớp trung, lớp cao + ไม้โท: thanh xuống.';
      } else if (c === 'm') {
        t = mk === 3 ? 'h' : 'r'; why = 'Chỉ phụ âm lớp trung mới dùng ไม้ตรี và ไม้จัตวา.';
      }
      out.innerHTML = t ? `<b class="${NAME[t][1]}">${NAME[t][0]}</b> · ${why}` : 'Không có tổ hợp này: ไม้ตรี và ไม้จัตวา chỉ đi với phụ âm lớp trung.';
    };
    [cS, sS, mS].forEach(x => x.addEventListener('change', run)); run();
  }

  /* ---- ôn tập ---- */
  const Q = window.TH_QUIZ, host = $('#quiz');
  if (!Q || !host) return;
  const scoreEl = $('#score');
  let right = 0, total = 0, all = 0;
  const tally = () => {
    scoreEl.textContent = total ? `Đúng ${right} / ${total} câu` + (total === all ? (right === all ? `. Tuyệt vời, bạn đã sẵn sàng cho ${window.TH_NEXT || 'bài tiếp theo'}!` : '. Xem lại các câu sai rồi làm lại nhé.') : '.') : '';
  };
  Q.forEach((blk, n) => {
    const h = document.createElement('h3'); h.textContent = `${n + 1}. ${blk.title}`; host.appendChild(h);
    if (blk.hint) { const p = document.createElement('p'); p.style.marginTop = '4px'; p.textContent = blk.hint; host.appendChild(p); }
    const box = document.createElement('div'); box.className = 'quiz'; host.appendChild(box);
    shuffle(blk.items).forEach(it => {
      all++;
      const q = document.createElement('div'); q.className = 'q';
      const playBtn = it.say ? `<button class="say" type="button" data-say="${it.say}" aria-label="Nghe">${ICON}</button>` : '';
      q.innerHTML = `<div class="q__ask">${playBtn}<span>${it.ask}</span></div><div class="q__opts"></div><p class="q__why" hidden></p>`;
      const o = q.querySelector('.q__opts');
      shuffle(it.opts).forEach(op => {
        const b = document.createElement('button'); b.type = 'button'; b.innerHTML = op;
        b.addEventListener('click', () => {
          [...o.children].forEach(x => { x.disabled = true; if (x._v === it.ans) x.classList.add('ok'); });
          total++;
          if (op === it.ans) right++; else b.classList.add('no');
          const w = q.querySelector('.q__why'); w.hidden = false; w.innerHTML = (op === it.ans ? 'Đúng rồi! ' : 'Chưa đúng. ') + it.why;
          tally();
        });
        b._v = op;
        o.appendChild(b);
      });
      box.appendChild(q);
    });
  });
})();
