/* Mẩu chuyện của cha — dựng trang truyện, đọc thoại bằng giọng trình duyệt. Hình vẽ ở ve.js.
   Mỗi bài khai báo window.STORY (do _src/build.py sinh ra). */
(() => {
  'use strict';
  const { sceneSVG, avatar } = window.MCCC;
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
        <span class="en" lang="${HL}">${esc(b.en).replace(/^(…|\.\.\.)(?=\S)/, '$1\u2060')}</span></div>`;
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
  // chỉ cho hình chuyển động khi khung đang nằm trên màn hình
  if ('IntersectionObserver' in window) { const live = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('off', !e.isIntersecting))); document.querySelectorAll('.panel').forEach(p => live.observe(p)); }

  // lời thoại đầy đủ
  const script = $('#script');
  if (script) script.innerHTML = lines.filter(l => l.kind !== 'sfx' || l.script).map((l, i) =>
    `<li data-n="${lines.indexOf(l)}"><span class="who">${esc(NAME[l.who] || l.who)}</span><span><span class="en" lang="${HL}">${esc(l.en)}</span>${l.rom ? `<br><i class="rom">${esc(l.rom)}</i>` : ''}<br><span class="vi">${esc(l.vi || '')}</span></span><button class="say tts" type="button" data-line="${lines.indexOf(l)}" aria-label="Nghe">${SAY}</button></li>`).join('');

  // câu nói hay
  const ph = $('#phrases');
  if (ph) ph.innerHTML = st.phrases.map(p => `<div class="ph"><div class="en" lang="${HL}"><span>${esc(p.en)}</span><button class="say tts" type="button" data-say="${esc(p.say || p.en)}" aria-label="Nghe">${SAY}</button></div>${p.rom ? `<div class="rom">${esc(p.rom)}</div>` : ''}<div class="mean">${esc(p.vi)}</div><div class="note">${p.note}</div></div>`).join('');
  const ls = $('#lesson');
  if (ls && st.lesson) ls.innerHTML = `${st.hid ? `<dl class="hid"><div><dt>Cha nói</dt><dd>${st.hid.say}</dd></div><div><dt>Cha giấu</dt><dd>${st.hid.truth}</dd></div></dl>` : ''}<p class="big">${st.lesson.t}</p><p>${st.lesson.b}</p>${st.todo ? `<p class="todo"><b>Một việc nhỏ hôm nay</b>${st.todo}</p>` : ''}`;
  const vs = $('#vs');
  if (vs) vs.innerHTML = st.vs.map(v => `<div class="vs-row"><div class="vn"><small>Cha Việt nói</small>${esc(v.vn)}</div><div class="bad"><small>Dịch từng chữ</small><span lang="en">${esc(v.bad)}</span></div><div class="good"><small>Người Anh/Mỹ nói</small><span lang="en">${esc(v.good)}</span></div></div>`).join('');
  const cu = $('#culture');
  if (cu) cu.innerHTML = st.culture.map(c => `<div>${c}</div>`).join('');
  const qz = $('#quiz');
  if (qz) qz.innerHTML = st.quiz.map((q, qi) => `<div class="q" data-a="${q.a}"><p>${qi + 1}. ${q.q}</p><div class="opts">${q.opts.map((o, oi) => `<button type="button" data-i="${oi}" lang="${HL}">${esc(o)}</button>`).join('')}</div><div class="why">${q.why}</div></div>`).join('');
  qz && qz.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const q = b.closest('.q'); if (q.classList.contains('done')) return;
    const ok = +b.dataset.i === +q.dataset.a;
    b.classList.add(ok ? 'ok' : 'no');
    if (ok) { q.classList.add('done'); speak({ en: b.textContent, who: 'ke' }); }
  });

  /* ---------- Giọng đọc ---------- */
  const synth = window.speechSynthesis;
  if (!synth) document.documentElement.classList.add('no-tts');
  let voices = [];
  const loadVoices = () => { voices = synth ? synth.getVoices().filter(v => LCFG.re.test(v.lang)) : []; };
  loadVoices(); synth && synth.addEventListener && synth.addEventListener('voiceschanged', loadVoices);
  const AGE = Object.fromEntries((st.cast || []).map(c => [c.who, +c.age || 0]));
  const kidPitch = a => Math.max(1.05, 1.65 - (a - 4) * .07);
  const grow = (w, man) => { const a = AGE[w] || 4; return a < 13 ? { pitch: kidPitch(a), rate: .93 } : man ? { pitch: .85, rate: .97 } : { pitch: 1.25, rate: .97 }; };
  const me = AGE.me || 35, cha = AGE.cha || 40, bin = AGE.bin || 4;
  // giọng nam cho cha, chú Tư, Bin lớn và người kể (nếu máy có)
  const MALE = { en: /\b(daniel|alex|aaron|guy|david|mark|tom|reed|eddy|google uk english male)\b/i, ko: /injoon|minsu|reed|eddy/i, zh: /yunxi|yunyang|kangkang|reed|eddy/i, th: /niwat/i, km: /piseth/i, id: /ardi|andika/i }[LG];
  const isMan = w => w === 'cha' || w === 'ke' || w === 'tu' || (w === 'bin' && bin >= 15);
  const VOICE = { me: { pitch: Math.max(.86, 1.14 - (me - 29) * .007), rate: Math.max(.83, .95 - (me - 29) * .003) }, cha: { pitch: .78 - Math.max(0, cha - 50) * .004, rate: Math.max(.76, .92 - Math.max(0, cha - 45) * .006) }, ke: { pitch: .95, rate: .92 }, tu: { pitch: .85, rate: 1 }, ban: { pitch: 1.35, rate: .97 }, ngoai: { pitch: .88, rate: .85 }, bin: grow('bin', 1), na: grow('na'), mit: { pitch: 1.7, rate: .92 }, vy: { pitch: 1.25, rate: .96 }, nurse: { pitch: 1.2, rate: .95 }, lan: { pitch: 1.05, rate: .95 } };
  const pickVoice = who => {
    const us = voices.filter(v => LCFG.pref.test(v.lang));
    const pool = us.length ? us : voices;
    const man = isMan(who) && (pool.find(v => MALE.test(v.name)) || voices.find(v => MALE.test(v.name))); if (man) return man;
    return pool.find(v => LCFG.nice.test(v.name)) || pool[0] || null;
  };
  const rateSel = $('#rate');
  function speak(l) {
    return new Promise(res => {
      if (!synth) return setTimeout(res, 600 + l.en.length * 900 / LCFG.cps);
      synth.cancel();
      const u = new SpeechSynthesisUtterance(l.say || l.en);
      const v = pickVoice(l.who); if (v) u.voice = v;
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
    const p = e.target.closest('[data-say]'); if (p) speak({ en: p.dataset.say, who: 'ke' });
  });
  document.addEventListener('keydown', e => { const b = e.target.closest && e.target.closest('.bubble'); if (b && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); sayLine(+b.dataset.n); } });

  const viBtn = $('#vi');
  viBtn && viBtn.addEventListener('click', () => {
    const on = document.body.classList.toggle('show-vi');
    viBtn.setAttribute('aria-pressed', on);
  });
  const cast = $('#cast');
  if (cast) cast.innerHTML = st.cast.map(c => `<li>${avatar(c.who, c.age)}${esc(c.name)} <small>${esc(c.role || '')}</small></li>`).join('');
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
