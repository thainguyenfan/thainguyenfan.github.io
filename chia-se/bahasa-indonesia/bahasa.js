/* Bahasa Indonesia · giao diện sáng/tối, giọng đọc id-ID và phần ôn tập (dữ liệu: window.BI_QUIZ) */
(() => {
  'use strict';
  const root = document.documentElement, $ = s => document.querySelector(s);

  /* ---- sáng / tối ---- */
  const btn = $('#theme-btn');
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

  /* ---- giọng đọc tiếng Indonesia ---- */
  const synth = window.speechSynthesis;
  const vName = $('#voice-name'), vWarn = $('#voice-warn'), slowBox = $('#slow');
  let voice = null;
  try { slowBox && (slowBox.checked = localStorage.getItem('bi:slow') === '1'); } catch (e) {}
  slowBox && slowBox.addEventListener('change', () => { try { localStorage.setItem('bi:slow', slowBox.checked ? '1' : '0'); } catch (e) {} });

  const pickVoice = () => {
    if (!synth) return;
    const vs = synth.getVoices().filter(v => /^(id|in)[-_]/i.test(v.lang) || /^id$/i.test(v.lang));
    voice = vs.find(v => /google/i.test(v.name)) || vs.find(v => v.localService) || vs[0] || null;
    if (vName) vName.textContent = voice ? voice.name : 'chưa có';
    if (vWarn) vWarn.hidden = !!voice || !synth.getVoices().length;
  };
  if (synth) { pickVoice(); synth.addEventListener && synth.addEventListener('voiceschanged', pickVoice); }
  else if (vWarn) { vWarn.hidden = false; vWarn.textContent = 'Trình duyệt này không hỗ trợ đọc to.'; }

  let playing = null;
  const say = (text, el) => {
    if (!synth) return;
    synth.cancel();
    if (playing) playing.classList.remove('on');
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'id-ID';
    if (voice) u.voice = voice;
    u.rate = slowBox && slowBox.checked ? 0.6 : 0.9;
    if (el) { el.classList.add('on'); playing = el; u.onend = u.onerror = () => el.classList.remove('on'); }
    synth.speak(u);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-say]');
    if (b) { e.preventDefault(); say(b.dataset.say, b); }
  });
  window.BI = { say };

  /* ---- ôn tập ---- */
  const Q = window.BI_QUIZ, host = $('#quiz');
  if (!Q || !host) return;
  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>';
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const scoreEl = $('#score');
  let right = 0, total = 0, all = 0;
  const tally = () => {
    scoreEl.textContent = total ? `Đúng ${right} / ${total} câu` + (total === all ? (right === all ? '. Tuyệt vời, bạn đã sẵn sàng cho Bài 2!' : '. Xem lại các câu sai rồi làm lại nhé.') : '.') : '';
  };

  Q.forEach((blk, n) => {
    const h = document.createElement('h3'); h.textContent = `${n + 1}. ${blk.title}`; host.appendChild(h);
    if (blk.hint) { const p = document.createElement('p'); p.style.marginTop = '4px'; p.textContent = blk.hint; host.appendChild(p); }
    const box = document.createElement('div'); box.className = 'quiz'; host.appendChild(box);
    (blk.shuffle === false ? blk.items : shuffle(blk.items)).forEach(it => {
      all++;
      const q = document.createElement('div'); q.className = 'q';
      const play = it.say ? `<button class="say" type="button" data-say="${it.say}" aria-label="Nghe">${ICON}</button>` : '';
      q.innerHTML = `<div class="q__ask">${play}<span>${it.ask}</span></div><div class="q__opts"></div><p class="q__why" hidden></p>`;
      const o = q.querySelector('.q__opts');
      shuffle(it.opts).forEach(op => {
        const b = document.createElement('button'); b.type = 'button'; b.textContent = op; b.dataset.v = op;
        if (blk.idw) { b.className = 'idw'; b.lang = 'id'; }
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
