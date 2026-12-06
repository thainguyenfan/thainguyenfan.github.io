// Dùng chung cho các trang thơ Bác: sáng/tối, chuyển bản thơ, nghe đọc.
(() => {
  const root = document.documentElement, tbtn = document.getElementById('theme-btn');
  const set = d => { root.setAttribute('data-theme', d ? 'dark' : 'light'); tbtn.setAttribute('aria-pressed', d); };
  let saved = 'light'; try { saved = JSON.parse(localStorage.getItem('ddn:theme')) || 'light'; } catch (e) {}
  set(saved === 'dark');
  tbtn.addEventListener('click', () => { const d = root.getAttribute('data-theme') !== 'dark'; set(d); try { localStorage.setItem('ddn:theme', JSON.stringify(d ? 'dark' : 'light')); } catch (e) {} });

  const btn = document.getElementById('read'), label = btn.querySelector('span');
  const synth = window.speechSynthesis;
  let voice = null, playing = false;
  const clear = () => document.querySelectorAll('.verse span.on').forEach(l => l.classList.remove('on'));
  const stop = () => { if (synth) synth.cancel(); playing = false; clear(); label.textContent = 'Nghe đọc thơ'; };

  // Chuyển giữa Dịch thơ / Phiên âm / Dịch nghĩa (nếu trang có)
  const tabs = [...document.querySelectorAll('.tab')];
  tabs.forEach(t => t.addEventListener('click', () => {
    stop();
    tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on); document.getElementById(x.getAttribute('aria-controls')).hidden = !on; });
  }));
  const panel = () => document.querySelector('.verse:not([hidden])');

  // Nghe đọc bản đang mở bằng giọng tiếng Việt của trình duyệt (nếu máy có)
  if (!synth) { btn.disabled = true; return; }
  const pick = () => { voice = synth.getVoices().find(v => /^vi/i.test(v.lang)) || null;
    btn.disabled = !voice; btn.title = voice ? '' : 'Máy hoặc trình duyệt chưa có giọng đọc tiếng Việt'; };
  pick(); synth.onvoiceschanged = pick;
  btn.addEventListener('click', () => {
    if (playing) return stop();
    const lines = [...panel().querySelectorAll('span')];
    playing = true; label.textContent = 'Dừng đọc';
    lines.forEach((l, i) => {
      const u = new SpeechSynthesisUtterance(l.textContent);
      u.voice = voice; u.lang = voice.lang; u.rate = .8;
      u.onstart = () => { clear(); l.classList.add('on'); };
      if (i === lines.length - 1) u.onend = stop;
      synth.speak(u);
    });
  });
})();
