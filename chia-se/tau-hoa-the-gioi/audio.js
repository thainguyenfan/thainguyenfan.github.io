/* Âm thanh tổng hợp bằng WebAudio (xình xịch, còi, nhạc theo vùng) và giọng đọc của trình duyệt */
(() => {
'use strict';
const SC = { penta: [0, 2, 4, 7, 9], pelog: [0, 1, 3, 7, 8], major: [0, 2, 4, 5, 7, 9, 11], waltz: [0, 2, 4, 5, 7, 9, 11], insen: [0, 1, 5, 7, 10], raga: [0, 1, 4, 5, 7, 8, 11], hijaz: [0, 1, 4, 5, 7, 8, 10], minor: [0, 2, 3, 5, 7, 8, 10], phryg: [0, 1, 4, 5, 7, 8, 10] };
let ac, out, mus, noise, next = 0, step = 0, chugNext = 0, song = null, duck = 1;
const A = TAU.audio = { mute: false, music: true };
A.start = () => { if (ac) { ac.resume(); return; } const C = window.AudioContext || window.webkitAudioContext; if (!C) return; ac = new C(); const cp = ac.createDynamicsCompressor(); cp.connect(ac.destination); out = ac.createGain(); out.gain.value = A.mute ? 0 : .8; out.connect(cp); mus = ac.createGain(); mus.gain.value = .5; mus.connect(out);
  noise = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; };
A.setMute = m => { A.mute = m; if (ac) out.gain.setTargetAtTime(m ? 0 : .8, ac.currentTime, .03); if (m && window.speechSynthesis) speechSynthesis.cancel(); };
A.pause = p => { if (ac) p ? ac.suspend() : ac.resume(); };
const tone = (f, t, d, v, type = 'triangle', to = out, bend) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (bend) o.frequency.exponentialRampToValueAtTime(bend, t + d); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .008); g.gain.exponentialRampToValueAtTime(.0005, t + d); o.connect(g).connect(to); o.start(t); o.stop(t + d + .02); };
const puff = (t, d, v, f, q = 1) => { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = noise; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = q; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0005, t + d); s.connect(b).connect(g).connect(out); s.start(t, Math.random() * .5, d + .05); };
const on = f => (...a) => { if (ac && !A.mute && ac.state === 'running') f(...a); };
A.star = on(n => { const t = ac.currentTime, f = 660 * Math.pow(2, SC.penta[n % 5] / 12 + Math.floor(n % 10 / 5)); tone(f, t, .25, .14); tone(f * 2, t, .15, .05, 'sine'); });
A.letter = on(n => { const t = ac.currentTime, f = 440 * Math.pow(2, SC.major[n % 7] / 12 + Math.floor(n / 7)); tone(f, t, .4, .2); tone(f * 1.5, t + .06, .35, .11); });
A.win = on(() => { const t = ac.currentTime; [0, 4, 7, 12, 16, 19].forEach((n, i) => tone(523 * Math.pow(2, n / 12), t + i * .09, .5, .16)); });
A.bad = on(() => { const t = ac.currentTime; tone(260, t, .35, .2, 'sawtooth', out, 110); puff(t, .3, .3, 300); });
A.jump = on(() => tone(240, ac.currentTime, .4, .2, 'sine', out, 720));
A.stamp = on(() => { const t = ac.currentTime; puff(t, .16, .9, 170); tone(110, t, .16, .35, 'sine', out, 60); });
A.horn = on(() => { const t = ac.currentTime; for (const [t0, d] of [[0, .22], [.3, .75]]) for (const f of [370, 466, 554, 740]) { const o = ac.createOscillator(), g = ac.createGain(), l = ac.createBiquadFilter(); o.type = 'sawtooth'; o.frequency.setValueAtTime(f * .96, t + t0); o.frequency.linearRampToValueAtTime(f, t + t0 + .08); l.type = 'lowpass'; l.frequency.value = 1700; g.gain.setValueAtTime(0, t + t0); g.gain.linearRampToValueAtTime(.075, t + t0 + .05); g.gain.setValueAtTime(.075, t + t0 + d - .1); g.gain.linearRampToValueAtTime(0, t + t0 + d); o.connect(l).connect(g).connect(out); o.start(t + t0); o.stop(t + t0 + d + .05); } });
A.setSong = (P, i) => { const r = TAU.rng(i * 77 + 5), sc = SC[P.scale] || SC.penta, n = P.scale === 'waltz' ? 6 : 8, mk = () => { let k = 3 + Math.floor(r() * 4); return Array.from({ length: n * 2 }, (_, q) => { if (r() < (q % 2 ? .5 : .2)) return null; k = Math.max(0, Math.min(sc.length * 2, k + Math.floor(r() * 5) - 2)); return k; }); }; const a = mk(), b = mk(); song = { sc, n, seq: [...a, ...a, ...b, ...a], root: 196 * Math.pow(2, Math.floor(r() * 7) / 12), bass: [0, 0, 3, 4 % sc.length].map(x => x % sc.length) }; step = 0; };
const hz = k => song.root * Math.pow(2, song.sc[k % song.sc.length] / 12 + Math.floor(k / song.sc.length));
// Gọi mỗi khung hình: speed để tính nhịp xình xịch
A.tick = (speed, air) => { if (!ac || ac.state !== 'running') return; const t = ac.currentTime; const sp = !!(window.speechSynthesis && speechSynthesis.speaking); mus.gain.setTargetAtTime(A.music ? (sp ? .12 : .5) : 0, t, .15);
  if (speed > .8 && !air && t >= chugNext) { const v = Math.min(1, speed / 26); puff(t, .13, .13 + v * .1, 210 + (step % 2) * 90, .8); puff(t + .01, .07, .05, 1900, .7); chugNext = t + Math.max(.09, 3.4 / speed); }
  if (!song) return; if (next < t) next = t + .05; while (next < t + .15) { const k = song.seq[step % song.seq.length]; if (k !== null) { tone(hz(k) * 2, next, .55, .12, 'triangle', mus); tone(hz(k) * 4, next, .2, .025, 'sine', mus); } const bar = Math.floor(step / song.n) % 4; if (step % song.n === 0) tone(hz(song.bass[bar]) / 2, next, .9, .22, 'sine', mus); else if (step % 2 === 0) tone(hz(song.bass[bar] + 2), next, .22, .045, 'triangle', mus); next += .235; step++; } };

// ---------- Giọng đọc ----------
const syn = window.speechSynthesis; let voices = []; const load = () => { voices = syn ? syn.getVoices() : []; if (A.onvoices) A.onvoices(); }; if (syn) { load(); syn.addEventListener && syn.addEventListener('voiceschanged', load); }
const bad = /albert|bad news|bahh|bells|boing|bubbles|cellos|good news|jester|organ|superstar|trinoids|whisper|wobble|zarvox|fred|junior|kathy|ralph|eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley/i;
A.voice = lang => { if (!lang) return null; const norm = v => v.lang.replace('_', '-').toLowerCase(), L = lang.toLowerCase(), all = voices.filter(v => norm(v).split('-')[0] === L.split('-')[0]); const sc = v => (norm(v) === L ? 4 : 0) + (/google|natural|premium|enhanced|siri/i.test(v.name) ? 2 : 0) - (bad.test(v.name) ? 5 : 0); return all.sort((a, b) => sc(b) - sc(a))[0] || null; };
A.say = (list, force) => { if (!syn || (A.mute && !force)) return; syn.cancel(); for (const [text, lang, rate] of list) { const v = A.voice(lang); if (!v) continue; const u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = rate || .88; syn.speak(u); } };
A.hush = () => syn && syn.cancel();
})();
