#!/usr/bin/env python3
"""Dựng các trang "Truyện chêm" từ dữ liệu JSON.

Chạy:  python3 chia-se/truyen-chem/_src/build.py

Dữ liệu: _src/data/*.json — mỗi file là một mảng bài. Cú pháp gọn trong các trường văn bản:
  [text|n]        từ chêm trong truyện, n = số thứ tự trong bảng từ (IPA lấy từ bảng)
  [text|n|ipa]    như trên nhưng tự ghi IPA (khi từ trong truyện đã chia dạng khác)
  *...*           (trong ipa của bảng) âm tiết nhấn, hiện màu cam
  **word**        chữ tiếng Anh in đậm
  {ipa}           IPA trong phần nghĩa/mẹo: <span class="ipa">/ipa/</span>
  ((text))        chú thích nhỏ trong mục trọng âm
  " -> " / " <-> " mũi tên trong mục trọng âm
  ___             chỗ trống trong câu điền từ
"""
import html, json, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
TPL = (SRC / 'template.html').read_text(encoding='utf-8')
SAY = '<svg aria-hidden="true"><use href="#i-say"/></svg>'

def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def esc(s):
    return html.escape(s, quote=True)

def inline(s):
    """**en** -> <b lang=en>, {ipa} -> span.ipa. Văn bản không chứa HTML thô."""
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b lang="en">\1</b>', s)
    s = re.sub(r'\{(.+?)\}', r'<span class="ipa">/\1/</span>', s)
    return s

def ipa_table(ipa):
    return '/' + re.sub(r'\*(.+?)\*', r'<em>\1</em>', esc(ipa)) + '/'

def ipa_plain(ipa):
    return ipa.replace('*', '').replace('.', '')

def plain(s):
    return re.sub(r'\*\*(.+?)\*\*', r'\1', s)

def say_btn(text, label):
    return f'<button class="say tts" type="button" data-say="{esc(text)}" aria-label="{esc(label)}">{SAY}</button>'

def story_html(paras, vocab, errs, no):
    used = set()
    def kw(m):
        text, n, ipa = m.group(1), int(m.group(2)), m.group(3)
        if not 1 <= n <= len(vocab):
            errs.append(f'bài {no}: [{text}|{n}] vượt số từ'); return text
        used.add(n)
        ipa = ipa if ipa else ipa_plain(vocab[n - 1]['ipa'])
        return (f'<ruby><span class="kw" lang="en" data-i="{n}">{esc(text)}<sup>{n}</sup></span>'
                f'<rt class="ipa">{esc(ipa)}</rt></ruby>')
    out = []
    for p in paras:
        parts = re.split(r'(\[[^\]|]+\|\d+(?:\|[^\]]+)?\])', p)
        buf = ''
        for part in parts:
            m = re.fullmatch(r'\[([^\]|]+)\|(\d+)(?:\|([^\]]+))?\]', part)
            buf += kw(m) if m else esc(part)
        out.append(f'        <p>{buf}</p>')
    missing = set(range(1, len(vocab) + 1)) - used
    if missing:
        errs.append(f'bài {no}: từ {sorted(missing)} không có trong truyện')
    return '\n'.join(out)

def vocab_rows(vocab):
    rows = []
    for i, v in enumerate(vocab, 1):
        w = v['w']
        toeic = '<span class="tag toeic">TOEIC</span>' if v.get('toeic') else ''
        ex = v['ex']
        ex_html = inline(ex)
        rows.append(f'''          <tr id="v{i}">
            <td class="n">{i}</td>
            <td class="w"><span class="word" lang="en">{esc(w)}</span>{say_btn(w, 'Nghe: ' + w)}<span class="l2"><span class="ipa">{ipa_table(v['ipa'])}</span><span class="pos">{esc(v['pos'])}</span></span>{toeic}</td>
            <td class="m"><span class="mean">{inline(v['mean'])}</span><span class="syn" lang="en">{inline(v['syn'])}</span><span class="ex" lang="en">{ex_html}{say_btn(plain(ex), 'Nghe câu ví dụ')}</span></td>
            <td class="h"><div><span class="tag hook">Nhớ</span>{inline(v['hook'])}</div><div><span class="tag trap">Bẫy</span>{inline(v['trap'])}</div></td>
          </tr>''')
    return '\n'.join(rows)

def stress_line(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\(\((.+?)\)\)', r'<small lang="vi">(\1)</small>', s)
    s = s.replace(' &lt;-&gt; ', '<i>↔</i>').replace(' -&gt; ', '<i>→</i>')
    return f'          <li>{s}</li>'

def rule_line(s):
    return f'        <p class="rule">{inline(s)}</p>'

def quiz_html(quiz, errs, no):
    items = []
    for k, (sent, ans) in enumerate(quiz['items'], 1):
        if sent.count('___') != 1:
            errs.append(f'bài {no}: câu điền {k} cần đúng một ___')
        full = sent.replace('___', ans)
        body = esc(sent).replace('___', f'<span class="gap" data-a="{esc(ans)}"></span>')
        items.append(f'          <li>{say_btn(full, f"Nghe câu {k}")}{body}</li>')
    return '\n'.join(items)

def article(L, errs):
    no = f"{L['no']:02d}"
    vocab = L['vocab']
    if not 3 <= len(vocab) <= 10:
        errs.append(f'bài {no}: cần 3–10 từ, đang có {len(vocab)}')
    toeic_n = sum(1 for v in vocab if v.get('toeic'))
    answers = ' · '.join(a for _, a in L['quiz']['items'])
    bank = ' · '.join(L['quiz']['bank'])
    return f'''  <article class="page">

    <header class="hero" data-no="{no}">
      <div>
        <p class="kicker">Truyện chêm · Bài {no}</p>
        <h1>{esc(L['title_vi'])}</h1>
        <p class="sub" lang="en">{esc(L['title_en'])}</p>
      </div>
      <ul class="meta">
        <li><span>Trình độ</span><b>{esc(L.get('level', 'B1–B2'))}</b></li>
        <li><span>Mục tiêu</span><b>TOEIC 650+</b></li>
        <li><span>Từ mới</span><b>{len(vocab)} từ</b></li>
        <li><span>Chủ đề</span><b>{esc(L['topic'])}</b></li>
      </ul>
    </header>

    <ol class="steps" aria-label="Cách học">
      <li><b>Đọc truyện</b><span>Đoán nghĩa qua ngữ cảnh</span></li>
      <li><b>Nghe từ</b><span>Bấm từ, đọc theo IPA</span></li>
      <li><b>Học bảng từ</b><span>Nghĩa, ví dụ, mẹo nhớ</span></li>
      <li><b>Che nghĩa</b><span>Tự nhớ lại từng từ</span></li>
      <li><b>Điền từ</b><span>Dạng câu TOEIC Part 5</span></li>
    </ol>

    <section class="reading">
      <h2 class="sec">Truyện <small>IPA giọng Mỹ in trên từ chêm<span class="screen-only tts"> · bấm vào từ để nghe</span></small></h2>
      <div class="passage" id="passage">
{story_html(L['story'], vocab, errs, no)}
      </div>
    </section>

    <section class="vocab">
      <h2 class="sec">Từ vựng <small>{len(vocab)} từ{f" · {toeic_n} từ hay gặp trong TOEIC" if toeic_n else ""} · âm tiết màu cam là trọng âm</small></h2>
      <table>
        <colgroup><col class="c-n"><col class="c-w"><col class="c-m"><col class="c-h"></colgroup>
        <thead><tr><th>#</th><th>Từ · phát âm</th><th>Nghĩa · ≈ đồng nghĩa · ví dụ</th><th>Mẹo nhớ · bẫy</th></tr></thead>
        <tbody>
{vocab_rows(vocab)}
        </tbody>
      </table>
    </section>

    <div class="duo">
      <section class="stress">
        <h2 class="sec">Trọng âm “nhảy” <small>cùng họ từ, khác chỗ nhấn</small></h2>
        <ul lang="en">
{chr(10).join(stress_line(s) for s in L['stress'])}
        </ul>
{chr(10).join(rule_line(s) for s in L['rules'])}
      </section>

      <section class="dict">
        <h2 class="sec">Điền từ <small>chia đúng dạng · kiểu TOEIC Part 5</small></h2>
        <p class="bank" lang="en">Từ gợi ý: <b>{esc(bank)}</b></p>
        <ol lang="en">
{quiz_html(L['quiz'], errs, no)}
        </ol>
        <button class="reveal" id="reveal" type="button">Hiện đáp án</button>
      </section>
    </div>

    <footer class="foot">
      <div class="review"><b>Ôn lại vào ngày</b>
        <label><input type="checkbox" value="d1" aria-label="Ngày 1"> 1</label>
        <label><input type="checkbox" value="d3" aria-label="Ngày 3"> 3</label>
        <label><input type="checkbox" value="d7" aria-label="Ngày 7"> 7</label>
        <label><input type="checkbox" value="d14" aria-label="Ngày 14"> 14</label>
        <label><input type="checkbox" value="d30" aria-label="Ngày 30"> 30</label>
      </div>
      <div class="key" aria-hidden="true">Đáp án: {esc(answers)}</div>
      <div class="brand">Truyện chêm · {no}</div>
    </footer>

  </article>
'''

ARROW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def nav(L, label, arrow):
    if not L:
        return f'    <span class="theme-btn nav-btn" aria-disabled="true">{arrow}</span>\n'
    t = f"{label}: Bài {L['no']:02d} · {L['title_vi']}"
    return f'    <a class="theme-btn nav-btn" href="{L["file"]}" aria-label="{esc(t)}" title="{esc(t)}">{arrow}</a>\n'

def main():
    lessons, errs = [], []
    for f in sorted((SRC / 'data').glob('*.json')):
        try:
            lessons += json.loads(f.read_text(encoding='utf-8'))
        except json.JSONDecodeError as e:
            sys.exit(f'{f.name}: JSON lỗi — {e}')
    lessons.sort(key=lambda L: L['no'])
    nos = [L['no'] for L in lessons]
    if len(set(nos)) != len(nos):
        errs.append('trùng số bài: ' + str(sorted({n for n in nos if nos.count(n) > 1})))
    seen = {}
    for L in lessons:
        L['file'] = f"bai-{L['no']:02d}-{slugify(L['title_vi'])}.html"
        for v in L['vocab']:
            k = v['w'].lower()
            if k in seen:
                errs.append(f"từ “{v['w']}” trùng: bài {seen[k]:02d} và {L['no']:02d}")
            seen[k] = L['no']
    for i, L in enumerate(lessons):
        page = (TPL.replace('{{NO}}', f"{L['no']:02d}")
                   .replace('{{TITLE}}', esc(L['title_vi']))
                   .replace('{{PREV}}', nav(lessons[i - 1] if i else None, 'Bài trước', ARROW_L))
                   .replace('{{NEXT}}', nav(lessons[i + 1] if i + 1 < len(lessons) else None, 'Bài sau', ARROW_R))
                   .replace('{{ARTICLE}}', article(L, errs)))
        (OUT / L['file']).write_text(page, encoding='utf-8')
    # Xoá trang cũ không còn trong dữ liệu (đổi tên bài)
    keep = {L['file'] for L in lessons}
    for f in OUT.glob('bai-*.html'):
        if f.name not in keep:
            f.unlink()
    build_index(lessons, len(seen))
    for e in errs:
        print('CẢNH BÁO:', e)
    print(f'Đã dựng {len(lessons)} bài, {len(seen)} từ.')
    return 1 if errs else 0

def build_index(lessons, n_words):
    tpl = (SRC / 'index-template.html').read_text(encoding='utf-8')
    rows = []
    for L in lessons:
        no = f"{L['no']:02d}"
        words = ', '.join(v['w'] for v in L['vocab'])
        rows.append(f'''        <tr>
          <td class="c-no">{no}</td>
          <td class="c-name"><a class="ttl" href="{L['file']}"><span class="vi-t">{esc(L['title_vi'])}</span><span class="en" lang="en">{esc(L['title_en'])}</span></a></td>
          <td class="c-w" lang="en">{esc(words)}</td>
        </tr>''')
    out = (tpl.replace('{{COUNT}}', str(len(lessons)))
              .replace('{{WORDS}}', str(n_words))
              .replace('{{ROWS}}', '\n'.join(rows)))
    (OUT / 'index.html').write_text(out, encoding='utf-8')

if __name__ == '__main__':
    sys.exit(main())
