#!/usr/bin/env python3
"""Dựng các trang "Idioms chêm" từ dữ liệu JSON.

Chạy:  python3 chia-se/idioms-chem/_src/build.py

Dữ liệu: _src/data/*.json — mỗi file là một mảng bài:
  {no, title_vi, title_en, topic, story:[đoạn], vocab:[thành ngữ], tips:[dòng], quiz:{bank, items:[[câu, đáp án]]}}
Mỗi thành ngữ: {w, ipa, mean, lit, vn, ex, hook, trap}
  w     thành ngữ dạng từ điển           mean  nghĩa bóng (tiếng Việt)
  lit   nghĩa đen, dịch từng chữ          vn    thành ngữ / cách nói tiếng Việt gần nhất
  ex    câu ví dụ tiếng Anh               hook  nguồn gốc / mẹo nhớ    trap  bẫy khi dùng
Cú pháp gọn trong các trường văn bản:
  [text|n]        thành ngữ chêm trong truyện, n = số thứ tự trong bảng (IPA lấy từ bảng)
  [text|n|ipa]    như trên nhưng tự ghi IPA (khi thành ngữ đã chia dạng khác)
  *...*           (trong ipa của bảng) âm tiết nhấn chính, hiện màu cam
  **word**        chữ tiếng Anh in đậm
  {ipa}           IPA trong phần nghĩa/mẹo: <span class="ipa">/ipa/</span>
  ___             chỗ trống trong câu điền
"""
import html, json, random, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
TPL = (SRC / 'template.html').read_text(encoding='utf-8')
SAY = '<svg aria-hidden="true"><use href="#i-say"/></svg>'
TOPICS = ['Công việc', 'Tiền bạc', 'Tình bạn & tình cảm', 'Cảm xúc', 'Thời gian & học tập', 'Đời sống']

def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def esc(s):
    return html.escape(s, quote=True)

def inline(s):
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
            errs.append(f'bài {no}: [{text}|{n}] vượt số thành ngữ'); return text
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
        errs.append(f'bài {no}: thành ngữ {sorted(missing)} không có trong truyện')
    return '\n'.join(out)

def vocab_rows(vocab):
    rows = []
    for i, v in enumerate(vocab, 1):
        w, ex = v['w'], v['ex']
        rows.append(f'''          <tr id="v{i}">
            <td class="n">{i}</td>
            <td class="w"><span class="word" lang="en">{esc(w)}</span>{say_btn(w, 'Nghe: ' + w)}<span class="l2"><span class="ipa">{ipa_table(v['ipa'])}</span></span><span class="lit">Nghĩa đen: {inline(v['lit'])}</span></td>
            <td class="m"><span class="mean">{inline(v['mean'])}</span><span class="syn"><span class="tag vn">Việt</span>{inline(v['vn'])}</span><span class="ex" lang="en">{inline(ex)}{say_btn(plain(ex), 'Nghe câu ví dụ')}</span></td>
            <td class="h"><div><span class="tag hook">Nhớ</span>{inline(v['hook'])}</div><div><span class="tag trap">Bẫy</span>{inline(v['trap'])}</div></td>
          </tr>''')
    return '\n'.join(rows)

def match_html(vocab, no):
    """Ghép thành ngữ Anh (1..n) với cách nói Việt (a..e) xáo trộn cố định theo số bài."""
    order = list(range(len(vocab)))
    rng = random.Random(no * 7919)
    while order == sorted(order):
        rng.shuffle(order)
    letters = 'abcdefghij'
    pos = {k: letters[j] for j, k in enumerate(order)}
    left = '\n'.join(f'          <li><span class="gap sm" data-a="{pos[i]}"></span><span lang="en">{esc(v["w"])}</span></li>'
                     for i, v in enumerate(vocab))
    right = '\n'.join(f'          <li><b>{letters[j]}</b>{inline(vocab[k]["vn"])}</li>' for j, k in enumerate(order))
    key = ' · '.join(f'{i + 1}-{pos[i]}' for i in range(len(vocab)))
    return left, right, key

def tip_line(s):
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
    if not 4 <= len(vocab) <= 6:
        errs.append(f'bài {no}: cần 4–6 thành ngữ, đang có {len(vocab)}')
    for v in vocab:
        for k in ('w', 'ipa', 'mean', 'lit', 'vn', 'ex', 'hook', 'trap'):
            if not v.get(k):
                errs.append(f'bài {no}: “{v.get("w", "?")}” thiếu trường {k}')
        if '**' not in v.get('ex', ''):
            errs.append(f'bài {no}: ví dụ của “{v.get("w")}” chưa in đậm thành ngữ')
    left, right, mkey = match_html(vocab, L['no'])
    answers = ' · '.join(a for _, a in L['quiz']['items'])
    bank = ' · '.join(L['quiz']['bank'])
    return f'''  <article class="page">

    <header class="hero" data-no="{no}">
      <div>
        <p class="kicker">Idioms chêm · Bài {no}</p>
        <h1>{esc(L['title_vi'])}</h1>
        <p class="sub" lang="en">{esc(L['title_en'])}</p>
      </div>
      <ul class="meta">
        <li><span>Trình độ</span><b>{esc(L.get('level', 'B1–B2'))}</b></li>
        <li><span>Thành ngữ</span><b>{len(vocab)} cụm</b></li>
        <li><span>Chủ đề</span><b>{esc(L['topic'])}</b></li>
        <li><span>Kèm</span><b>Thành ngữ Việt</b></li>
      </ul>
    </header>

    <ol class="steps" aria-label="Cách học">
      <li><b>Đọc truyện</b><span>Đoán nghĩa qua ngữ cảnh</span></li>
      <li><b>Nghe cụm</b><span>Bấm cụm, đọc theo IPA</span></li>
      <li><b>Nghĩa bóng</b><span>So với nghĩa đen</span></li>
      <li><b>Ghép cặp</b><span>Với thành ngữ Việt</span></li>
      <li><b>Điền cụm</b><span>Chia đúng dạng</span></li>
    </ol>

    <section class="reading">
      <h2 class="sec">Truyện <small>IPA giọng Mỹ in trên thành ngữ chêm<span class="screen-only tts"> · bấm vào cụm để nghe</span></small></h2>
      <div class="passage" id="passage">
{story_html(L['story'], vocab, errs, no)}
      </div>
    </section>

    <section class="vocab">
      <h2 class="sec">Thành ngữ <small>{len(vocab)} cụm · âm tiết màu cam là chỗ nhấn mạnh nhất cụm</small></h2>
      <table>
        <colgroup><col class="c-n"><col class="c-w"><col class="c-m"><col class="c-h"></colgroup>
        <thead><tr><th>#</th><th>Thành ngữ · nghĩa đen</th><th>Nghĩa bóng · tiếng Việt · ví dụ</th><th>Mẹo nhớ · bẫy</th></tr></thead>
        <tbody>
{vocab_rows(vocab)}
        </tbody>
      </table>
    </section>

    <div class="duo">
      <section class="match">
        <h2 class="sec">Ghép cặp <small>thành ngữ Anh ↔ cách nói Việt</small></h2>
        <div class="cols">
          <ol class="en-l">
{left}
          </ol>
          <ul class="vi-l">
{right}
          </ul>
        </div>
{chr(10).join(tip_line(s) for s in L['tips'])}
      </section>

      <section class="dict">
        <h2 class="sec">Điền cụm <small>chia đúng thì, đúng ngôi</small></h2>
        <p class="bank" lang="en">Gợi ý: <b>{esc(bank)}</b></p>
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
      <div class="key" aria-hidden="true">Ghép: {esc(mkey)} — Điền: {esc(answers)}</div>
      <div class="brand">Idioms chêm · {no}</div>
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
        if L['topic'] not in TOPICS:
            errs.append(f"bài {L['no']:02d}: chủ đề lạ “{L['topic']}”")
        L['file'] = f"bai-{L['no']:02d}-{slugify(L['title_vi'])}.html"
        for v in L['vocab']:
            k = v['w'].lower()
            if k in seen:
                errs.append(f"thành ngữ “{v['w']}” trùng: bài {seen[k]:02d} và {L['no']:02d}")
            seen[k] = L['no']
    for i, L in enumerate(lessons):
        page = (TPL.replace('{{NO}}', f"{L['no']:02d}")
                   .replace('{{TITLE}}', esc(L['title_vi']))
                   .replace('{{PREV}}', nav(lessons[i - 1] if i else None, 'Bài trước', ARROW_L))
                   .replace('{{NEXT}}', nav(lessons[i + 1] if i + 1 < len(lessons) else None, 'Bài sau', ARROW_R))
                   .replace('{{ARTICLE}}', article(L, errs)))
        (OUT / L['file']).write_text(page, encoding='utf-8')
    keep = {L['file'] for L in lessons}
    for f in OUT.glob('bai-*.html'):
        if f.name not in keep:
            f.unlink()
    build_index(lessons, len(seen))
    for e in errs:
        print('CẢNH BÁO:', e)
    print(f'Đã dựng {len(lessons)} bài, {len(seen)} thành ngữ.')
    return 1 if errs else 0

def build_index(lessons, n_words):
    tpl = (SRC / 'index-template.html').read_text(encoding='utf-8')
    rows, cur = [], None
    for L in lessons:
        if L['topic'] != cur:
            cur = L['topic']
            rows.append(f'        <tr class="grp"><th colspan="3" scope="rowgroup">{esc(cur)}</th></tr>')
        no = f"{L['no']:02d}"
        words = ' · '.join(v['w'] for v in L['vocab'])
        rows.append(f'''        <tr class="ls">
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
