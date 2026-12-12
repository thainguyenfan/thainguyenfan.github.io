/* Tiếng Hoa · giao diện sáng/tối, giọng đọc zh-CN, bật/tắt pinyin, trò luyện tai (window.ZH_GAME) và phần ôn tập (window.ZH_QUIZ) */
(() => {
  'use strict';
  const root = document.documentElement, $ = s => document.querySelector(s);
  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>';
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

  /* ---- bật/tắt pinyin và bản dịch (mọi ô cùng loại đồng bộ với nhau) ---- */
  ['hide-py', 'hide-vn'].forEach(cls => {
    const boxes = [...document.querySelectorAll(`#${cls}, [data-hide="${cls}"]`)];
    if (!boxes.length) return;
    const apply = on => { document.body.classList.toggle(cls, on); boxes.forEach(b => { b.checked = on; }); store('zh:' + cls, on ? '1' : '0'); };
    apply(store('zh:' + cls) === '1');
    boxes.forEach(b => b.addEventListener('change', () => apply(b.checked)));
  });

  /* ---- giọng đọc tiếng Hoa phổ thông ---- */
  const synth = window.speechSynthesis;
  const vName = $('#voice-name'), vWarn = $('#voice-warn'), slowBox = $('#slow');
  let voice = null;
  if (slowBox) {
    slowBox.checked = store('zh:slow') === '1';
    slowBox.addEventListener('change', () => store('zh:slow', slowBox.checked ? '1' : '0'));
  }
  const pickVoice = () => {
    if (!synth) return;
    const all = synth.getVoices();
    const vs = all.filter(v => /^zh[-_](CN|Hans)/i.test(v.lang) || /^cmn/i.test(v.lang));
    voice = vs.find(v => /google/i.test(v.name)) || vs.find(v => /tingting|ting-ting|xiaoxiao|yaoyao/i.test(v.name)) || vs.find(v => v.localService) || vs[0] || null;
    if (vName) vName.textContent = voice ? voice.name : 'chưa có';
    if (vWarn) vWarn.hidden = !!voice || !all.length;
  };
  if (synth) { pickVoice(); synth.addEventListener && synth.addEventListener('voiceschanged', pickVoice); }
  else if (vWarn) { vWarn.hidden = false; vWarn.textContent = 'Trình duyệt này không hỗ trợ đọc to.'; }

  let playing = null;
  const say = (text, el) => {
    if (!synth) return;
    synth.cancel();
    if (playing) playing.classList.remove('on');
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'zh-CN';
    if (voice) u.voice = voice;
    u.rate = slowBox && slowBox.checked ? 0.55 : 0.85;
    if (el) { el.classList.add('on'); playing = el; u.onend = u.onerror = () => el.classList.remove('on'); }
    synth.speak(u);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-say]');
    if (b) { e.preventDefault(); say(b.dataset.say, b); }
  });
  window.ZH = { say };

  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  /* ---- trò luyện tai: nghe một chữ, chọn đáp án ----
     ZH_GAME là mảng [chữ, pinyin, thanh 1–4, nghĩa] (đoán thanh)
     hoặc {opts: [nhãn…], items: [[chữ, pinyin, số thứ tự đáp án, nghĩa], …]} */
  const G = window.ZH_GAME, gHost = $('#tone-game');
  if (G && gHost) {
    const toneMode = Array.isArray(G);
    const LABELS = toneMode ? ['Thanh 1 ˉ', 'Thanh 2 ˊ', 'Thanh 3 ˇ', 'Thanh 4 ˋ'] : G.opts;
    const ITEMS = toneMode ? G.map(x => [x[0], x[1], x[2] - 1, x[3]]) : G.items;
    const play = gHost.querySelector('.game__play'), opts = gHost.querySelector('.game__opts'),
      msg = gHost.querySelector('.game__msg'), stat = gHost.querySelector('.game__stat');
    const label = play.lastChild;
    let bag = [], cur = null, last = null, ok = 0, n = 0, streak = 0;
    LABELS.forEach((lb, i) => {
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = lb; b.dataset.i = i; b.disabled = true;
      if (toneMode) b.className = 't' + (i + 1);
      b.addEventListener('click', () => {
        if (!cur) return;
        const good = i === cur[2];
        opts.querySelectorAll('button').forEach(x => { x.disabled = true; if (+x.dataset.i === cur[2]) x.classList.add('ok'); });
        if (!good) b.classList.add('no');
        n++; if (good) { ok++; streak++; } else streak = 0;
        msg.innerHTML = (good ? 'Đúng! ' : 'Chưa đúng. ') + `Đó là <span class="zh">${cur[0]}</span> <b class="py">${cur[1]}</b> · ${cur[3]}`;
        stat.textContent = `Đúng ${ok} / ${n}` + (streak >= 5 ? ` · chuỗi ${streak} câu liền!` : '');
        label.textContent = ' Nghe chữ tiếp theo';
        cur = null;
      });
      opts.appendChild(b);
    });
    play.addEventListener('click', () => {
      if (!cur) {
        if (!bag.length) bag = shuffle(ITEMS);
        cur = last = bag.pop();
        opts.querySelectorAll('button').forEach(x => { x.disabled = false; x.classList.remove('ok', 'no'); });
        msg.textContent = toneMode ? 'Chữ này mang thanh mấy?' : 'Bạn nghe thấy gì?';
        label.textContent = ' Nghe lại';
      }
      say((cur || last)[0], play);
    });
  }

  /* ---- chữ Hán: hoạt hình thứ tự nét và tập viết (Hanzi Writer) ---- */
  const pads = document.querySelectorAll('.ch__pad');
  if (pads.length) {
    const css = n => getComputedStyle(root).getPropertyValue(n).trim();
    const writers = new Map();
    const getW = pad => {
      if (!window.HanziWriter) return null;
      if (!writers.has(pad)) {
        pad.querySelector('.ch__fb').hidden = true;
        writers.set(pad, HanziWriter.create(pad, pad.dataset.char, {
          width: 132, height: 132, padding: 8, showOutline: true,
          strokeColor: css('--ink'), outlineColor: css('--line'), radicalColor: css('--p600'),
          highlightColor: css('--o500'), drawingColor: css('--p700'), strokeAnimationSpeed: 1.1, delayBetweenStrokes: 180,
          onLoadCharDataError: () => { pad.querySelector('.ch__fb').hidden = false; }
        }));
      }
      return writers.get(pad);
    };
    const init = () => pads.forEach(getW);
    if (window.HanziWriter) init(); else window.addEventListener('load', init);
    document.addEventListener('click', e => {
      const b = e.target.closest('.ch__btn');
      if (!b) return;
      const pad = b.closest('.ch').querySelector('.ch__pad'), w = getW(pad);
      if (!w) return;
      if (b.dataset.act === 'anim') { w.cancelQuiz && w.cancelQuiz(); w.showCharacter(); w.animateCharacter(); }
      else { w.quiz({ showHintAfterMisses: 2, onComplete: () => { b.textContent = 'Viết lại'; } }); b.textContent = 'Đang viết…'; }
    });
  }

  /* ---- ôn tập ---- */
  const Q = window.ZH_QUIZ, host = $('#quiz');
  if (!Q || !host) return;
  const scoreEl = $('#score');
  let right = 0, total = 0, all = 0;
  const tally = () => {
    scoreEl.textContent = total ? `Đúng ${right} / ${total} câu` + (total === all ? (right === all ? '. Tuyệt vời, bạn đã sẵn sàng cho bài sau!' : '. Xem lại các câu sai rồi làm lại nhé.') : '.') : '';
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
      (blk.keep ? it.opts : shuffle(it.opts)).forEach(op => {
        const b = document.createElement('button'); b.type = 'button'; b.textContent = op; b.dataset.v = op;
        if (blk.zhw) { b.className = 'zhw'; b.lang = 'zh-CN'; }
        b.addEventListener('click', () => {
          o.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.v === it.ans) x.classList.add('ok'); });
          total++;
          if (op === it.ans) right++; else b.classList.add('no');
          const w = q.querySelector('.q__why'); w.hidden = false; w.textContent = (op === it.ans ? 'Đúng rồi! ' : 'Chưa đúng. ') + it.why;
          tally();
        });
        o.appendChild(b);
      });
      box.appendChild(q);
    });
  });
})();
