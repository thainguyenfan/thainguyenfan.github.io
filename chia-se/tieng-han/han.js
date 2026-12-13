/* Tiếng Hàn · giao diện sáng/tối, giọng đọc ko-KR, ẩn phiên âm/nghĩa, thứ tự nét, ôn tập (window.KO_QUIZ) và luyện tai (window.KO_GAME) */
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
  [['#hide-rm', 'hide-rm', 'ko:hide-rm'], ['#hide-vn', 'hide-vn', 'ko:hide-vn']].forEach(([sel, cls, key]) => {
    const box = $(sel);
    if (!box) return;
    box.checked = store(key) === '1';
    root.classList.toggle(cls, box.checked);
    box.addEventListener('change', () => { root.classList.toggle(cls, box.checked); store(key, box.checked ? '1' : '0'); });
  });

  /* ---- giọng đọc tiếng Hàn ---- */
  const synth = window.speechSynthesis;
  const vName = $('#voice-name'), vWarn = $('#voice-warn'), slowBox = $('#slow');
  let voice = null;
  if (slowBox) {
    slowBox.checked = store('ko:slow') === '1';
    slowBox.addEventListener('change', () => store('ko:slow', slowBox.checked ? '1' : '0'));
  }
  const pickVoice = () => {
    if (!synth) return;
    const vs = synth.getVoices().filter(v => /^ko([-_]|$)/i.test(v.lang));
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
    u.lang = 'ko-KR';
    if (voice) u.voice = voice;
    u.rate = slowBox && slowBox.checked ? 0.6 : 0.9;
    if (el) { el.classList.add('on'); playing = el; u.onend = u.onerror = () => el.classList.remove('on'); }
    synth.speak(u);
  };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-say]');
    if (b) { e.preventDefault(); say(b.dataset.say, b); }
  });
  window.KO = { say };

  const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>';
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  /* ---- luyện tai ---- */
  const G = window.KO_GAME, gHost = $('#ear-game');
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
      msg.innerHTML = (good ? 'Đúng! ' : 'Chưa đúng. ') + `Đó là <span class="ko" lang="ko">${cur[0]}</span> ${cur[1]} · ${cur[3]}. <button class="say" type="button" data-say="${cur[0]}" aria-label="Nghe lại">${ICON}</button>`;
      stat.textContent = `Đúng ${ok} / ${n}` + (streak >= 5 ? ` · ${streak} câu liền, tai bạn đã quen rồi!` : '');
      label.textContent = ' Nghe từ tiếp theo';
      cur = null;
    }));
    play.addEventListener('click', () => {
      if (!cur) {
        if (!bag.length) bag = shuffle(G);
        cur = last = bag.pop();
        buttons.forEach(x => { x.disabled = false; x.classList.remove('ok', 'no'); });
        msg.textContent = gHost.dataset.ask || 'Bạn nghe thấy gì?';
        label.textContent = ' Nghe lại';
      }
      say((cur || last)[0], play);
    });
  }

  /* ---- thứ tự nét ---- */
  const animate = sk => {
    const paths = [...sk.querySelectorAll('.ink path')];
    if (sk._timer) clearTimeout(sk._timer);
    paths.forEach(p => { const L = p.getTotalLength(); p.style.transition = 'none'; p.style.strokeDasharray = `${L} ${L}`; p.style.strokeDashoffset = L; p.classList.remove('cur'); });
    let i = 0;
    const step = () => {
      if (i > 0) paths[i - 1].classList.remove('cur');
      if (i >= paths.length) return;
      const p = paths[i], L = p.getTotalLength(), ms = Math.max(350, L * 7);
      p.getBoundingClientRect();
      p.classList.add('cur');
      p.style.transition = `stroke-dashoffset ${ms}ms ease-in-out`;
      p.style.strokeDashoffset = 0;
      i++;
      sk._timer = setTimeout(step, ms + 220);
    };
    step();
  };
  document.querySelectorAll('.sk').forEach(sk => sk.addEventListener('click', () => animate(sk)));

  /* ---- tiện ích Hangul ---- */
  const CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ';
  const JONG = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'];
  const R_CHO = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 'ss', '', 'j', 'jj', 'ch', 'k', 't', 'p', 'h'];
  const R_JUNG = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe', 'yo', 'u', 'wo', 'we', 'wi', 'yu', 'eu', 'ui', 'i'];
  const R_JONG = ['', 'k', 'k', 'k', 'n', 'n', 'n', 't', 'l', 'k', 'm', 'l', 'l', 'l', 'p', 'l', 'm', 'p', 'p', 't', 't', 'ng', 't', 't', 'k', 't', 'p', 't'];
  const comp = (l, v, t = 0) => String.fromCharCode(0xAC00 + (l * 21 + v) * 28 + t);
  const dec = ch => { const c = ch.charCodeAt(0) - 0xAC00; return c < 0 || c > 11171 ? null : [Math.floor(c / 588), Math.floor(c % 588 / 28), c % 28]; };
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const sayBtn = t => `<button class="say" type="button" data-say="${esc(t)}" aria-label="Nghe ${esc(t)}">${ICON}</button>`;

  /* ---- bộ ghép chữ ---- */
  document.querySelectorAll('.cz').forEach(cz => {
    const st = { c: 18, v: 0, t: 4 };
    const out = cz.querySelector('.cz__ch'), rm = cz.querySelector('.cz__rm'), eq = cz.querySelector('.cz__eq'), sb = cz.querySelector('.cz__out .say');
    const draw = () => {
      const ch = comp(st.c, st.v, st.t);
      out.textContent = ch; sb.dataset.say = ch;
      rm.textContent = R_CHO[st.c] + R_JUNG[st.v] + R_JONG[st.t];
      eq.textContent = CHO[st.c] + ' + ' + JUNG[st.v] + (st.t ? ' + ' + JONG[st.t] : '');
      cz.querySelectorAll('[data-p]').forEach(b => b.classList.toggle('on', st[b.dataset.p] === +b.dataset.i));
    };
    cz.addEventListener('click', e => {
      const b = e.target.closest('[data-p]');
      if (!b) return;
      st[b.dataset.p] = +b.dataset.i; draw(); say(comp(st.c, st.v, st.t), sb);
    });
    draw();
    const inp = cz.querySelector('.cz__in'), parts = cz.querySelector('.cz__parts');
    if (inp) {
      const split = () => {
        parts.innerHTML = [...inp.value].map(ch => {
          const d = dec(ch);
          if (!d) return '';
          return `<span class="cz__blk"><b lang="ko">${ch}</b><small><i class="c">${CHO[d[0]]}</i><i class="v">${JUNG[d[1]]}</i>${d[2] ? `<i class="f">${JONG[d[2]]}</i>` : ''}</small></span>`;
        }).join('') || '<span class="cz__hint">Gõ chữ Hàn vào ô trên.</span>';
      };
      inp.addEventListener('input', split); split();
    }
  });

  /* ---- máy chia động từ ---- */
  const IRR = { '듣다': '들어', '걷다': '걸어', '묻다': '물어', '싣다': '실어', '돕다': '도와', '곱다': '고와', '덥다': '더워', '춥다': '추워', '쉽다': '쉬워', '어렵다': '어려워', '맵다': '매워', '귀엽다': '귀여워', '가깝다': '가까워', '무겁다': '무거워', '가볍다': '가벼워', '즐겁다': '즐거워', '반갑다': '반가워', '고맙다': '고마워', '아름답다': '아름다워', '눕다': '누워', '모르다': '몰라', '부르다': '불러', '빠르다': '빨라', '다르다': '달라', '고르다': '골라', '자르다': '잘라', '마르다': '말라', '오르다': '올라', '기르다': '길러', '흐르다': '흘러', '낫다': '나아', '짓다': '지어', '붓다': '부어', '긋다': '그어', '하얗다': '하얘', '그렇다': '그래', '어떻다': '어때', '이렇다': '이래', '빨갛다': '빨개', '노랗다': '노래', '파랗다': '파래', '까맣다': '까매' };
  const conjBase = v => {
    v = v.trim();
    if (!/^[가-힣]+다$/.test(v)) return { err: 'Hãy gõ một động từ hoặc tính từ ở dạng từ điển, tận cùng bằng 다, ví dụ 먹다.' };
    if (v === '이다' || v === '아니다') return { err: '이다 và 아니다 chia riêng: 학생이에요, 의사예요, 아니에요 (bài 12).' };
    if (IRR[v]) return { f: IRR[v], why: `«${v}» là từ <b>bất quy tắc</b> (bài 32 học kỹ). Tạm thời nhớ thuộc dạng này.` };
    const stem = v.slice(0, -1), last = stem.slice(-1), pre = stem.slice(0, -1), [l, vo, t] = dec(last), V = JUNG[vo];
    if (last === '하') return { f: pre + '해', why: 'Gốc tận cùng bằng <b>하</b> → luôn thành <b>해</b>.' };
    if (t) { const a = V === 'ㅏ' || V === 'ㅗ'; return { f: stem + (a ? '아' : '어'), why: `Âm tiết cuối của gốc là «${last}», có patchim, nguyên âm ${V} → thêm <b>${a ? '아' : '어'}</b>.` }; }
    const M = { 'ㅏ': ['ㅏ', 'ㅏ + 아 gộp thành ㅏ'], 'ㅓ': ['ㅓ', 'ㅓ + 어 gộp thành ㅓ'], 'ㅕ': ['ㅕ', 'ㅕ + 어 gộp thành ㅕ'], 'ㅐ': ['ㅐ', 'ㅐ + 어 gộp thành ㅐ'], 'ㅔ': ['ㅔ', 'ㅔ + 어 gộp thành ㅔ'], 'ㅗ': ['ㅘ', 'ㅗ + 아 → ㅘ'], 'ㅜ': ['ㅝ', 'ㅜ + 어 → ㅝ'], 'ㅣ': ['ㅕ', 'ㅣ + 어 → ㅕ'], 'ㅚ': ['ㅙ', 'ㅚ + 어 → ㅙ'] };
    if (M[V]) return { f: pre + comp(l, JUNG.indexOf(M[V][0])), why: `Âm tiết cuối của gốc là «${last}», không có patchim: <b>${M[V][1]}</b>.` };
    if (V === 'ㅡ') {
      const pd = pre ? dec(pre.slice(-1)) : null, pv = pd ? JUNG[pd[1]] : '', a = pv === 'ㅏ' || pv === 'ㅗ';
      return { f: pre + comp(l, JUNG.indexOf(a ? 'ㅏ' : 'ㅓ')), why: `Nguyên âm <b>ㅡ rơi mất</b>, rồi xét âm tiết đứng trước${pv ? ` (${pv})` : ' (không có, nên chọn ㅓ)'} → ${a ? 'ㅏ' : 'ㅓ'}.` };
    }
    return { f: stem + '어', why: `Nguyên âm ${V} → thêm <b>어</b>.` };
  };
  const addSS = f => { const d = dec(f.slice(-1)); return f.slice(0, -1) + comp(d[0], d[1], 20); };
  document.querySelectorAll('.cj').forEach(cj => {
    const inp = cj.querySelector('.cj__in'), out = cj.querySelector('.cj__out'), mode = cj.dataset.mode;
    const run = () => {
      const r = conjBase(inp.value);
      if (r.err) { out.innerHTML = `<p class="cj__why">${r.err}</p>`; return; }
      const rows = [];
      if (mode !== 'past') rows.push(['Hiện tại', r.f + '요']);
      if (mode !== 'present') rows.push(['Quá khứ', addSS(r.f) + '어요']);
      out.innerHTML = rows.map(([k, w]) => `<div class="cj__row"><span>${k}</span><b lang="ko">${w}</b>${sayBtn(w)}</div>`).join('') +
        `<p class="cj__why">${r.why}${mode !== 'present' ? ' Quá khứ: gắn <b>ㅆ</b> vào dưới khối cuối, rồi thêm <b>어요</b>.' : ''}</p>`;
    };
    inp.addEventListener('input', run);
    cj.querySelectorAll('[data-v]').forEach(b => b.addEventListener('click', () => { inp.value = b.dataset.v; run(); }));
    run();
  });

  /* ---- số đếm ---- */
  const SD = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
  const sino4 = n => { let s = ''; [[1000, '천'], [100, '백'], [10, '십']].forEach(([u, w]) => { const d = Math.floor(n / u) % 10; if (d) s += (d > 1 ? SD[d] : '') + w; }); return s + SD[n % 10]; };
  const sino = n => {
    if (n === 0) return '영';
    const p = [], eok = Math.floor(n / 1e8), man = Math.floor(n / 1e4) % 1e4, rest = n % 1e4;
    if (eok) p.push(sino4(eok) + '억');
    if (man) p.push((man === 1 ? '' : sino4(man)) + '만');
    if (rest) p.push(sino4(rest));
    return p.join(' ');
  };
  const NT = ['', '열', '스물', '서른', '마흔', '쉰', '예순', '일흔', '여든', '아흔'], NU = ['', '하나', '둘', '셋', '넷', '다섯', '여섯', '일곱', '여덟', '아홉'], NC = { '하나': '한', '둘': '두', '셋': '세', '넷': '네' };
  const native = (n, ctr) => {
    if (n < 1 || n > 99) return null;
    let tw = NT[Math.floor(n / 10)], uw = NU[n % 10];
    if (ctr) { if (uw) uw = NC[uw] || uw; else if (n === 20) tw = '스무'; }
    return tw + uw;
  };
  document.querySelectorAll('.nm').forEach(nm => {
    const inp = nm.querySelector('input'), out = nm.querySelector('.nm__out');
    const run = () => {
      const n = parseInt(inp.value.replace(/\D/g, ''), 10);
      if (isNaN(n) || n > 999999999) { out.innerHTML = '<p class="cj__why">Gõ một số từ 0 tới 999.999.999.</p>'; return; }
      const rows = [['Số Hán-Hàn', sino(n)], ['Tiền', (n ? sino(n) : '영') + ' 원']];
      const a = native(n), b = native(n, true);
      if (a) rows.push(['Số thuần Hàn', a], ['Đếm đồ vật', b + ' 개'], ['Tuổi', b + ' 살']);
      else rows.push(['Số thuần Hàn', '<i>chỉ dùng từ 1 tới 99, lớn hơn thì người Hàn dùng số Hán-Hàn</i>']);
      out.innerHTML = rows.map(([k, w]) => `<div class="cj__row"><span>${k}</span><b lang="ko">${w}</b>${/<i>/.test(w) ? '' : sayBtn(w)}</div>`).join('');
    };
    inp.addEventListener('input', run);
    nm.querySelectorAll('[data-n]').forEach(b => b.addEventListener('click', () => { inp.value = b.dataset.n; run(); }));
    run();
  });

  /* ---- đồng hồ ---- */
  document.querySelectorAll('.ck').forEach(ck => {
    const [ap, h, m] = ck.querySelectorAll('select'), out = ck.querySelector('.ck__out');
    const run = () => {
      const H = +h.value, Mi = +m.value, hh = native(H, true) + ' 시';
      const full = `${ap.value} ${hh}` + (Mi ? ` ${sino(Mi)} 분` : '');
      const rows = [['Đọc là', full]];
      if (Mi === 30) rows.push(['Hoặc', `${ap.value} ${hh} 반`]);
      out.innerHTML = rows.map(([k, w]) => `<div class="cj__row"><span>${k}</span><b lang="ko">${w}</b>${sayBtn(w)}</div>`).join('') +
        `<p class="cj__why">Giờ dùng số <b>thuần Hàn</b> (${native(H, true)}), phút dùng số <b>Hán-Hàn</b>${Mi ? ` (${sino(Mi)})` : ''}.</p>`;
    };
    [ap, h, m].forEach(x => x.addEventListener('change', run)); run();
  });

  /* ---- ôn tập ---- */
  const Q = window.KO_QUIZ, host = $('#quiz');
  if (!Q || !host) return;
  const scoreEl = $('#score');
  let right = 0, total = 0, all = 0;
  const tally = () => {
    scoreEl.textContent = total ? `Đúng ${right} / ${total} câu` + (total === all ? (right === all ? `. Tuyệt vời, bạn đã sẵn sàng cho ${window.KO_NEXT || 'bài tiếp theo'}!` : '. Xem lại các câu sai rồi làm lại nhé.') : '.') : '';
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
