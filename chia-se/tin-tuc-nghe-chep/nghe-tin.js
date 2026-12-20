(() => {
  'use strict';
  const B = window.BAI, N = B.s.length;
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const store = {
    get(k, d) { try { const v = localStorage.getItem('ddn:' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('ddn:' + k, JSON.stringify(v)); } catch (e) {} }
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const msg = t => { $('#msg').hidden = !t; $('#msg').textContent = t || ''; };

  /* ---------- Dữ liệu câu ---------- */
  const S = B.s.map(s => {
    const chunks = s.x.split('|').map(c => c.split(' ').map(w => ({
      w: w.replace(/[\[\]^@]/g, ''), gap: w.includes('['), st: w.includes('^'), name: w.includes('@')
    })));
    return { ...s, chunks, words: chunks.flat(), a: s.t[0][0], b: s.t[s.t.length - 1][1] };
  });

  /* ---------- Phát tiếng ---------- */
  const au = $('#voa'); au.src = B.audio; // thẻ <video crossorigin>: vừa có hình, vừa khuếch đại được
  // Tiếng gốc của VOA rất nhỏ (khoảng -28 LUFS) nên khuếch đại, rồi chặn đỉnh để không rè.
  let boost = store.get('tin:boost', '4'), ctx = null, amp = null;
  const ampOn = () => {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!ctx && AC) {
      ctx = new AC(); amp = ctx.createGain(); amp.gain.value = boost * (B.gain || 1);
      const lim = ctx.createDynamicsCompressor();
      lim.threshold.value = -8; lim.knee.value = 4; lim.ratio.value = 20; lim.attack.value = 0.002; lim.release.value = 0.15;
      const out = ctx.createGain(); out.gain.value = 0.8;
      ctx.createMediaElementSource(au).connect(amp).connect(lim).connect(out).connect(ctx.destination);
    }
    if (ctx && ctx.state !== 'running') ctx.resume();
  };
  let yt = null, ytReady = false, run = 0;
  const stop = () => { run++; au.pause(); if (ytReady) yt.pauseVideo(); mine.pause(); $$('.play').forEach(e => e.classList.remove('play')); };

  au.addEventListener('play', () => { ampOn(); if (ytReady) yt.pauseVideo(); });
  au.addEventListener('error', () => msg('Không tải được video từ máy chủ VOA. Bạn có thể chuyển sang YouTube.'));

  // Phát đoạn [a,b]. Trả về true nếu phát trọn, false nếu bị ngắt hay lỗi.
  const playAudio = async (a, b, rate, id) => {
    ampOn(); au.playbackRate = rate;
    au.currentTime = Math.max(0, a - 0.1);
    try { await au.play(); } catch (e) {
      if (id === run) msg('Không tải được tiếng từ máy chủ VOA. Kiểm tra mạng, hoặc dùng video YouTube.');
      return false;
    }
    if (id !== run) return false;
    return new Promise(res => {
      const tick = () => {
        if (id !== run) return res(false);
        if (au.currentTime >= b + 0.12 || au.ended) { au.pause(); return res(true); }
        if (au.paused) return res(false);
        setTimeout(tick, 15);
      }; tick();
    });
  };
  const playYT = async (a, b, rate, id) => {
    yt.setPlaybackRate(rate); yt.seekTo(Math.max(0, a - 0.15), true); yt.playVideo();
    const t0 = Date.now(); let started = false;
    while (id === run) {
      const t = yt.getCurrentTime(), st = yt.getPlayerState();
      if (st === 1 && t >= a - 1 && t < b) started = true;
      if (started && t >= b + 0.15) { yt.pauseVideo(); return true; }
      if (started && st === 2) return false;
      if (!started && Date.now() - t0 > 12000) { msg('Video YouTube chưa phát được. Bấm ▶ trong video một lần, hoặc chọn “Chỉ tiếng”.'); return false; }
      await wait(40);
    }
    return false;
  };
  const play = (a, b, { rate = 1, src = 'au' } = {}) => {
    stop(); msg(''); const id = run;
    return src === 'yt' && ytReady ? playYT(a, b, rate, id) : playAudio(a, b, rate, id);
  };

  window.onYouTubeIframeAPIReady = () => {
    yt = new YT.Player('yt', {
      videoId: B.yt, playerVars: { rel: 0, playsinline: 1 },
      events: {
        onReady: () => { ytReady = true; },
        onStateChange: e => { if (e.data === 1) au.pause(); },
        onError: () => { ytReady = false; msg('Video YouTube không mở được ở đây. Bạn vẫn luyện được bằng “Chỉ tiếng”.'); }
      }
    });
  };
  if (!B.yt) $$('[data-v=yt]').forEach(b => b.remove());
  else if (location.protocol === 'file:') msg('YouTube không cho nhúng khi mở file trực tiếp. Hãy xem trang qua web hoặc localhost; phần chép chính tả vẫn chạy được.');
  else { const s = document.createElement('script'); s.src = 'https://www.youtube.com/iframe_api'; document.head.append(s); }

  /* ---------- Thu âm ---------- */
  const mine = new Audio(); let recorder = null;
  const startRec = async onDone => {
    if (!navigator.mediaDevices || !window.MediaRecorder) { msg('Trình duyệt này không thu âm được. Thử Chrome, Edge hoặc Safari bản mới.'); return false; }
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
    catch (e) { msg('Chưa dùng được micro. Hãy cho phép micro ở thanh địa chỉ rồi thử lại.'); return false; }
    const parts = [], r = new MediaRecorder(stream);
    r.ondataavailable = e => parts.push(e.data);
    r.onstop = () => { stream.getTracks().forEach(t => t.stop()); recorder = null; onDone(URL.createObjectURL(new Blob(parts, { type: r.mimeType }))); };
    r.start(); recorder = r; return true;
  };
  const bindRec = (btn, done) => btn.addEventListener('click', async () => {
    if (recorder) { recorder.stop(); return; }
    stop(); msg(''); btn.disabled = true;
    const ok = await startRec(url => { btn.classList.remove('on'); btn.textContent = '● Thu lại'; done(url); });
    btn.disabled = false;
    if (ok) { btn.classList.add('on'); btn.textContent = '■ Dừng thu'; }
  });
  const playMine = url => new Promise(res => { mine.src = url; mine.onended = () => res(true); mine.onpause = () => res(mine.ended); mine.play().catch(() => res(false)); });

  /* ---------- Các bước ---------- */
  const tabs = ['xem', 'chep', 'noi', 'bai'];
  let tab = '', xemPos = 4;
  const show = t => {
    if (tab === 'xem') xemPos = au.currentTime;
    tab = t; stop(); if (recorder) recorder.stop();
    tabs.forEach(k => { const on = k === t; $('#tab-' + k).setAttribute('aria-selected', on); $('#tab-' + k).tabIndex = on ? 0 : -1; $('#p-' + k).hidden = !on; });
    if (t === 'xem') au.currentTime = xemPos;
    layoutVideo(t); store.set(B.id + ':tab', t);
    if (t === 'chep') renderQ(); if (t === 'noi') renderS();
  };
  const layoutVideo = t => {
    const v = t === 'xem' ? xsrc : t === 'noi' ? src : 'au';
    $('#yt-home').hidden = v === 'au'; $('#voa').hidden = v !== 'vd'; $('#ytbox').hidden = v !== 'yt';
    $('#volbar').hidden = v === 'yt';
    // Che: thanh điều khiển có sẵn nằm đúng chỗ phụ đề, nên dùng thanh riêng bên dưới video.
    const c = t === 'xem' ? che : 'no';
    $('#voa').controls = t === 'xem' && c === 'no';
    $('#cover').hidden = $('#vctl').hidden = c === 'no';
    $('#cover').classList.toggle('strip', c === 'sub');
    $('#cover').textContent = c === 'all' ? 'Đang che video, chỉ nghe tiếng' : 'Đang che phụ đề';
    if (c !== 'no') drawCtl();
  };
  tabs.forEach((k, i) => {
    $('#tab-' + k).onclick = () => show(k);
    $('#tab-' + k).onkeydown = e => {
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { const n = tabs[(i + d + 4) % 4]; show(n); $('#tab-' + n).focus(); }
    };
  });
  $('#to-chep').onclick = () => { show('chep'); scrollTo(0, 0); };
  const seg = (id, val, fn) => {
    const set = v => $$(id + ' button').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); set(val);
    $$(id + ' button').forEach(b => { b.onclick = () => { set(b.dataset.v); fn(b.dataset.v); }; });
  };
  const root = document.documentElement;
  $('#theme').onclick = () => { const d = root.getAttribute('data-theme') !== 'dark'; root.setAttribute('data-theme', d ? 'dark' : 'light'); store.set('theme', d ? 'dark' : 'light'); };

  seg('#vol', boost, v => { boost = v; store.set('tin:boost', v); if (amp) amp.gain.value = v * (B.gain || 1); });

  let xsrc = store.get('tin:xsrc', 'vd'); if (!B.yt) xsrc = 'vd';
  seg('#xsrc', xsrc, v => { stop(); xsrc = v; store.set('tin:xsrc', v); layoutVideo('xem'); });

  /* ---------- Che phụ đề / che video ở bước 1 ---------- */
  let che = store.get('tin:che', 'no'), seeking = false;
  const onYT = () => xsrc === 'yt';
  const vNow = () => onYT() ? (ytReady ? yt.getCurrentTime() : 0) : au.currentTime;
  const vLen = () => (onYT() ? (ytReady ? yt.getDuration() : 0) : au.duration) || 0;
  const vOn = () => onYT() ? ytReady && [1, 3].includes(yt.getPlayerState()) : !au.paused;
  const vSeek = s => { s = Math.max(0, s); if (!onYT()) au.currentTime = s; else if (ytReady) yt.seekTo(s, true); };
  const mmss = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
  const drawCtl = () => {
    const n = vLen(), el = $('#v-seek');
    $('#v-play').textContent = vOn() ? '❚❚ Dừng' : '▶ Phát';
    el.max = n || 100; if (!seeking) el.value = vNow();
    const at = seeking ? +el.value : vNow();
    el.setAttribute('aria-valuetext', mmss(at)); $('#v-time').textContent = mmss(at) + ' / ' + mmss(n);
  };
  const vToggle = () => {
    msg('');
    if (onYT()) {
      if (!ytReady) { msg('Video YouTube chưa sẵn sàng. Chờ vài giây, hoặc chọn “Video VOA (to)”.'); return; }
      if (vOn()) yt.pauseVideo(); else yt.playVideo();
    } else if (au.paused) { au.playbackRate = 1; au.play().catch(() => {}); } else au.pause();
    drawCtl();
  };
  $('#v-play').onclick = $('#cover').onclick = vToggle;
  $('#v-back').onclick = () => { vSeek(vNow() - 5); drawCtl(); };
  $('#v-seek').oninput = () => { seeking = true; drawCtl(); };
  $('#v-seek').onchange = e => { vSeek(+e.target.value); seeking = false; drawCtl(); };
  setInterval(() => { if (!$('#vctl').hidden) drawCtl(); }, 250);
  seg('#che', che, v => { che = v; store.set('tin:che', v); layoutVideo('xem'); });

  /* ---------- 1. Câu hỏi lấy ý ---------- */
  B.gist.forEach(g => {
    const f = document.createElement('fieldset'); f.className = 'q';
    f.innerHTML = '<legend>' + esc(g.q) + '</legend>' + g.a.map(a => '<button type="button">' + esc(a) + '</button>').join('') + '<p hidden></p>';
    const bs = [...f.querySelectorAll('button')];
    bs.forEach((b, i) => { b.onclick = () => {
      b.classList.add(i === g.ok ? 'hi' : 'lo');
      const p = f.querySelector('p'); p.hidden = false;
      p.textContent = i === g.ok ? 'Đúng. ' + g.why : 'Chưa đúng. Xem lại rồi chọn tiếp nhé.';
    }; });
    $('#gist').append(f);
  });

  /* ---------- 2. Chép chính tả ---------- */
  const CON = { "i'm": 'i am', "it's": 'it is', "they're": 'they are', "we're": 'we are', "you're": 'you are', "that's": 'that is', "there's": 'there is', "he's": 'he is', "she's": 'she is', "what's": 'what is',
    "can't": 'cannot', "don't": 'do not', "doesn't": 'does not', "didn't": 'did not', "isn't": 'is not', "aren't": 'are not', "wasn't": 'was not', "weren't": 'were not', "won't": 'will not', "wouldn't": 'would not', "couldn't": 'could not', "shouldn't": 'should not', "haven't": 'have not', "hasn't": 'has not',
    "i've": 'i have', "we've": 'we have', "they've": 'they have', "i'll": 'i will', "we'll": 'we will', "they'll": 'they will', "you'll": 'you will' };
  Object.keys(CON).forEach(k => { const b = k.replace("'", ''); if (!/^(were|well|ill|hes|shes|wont)$/.test(b)) CON[b] = CON[k]; });
  const NUM = { '1st': 'first', '2nd': 'second', '3rd': 'third' };
  'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ').forEach((w, i) => { NUM[w] = String(i); });
  'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ').forEach((w, i) => { NUM[w] = String((i + 2) * 10); });
  // 25 -> 20 5, 500 -> 5 hundred, 2,000 -> 2 thousand: gõ số hay gõ chữ đều khớp. Năm (2014) giữ nguyên.
  const num = t => {
    if (!/^\d+$/.test(t)) return t;
    const n = +t;
    if (n < 20) return String(n);
    if (n < 100) return n % 10 ? (n - n % 10) + ' ' + n % 10 : String(n);
    if (n % 1000 === 0 && n < 1e6) return num(String(n / 1000)) + ' thousand';
    if (n % 100 === 0 && n < 1000) return n / 100 + ' hundred';
    return String(n);
  };
  const toks = s => s.toLowerCase().replace(/[’‘`´]/g, "'").normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd')
    .replace(/(\d),(?=\d{3})/g, '$1').replace(/%/g, ' percent ').replace(/\b([a-z])\.(?=[a-z]\b)/g, '$1')
    .replace(/\bcan not\b/g, 'cannot').replace(/\bflavour\b/g, 'flavor').split(/[^a-z0-9']+/).map(t => t.replace(/^'+|'+$/g, '')).filter(Boolean)
    .flatMap(t => num(CON[t] || NUM[t] || t).split(' '));
  const lev = (a, b) => {
    let p = Array.from({ length: b.length + 1 }, (_, j) => j);
    for (let i = 1; i <= a.length; i++) { const q = [i]; for (let j = 1; j <= b.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = q; }
    return p[b.length];
  };
  const near = (r, h) => r.length >= 4 && lev(r, h) <= (r.length >= 7 ? 2 : 1);
  // Chấm cả câu. Tên riêng không tính điểm, gõ hay bỏ đều được.
  const grade = (words, typed) => {
    const ref = words.flatMap((w, wi) => w.name ? toks(w.w).map(k => ({ k, name: true, wi })) : toks(w.w).map(k => ({ k, wi })));
    const hyp = toks(typed), n = ref.length, m = hyp.length;
    const sub = (r, h) => r.k === h ? 0 : near(r.k, h) ? 0.6 : 1.1;
    const del = r => r.name ? 0 : 1;
    const D = Array.from({ length: n + 1 }, () => Array(m + 1).fill(0));
    for (let i = 1; i <= n; i++) D[i][0] = D[i - 1][0] + del(ref[i - 1]);
    for (let j = 1; j <= m; j++) D[0][j] = j;
    const subc = (i, j) => ref[i - 1].name ? (sub(ref[i - 1], hyp[j - 1]) ? 0.5 : 0) : sub(ref[i - 1], hyp[j - 1]);
    for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) D[i][j] = Math.min(D[i - 1][j - 1] + subc(i, j), D[i - 1][j] + del(ref[i - 1]), D[i][j - 1] + 1);
    const out = []; let i = n, j = m; const eq = (x, y) => Math.abs(x - y) < 1e-9;
    while (i || j) {
      if (i && j && eq(D[i][j], D[i - 1][j - 1] + subc(i, j))) { const r = ref[i - 1], h = hyp[j - 1]; out.push({ c: r.name ? 'name' : r.k === h ? 'hi' : near(r.k, h) ? 'mid' : 'lo', wi: r.wi, h }); i--; j--; }
      else if (i && eq(D[i][j], D[i - 1][j] + del(ref[i - 1]))) { out.push({ c: ref[i - 1].name ? 'name' : 'miss', wi: ref[i - 1].wi }); i--; }
      else { out.push({ c: 'extra', h: hyp[j - 1] }); j--; }
    }
    out.reverse();
    const total = ref.filter(r => !r.name).length, pts = out.reduce((s, o) => s + ({ hi: 1, mid: .5, extra: -.5 }[o.c] || 0), 0);
    // Gộp các mảnh của cùng một từ (I'm = I am)
    const rank = { name: 0, hi: 1, mid: 2, lo: 3, miss: 4 }, merged = [];
    out.forEach(o => { const l = merged[merged.length - 1]; if (l && o.wi != null && l.wi === o.wi) { if (rank[o.c] > rank[l.c]) l.c = o.c; l.h = [l.h, o.h].filter(Boolean).join(' '); } else merged.push({ ...o }); });
    return { score: Math.max(0, Math.round(100 * pts / total)), out: merged };
  };
  const gradeGaps = (words, vals) => {
    let k = 0, pts = 0, n = 0;
    const out = words.map((w, wi) => {
      if (!w.gap) return { c: 'name', wi };
      const h = (vals[k++] || '').trim(), r = toks(w.w).join(' '), t = toks(h).join(' '); n++;
      const c = r === t ? 'hi' : !t ? 'miss' : near(r, t) ? 'mid' : 'lo'; pts += c === 'hi' ? 1 : c === 'mid' ? .5 : 0;
      return { c, wi, h };
    });
    return { score: Math.round(100 * pts / n), out };
  };
  const band = v => v >= 90 ? 'hi' : v >= 60 ? 'mid' : 'lo';

  let level = store.get('tin:level', 'a2');
  let data = store.get(B.id + ':data', { a2: {}, b1: {} });
  let cur = store.get(B.id + ':cur', 0), plays = 0, checked = null;
  const save = () => { store.set(B.id + ':data', data); store.set(B.id + ':cur', cur); };
  const values = () => level === 'b1' ? $('#answer textarea').value : $$('#answer input').map(i => i.value);
  const sig = () => JSON.stringify(values());

  const renderDots = () => {
    $('#dots').innerHTML = B.parts.map(([a, b], p) => (p ? '<span class="gap"></span>' : '') + S.slice(a, b + 1).map((_, k) => {
      const i = a + k, r = data[level][i];
      return '<button type="button" data-i="' + i + '" class="' + (r ? band(r.first) : '') + '" aria-current="' + (i === cur) + '" aria-label="Câu ' + (i + 1) + (r ? ', lần đầu ' + r.first + '%' : '') + '">' + (i + 1) + '</button>';
    }).join('')).join('');
    $$('#dots button').forEach(b => { b.onclick = () => goto(+b.dataset.i); });
  };
  const renderPlays = () => { $('#plays').textContent = plays ? 'Đã nghe ' + plays + ' lần' : ''; };
  const hear = (a, b, rate) => { plays++; renderPlays(); play(a, b, { rate }); };
  const renderQ = () => {
    const s = S[cur]; plays = 0; checked = null; renderPlays(); renderDots();
    $('#qno').textContent = 'Câu ' + (cur + 1) + '/' + N;
    $('#result').hidden = true; $('#hint-vi').hidden = true; $('#part-done').hidden = true; $('#ime').hidden = true;
    $('#chunks').innerHTML = s.t.length > 1 ? s.t.map((_, i) => '<button class="btn" type="button">Cụm ' + (i + 1) + '</button>').join('') : '';
    [...$('#chunks').children].forEach((b, i) => { b.onclick = () => hear(s.t[i][0], s.t[i][1], 1); });
    const names = s.words.filter(w => w.name).map(w => w.w.replace(/[.,;:?!“”"()]/g, '').replace(/’s$/, ''));
    $('#names').hidden = !names.length || level === 'a2';
    $('#names').innerHTML = 'Tên riêng, không chấm: <b lang="en">' + esc(names.join(' ')) + '</b>';
    if (level === 'b1') $('#answer').innerHTML = '<textarea lang="en" aria-label="Chép lại câu bạn nghe được" placeholder="Gõ câu bạn nghe được" autocapitalize="off" autocorrect="off" spellcheck="false"></textarea>';
    else $('#answer').innerHTML = '<p class="cloze" lang="en">' + s.words.map(w => {
      if (!w.gap) return esc(w.w);
      const [, head, core, tail] = w.w.match(/^([“"(‘$]*)(.*?)([.,;:?!”")]*)$/);
      return head + '<input type="text" style="width:' + (core.length + 3) + 'ch" aria-label="Từ còn thiếu" autocapitalize="off" autocorrect="off" spellcheck="false">' + tail;
    }).join(' ') + '</p>';
    const first = $('#answer textarea, #answer input'); if (first) first.focus({ preventScroll: true });
  };
  const goto = (i, auto) => { stop(); cur = i; save(); renderQ(); if (auto) hear(S[cur].a, S[cur].b, 1); };
  const check = force => {
    const v = values(), s = S[cur];
    if (!force && !(Array.isArray(v) ? v.join('') : v).trim()) { msg('Nghe rồi gõ thử vài từ trước đã. Sai cũng không sao.'); return; }
    msg('');
    const g = level === 'b1' ? grade(s.words, v) : gradeGaps(s.words, v);
    const old = data[level][cur];
    data[level][cur] = old ? { first: old.first, best: Math.max(old.best, g.score) } : { first: force ? 0 : g.score, best: force ? 0 : g.score };
    checked = sig(); save(); renderDots();
    $('#score').textContent = force ? 'Đáp án. Nghe lại vài lần và đọc theo nhé.' : g.score + '% · ' + (g.score === 100 ? 'Chính xác!' : g.score >= 80 ? 'Gần trọn vẹn, xem lại chỗ có màu.' : g.score >= 50 ? 'Khá rồi. Nghe lại đúng cụm bị sai.' : 'Câu này khó. Nghe từng cụm rồi thử lại.');
    $('#diff').innerHTML = g.out.map(o => {
      if (o.c === 'extra') return '<span class="lo"><s>' + esc(o.h) + '</s></span>';
      const w = esc(s.words[o.wi].w);
      return '<span class="' + o.c + '">' + ((o.c === 'lo' || o.c === 'mid') && o.h ? '<s>' + esc(o.h) + '</s>' : '') + w + '</span>';
    }).join(' ');
    $('#vi').textContent = s.vi; $('#why').innerHTML = '<b>' + esc(s.tag) + ':</b> ' + s.why;
    $('#result').hidden = false; $('#hint-vi').hidden = true;
    const p = B.parts.findIndex(x => x[1] === cur);
    $('#next').textContent = p >= 0 ? 'Xong phần ' + (p + 1) : 'Câu tiếp';
  };
  const next = () => {
    const p = B.parts.findIndex(x => x[1] === cur);
    if (p < 0) return goto(cur + 1, true);
    stop();
    const [a, b] = B.parts[p], rs = S.slice(a, b + 1).map((_, k) => data[level][a + k]).filter(Boolean);
    const avg = Math.round(rs.reduce((t, r) => t + r.first, 0) / rs.length), last = p === B.parts.length - 1, el = $('#part-done');
    el.hidden = false;
    el.innerHTML = '<h2>Xong phần ' + (p + 1) + ': ' + avg + '% ngay lần đầu</h2><p>Bạn đã làm ' + rs.length + '/' + (b - a + 1) + ' câu của phần này. ' + (last ? 'Giờ nói theo cả bài để nhớ lâu.' : 'Chừng này là đủ cho một buổi. Nên shadowing các câu vừa chép, phần còn lại để mai.') + '</p><div class="row"><button class="btn main" type="button" id="pd-s">Shadowing phần này</button>' + (last ? '' : '<button class="btn" type="button" id="pd-n">Làm tiếp phần ' + (p + 2) + '</button>') + '</div>';
    $('#pd-s').onclick = () => { sc = a; show('noi'); scrollTo(0, 0); };
    if (!last) $('#pd-n').onclick = () => goto(b + 1, true);
    el.scrollIntoView({ block: 'center' }); $('#pd-s').focus({ preventScroll: true });
  };
  const submit = () => { if (checked !== null && checked === sig()) next(); else check(false); };
  $('#form').onsubmit = e => { e.preventDefault(); submit(); };
  $('#answer').addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'TEXTAREA' && !e.isComposing) { e.preventDefault(); submit(); } });
  $('#answer').addEventListener('input', e => { $('#ime').hidden = !/[à-ỹđ]/i.test(e.target.value.normalize('NFC')); });
  document.addEventListener('keydown', e => { if (e.code === 'Backquote' && !e.metaKey && !e.ctrlKey && !$('#p-chep').hidden) { e.preventDefault(); hear(S[cur].a, S[cur].b, 1); } });
  $('#say').onclick = () => hear(S[cur].a, S[cur].b, 1);
  $('#slow').onclick = () => hear(S[cur].a, S[cur].b, 0.7);
  $('#hint').onclick = () => { $('#hint-vi').textContent = S[cur].vi; $('#hint-vi').hidden = false; };
  $('#reveal').onclick = () => check(true);
  $('#next').onclick = next;
  $('#shadow-this').onclick = () => { sc = cur; show('noi'); };
  seg('#level', level, v => { stop(); level = v; store.set('tin:level', v); renderQ(); });

  /* ---------- 3. Shadowing ---------- */
  let sc = cur, src = store.get('tin:src', 'vd'), rate = 1, takes = {}, okd = store.get(B.id + ':ok', {}); if (!B.yt && src === 'yt') src = 'vd';
  const model = () => play(S[sc].a, S[sc].b, { rate, src });
  const renderS = () => {
    const s = S[sc];
    $('#s-no').textContent = 'Câu ' + (sc + 1) + '/' + N; $('#s-vi').textContent = s.vi;
    $('#s-line').innerHTML = s.chunks.map(c => '<button type="button">' + c.map(w => w.st ? '<b>' + esc(w.w) + '</b>' : esc(w.w)).join(' ') + '</button>').join('<i>/</i>');
    $$('#s-line button').forEach((b, i) => { b.onclick = async () => { const p = play(s.t[i][0], s.t[i][1], { rate }); b.classList.add('play'); await p; b.classList.remove('play'); }; });
    $('#s-prev').disabled = !sc; $('#s-next').disabled = sc === N - 1;
    $('#s-mine').disabled = $('#s-ab').disabled = !takes[sc];
    $('#s-rec').textContent = takes[sc] ? '● Thu lại' : '● Thu âm';
    $('#s-ok').checked = !!okd[sc];
    $('#s-count').textContent = 'Đã nói trôi ' + Object.values(okd).filter(Boolean).length + '/' + N + ' câu.';
  };
  const moveS = d => { stop(); if (recorder) recorder.stop(); sc += d; renderS(); model(); };
  $('#s-prev').onclick = () => moveS(-1); $('#s-next').onclick = () => moveS(1);
  $('#s-play').onclick = model;
  $('#s-loop').onclick = async () => {
    const at = sc, gap = (S[at].b - S[at].a) / rate * 1300 + 600, btn = $('#s-loop');
    for (let k = 1; k <= 3; k++) {
      const p = model(), id = run;
      btn.textContent = 'Nghe… ' + k + '/3';
      if (!await p || id !== run) break;
      btn.textContent = 'Đến lượt bạn nói';
      await wait(gap);
      if (id !== run) break;
    }
    btn.textContent = 'Nghe và nhại 3 lần';
  };
  let recAt = 0;
  $('#s-rec').addEventListener('click', () => { if (!recorder) recAt = sc; });
  bindRec($('#s-rec'), url => { if (takes[recAt]) URL.revokeObjectURL(takes[recAt]); takes[recAt] = url; renderS(); });
  $('#s-mine').onclick = () => { stop(); playMine(takes[sc]); };
  $('#s-ab').onclick = async () => { const u = takes[sc], p = model(), id = run; if (await p && id === run) { await wait(300); if (id === run) playMine(u); } };
  $('#s-ok').onchange = e => { okd[sc] = e.target.checked; store.set(B.id + ':ok', okd); renderS(); };
  seg('#src', src, v => { stop(); src = v; store.set('tin:src', v); layoutVideo('noi'); });
  seg('#rate', '1', v => { stop(); rate = +v; });

  /* ---------- 4. Ôn cả bài ---------- */
  $('#full').innerHTML = S.map(s => '<li><button type="button"><span lang="en">' + esc(s.words.map(w => w.w).join(' ')) + '</span><small>' + esc(s.vi) + '</small></button></li>').join('');
  const lines = $$('#full button');
  const line = async i => { const p = play(S[i].a, S[i].b); lines[i].classList.add('play'); const r = await p; lines[i].classList.remove('play'); return r; };
  lines.forEach((b, i) => { b.onclick = () => line(i); });
  let all = false;
  $('#all').onclick = async () => {
    if (all) { all = false; stop(); return; }
    all = true; $('#all').textContent = '■ Dừng';
    for (let i = 0; i < N && all; i++) { const p = line(i), id = run; if (!await p) break; await wait(700); if (id !== run) break; }
    all = false; $('#all').textContent = '▶ Nghe cả bài';
  };
  $('#all-vi').onclick = e => { const on = $('#full').classList.toggle('showvi'); e.target.setAttribute('aria-pressed', on); e.target.textContent = on ? 'Ẩn nghĩa tiếng Việt' : 'Hiện nghĩa tiếng Việt'; };
  $('#vocab').innerHTML = B.vocab.map(v => '<li><button type="button" title="Nghe từ này trong câu ' + (v[3] + 1) + '"><b lang="en">' + esc(v[0]) + '</b> <span>' + esc(v[1]) + '</span><em>' + esc(v[2]) + '</em></button></li>').join('');
  $$('#vocab button').forEach((b, i) => { b.onclick = () => line(B.vocab[i][3]); });
  let retell = null;
  bindRec($('#r-rec'), url => { retell = url; $('#r-mine').disabled = false; });
  $('#r-mine').onclick = () => { stop(); playMine(retell); };

  const t0 = store.get(B.id + ':tab', 'xem'); show(tabs.includes(t0) ? t0 : 'xem');
})();
