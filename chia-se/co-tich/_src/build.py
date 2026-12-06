#!/usr/bin/env python3
"""Dựng các trang "Cổ tích chêm" (A1, có tranh) từ dữ liệu JSON.

Chạy:  python3 chia-se/co-tich/_src/build.py

Dữ liệu: _src/data/*.json — mỗi file là một mảng bài. Cú pháp gọn:
  [text|n]        từ chêm trong truyện, n = số thứ tự thẻ từ (IPA lấy từ thẻ)
  [text|n|ipa]    như trên nhưng tự ghi IPA (khi từ đã đổi dạng, ví dụ số nhiều)
  *...*           (trong ipa của thẻ) âm tiết nhấn, hiện màu cam
  **word**        chữ in đậm
  {ipa}           IPA trong mẹo: <span class="ipa">/ipa/</span>

Tranh: mỗi cảnh là {"bg": "land" | "sea", "items": [[tên, x, y, rộng, cao, tuỳ chọn], ...]}
  trong khung 240×150. tên = id hình trong template (bỏ tiền tố "a-"): tree, bird, gold, bag,
  sea, island, kid, kid2, brothers, hut, house, eat, fruit…  tuỳ chọn: "flip", "rot:-15", "flip rot:10".
"""
import html, json, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
TPL = (SRC / 'template.html').read_text(encoding='utf-8')
ART_SRC = (SRC / 'art.svg').read_text(encoding='utf-8')
# id → khối <symbol>/<mask>; build chỉ nhúng hình mà bài dùng (kèm hình con)
ART = {m.group(2): m.group(0) for m in re.finditer(r'<(symbol|mask) id="(a-[\w-]+)".*?</\1>', ART_SRC, re.S)}
SAY = '<svg aria-hidden="true"><use href="#i-say"/></svg>'
POS = {'n': 'danh từ', 'v': 'động từ', 'adj': 'tính từ', 'adv': 'trạng từ', 'prep': 'giới từ'}
ART_IDS = {k[2:] for k in ART}

def art_defs(html_text):
    need, todo = set(), re.findall(r'#(a-[\w-]+)', html_text)
    while todo:
        k = todo.pop()
        if k in need or k not in ART:
            continue
        need.add(k)
        todo += re.findall(r'#(a-[\w-]+)', ART[k])
    return '\n'.join('  ' + ART[k] for k in ART if k in need)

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

def plain(s):
    return re.sub(r'\*\*(.+?)\*\*', r'\1', s)

def ipa_card(ipa):
    return '/' + re.sub(r'\*(.+?)\*', r'<em>\1</em>', esc(ipa)) + '/'

def ipa_plain(ipa):
    return ipa.replace('*', '').replace('.', '')

def say_btn(text, label):
    return f'<button class="say tts" type="button" data-say="{esc(text)}" aria-label="{esc(label)}">{SAY}</button>'

# ---------- Tranh ----------
SKY = ('<rect width="240" height="150" fill="#E0F2FE"/>'
       '<circle cx="212" cy="26" r="13" fill="#FDE68A"/>'
       '<g fill="#fff" opacity=".9"><ellipse cx="44" cy="24" rx="16" ry="6"/><ellipse cx="56" cy="20" rx="10" ry="6"/>'
       '<ellipse cx="150" cy="16" rx="13" ry="5"/></g>')
BG = {
    'land': (SKY + '<ellipse cx="120" cy="158" rx="175" ry="38" fill="#BBF7D0"/>'
             '<ellipse cx="40" cy="140" rx="60" ry="14" fill="#A7F3D0"/>', ''),
    'sky': (SKY + '<g fill="#fff" opacity=".9"><ellipse cx="70" cy="120" rx="30" ry="9"/><ellipse cx="86" cy="114" rx="18" ry="9"/>'
            '<ellipse cx="196" cy="100" rx="26" ry="8"/><ellipse cx="18" cy="80" rx="20" ry="6"/></g>', ''),
    'night': ('<rect width="240" height="150" fill="#1E1B4B"/>'
              '<g fill="#FDE68A"><circle cx="24" cy="20" r="1.6"/><circle cx="70" cy="40" r="1.2"/><circle cx="120" cy="14" r="1.6"/>'
              '<circle cx="160" cy="46" r="1.2"/><circle cx="226" cy="64" r="1.4"/><circle cx="96" cy="70" r="1"/><circle cx="12" cy="74" r="1.2"/></g>'
              '<ellipse cx="120" cy="164" rx="175" ry="34" fill="#312E81"/>', ''),
    'river': (SKY + '<ellipse cx="120" cy="158" rx="175" ry="38" fill="#BBF7D0"/>'
              '<path d="M-4 150 C40 118 90 140 130 120 C170 102 210 116 244 104 V150 Z" fill="#60A5FA"/>'
              '<path d="M60 136 q6 -3 12 0 M150 120 q6 -3 12 0 M200 118 q5 -3 10 0" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>', ''),
    'sea': (SKY + '<path d="M0 108 Q20 98 40 108 T80 108 T120 108 T160 108 T200 108 T240 108 V150 H0 Z" fill="#60A5FA"/>',
            '<path d="M0 128 Q20 120 40 128 T80 128 T120 128 T160 128 T200 128 T240 128 V150 H0 Z" fill="#93C5FD" opacity=".92"/>'
            '<path d="M30 118 q6 -4 12 0 M120 120 q6 -4 12 0 M196 117 q6 -4 12 0" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/>'),
}

def use(item, errs, where):
    name, x, y, w, h = item[:5]
    opt = item[5] if len(item) > 5 else ''
    if name not in ART_IDS:
        errs.append(f'{where}: chưa có hình “{name}”')
    tf = []
    m = re.search(r'rot:(-?\d+(?:\.\d+)?)', opt)
    if m:
        tf.append(f'rotate({m.group(1)} {x + w / 2:g} {y + h / 2:g})')
    if 'flip' in opt:
        tf.append(f'translate({2 * x + w:g} 0) scale(-1 1)')
    u = f'<use href="#a-{name}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    return f'<g transform="{" ".join(tf)}">{u}</g>' if tf else u

def scene_svg(sc, errs, where, label):
    back, front = BG.get(sc.get('bg', 'land'), BG['land'])
    items = ''.join(use(it, errs, where) for it in sc['items'])
    return (f'<svg viewBox="0 0 240 150" role="img" aria-label="{esc(label)}">'
            f'{back}{items}{front}</svg>')

COVER_BG = {
    'land': '<rect width="120" height="120" fill="#E0F2FE"/><ellipse cx="60" cy="128" rx="80" ry="26" fill="#BBF7D0"/>',
    'sea': '<rect width="120" height="120" fill="#E0F2FE"/><path d="M0 92 Q15 84 30 92 T60 92 T90 92 T120 92 V120 H0 Z" fill="#60A5FA"/>',
    'night': '<rect width="120" height="120" fill="#1E1B4B"/><g fill="#FDE68A"><circle cx="20" cy="22" r="1.4"/><circle cx="96" cy="16" r="1.4"/><circle cx="104" cy="60" r="1.2"/></g><ellipse cx="60" cy="130" rx="80" ry="24" fill="#312E81"/>',
    'sky': '<rect width="120" height="120" fill="#E0F2FE"/><g fill="#fff"><ellipse cx="30" cy="100" rx="24" ry="8"/><ellipse cx="94" cy="96" rx="22" ry="7"/></g>',
}

def cover_svg(items, errs, where, label, bg='land'):
    inner = ''.join(use(it, errs, where) for it in items)
    return (f'<svg viewBox="0 0 120 120" role="img" aria-label="{esc(label)}">'
            f'{COVER_BG.get(bg, COVER_BG["land"])}'
            f'{inner}</svg>')

def icon(name, errs, where, cls='ic'):
    if name not in ART_IDS:
        errs.append(f'{where}: chưa có hình “{name}”')
    return f'<svg class="{cls}" viewBox="0 0 120 120" aria-hidden="true"><use href="#a-{name}"/></svg>'

# ---------- Nội dung ----------
def story_text(p, vocab, errs, no, used):
    def kw(m):
        text, n, ipa = m.group(1), int(m.group(2)), m.group(3)
        if not 1 <= n <= len(vocab):
            errs.append(f'bài {no}: [{text}|{n}] vượt số từ'); return esc(text)
        used.add(n)
        ipa = ipa if ipa else ipa_plain(vocab[n - 1]['ipa'])
        return (f'<ruby><span class="kw" lang="en" data-i="{n}">{esc(text)}<sup>{n}</sup></span>'
                f'<rt class="ipa">{esc(ipa)}</rt></ruby>')
    out = ''
    for part in re.split(r'(\[[^\]|]+\|\d+(?:\|[^\]]+)?\])', p):
        m = re.fullmatch(r'\[([^\]|]+)\|(\d+)(?:\|([^\]]+))?\]', part)
        out += kw(m) if m else esc(part)
    return out

def scenes_html(L, errs, no):
    used, out = set(), []
    for k, s in enumerate(L['story'], 1):
        pic = scene_svg(s['scene'], errs, f'bài {no} cảnh {k}', s.get('alt', f'Tranh cảnh {k}'))
        out.append(f'''        <div class="scene">
          <figure class="pic">{pic}</figure>
          <p>{story_text(s['text'], L['vocab'], errs, no, used)}</p>
        </div>''')
    missing = set(range(1, len(L['vocab']) + 1)) - used
    if missing:
        errs.append(f'bài {no}: từ {sorted(missing)} không có trong truyện')
    return '\n'.join(out)

def cards_html(L, errs, no):
    out = []
    for i, v in enumerate(L['vocab'], 1):
        w = v['w']
        pos = ' · '.join(POS.get(p.strip(), p.strip()) for p in v['pos'].split(','))
        out.append(f'''        <article class="card" id="v{i}">
          <span class="n">{i}</span>
          {icon(v['icon'], errs, f'bài {no} thẻ {w}')}
          <div class="cw"><span class="word" lang="en">{esc(w)}</span>{say_btn(w, 'Nghe: ' + w)}</div>
          <span class="l2"><span class="ipa">{ipa_card(v['ipa'])}</span><span class="pos">{esc(pos)}</span></span>
          <span class="mean">{inline(v['mean'])}</span>
          <p class="ex" lang="en">{inline(v['ex'])}{say_btn(plain(v['ex']), 'Nghe câu ví dụ')}</p>
          <p class="exvi">{inline(v['ex_vi'])}</p>
          <p class="hint">{inline(v['tip'])}</p>
        </article>''')
    return '\n'.join(out)

def retell_html(L):
    out = []
    for r in L['retell']:
        out.append(f'''          <li data-say="{esc(plain(r['en']))}">{say_btn(plain(r['en']), 'Nghe câu này')}<span class="en" lang="en">{inline(r['en'])}</span><span class="vi">{inline(r['vi'])}</span></li>''')
    return '\n'.join(out)

def picks_html(L, errs, no):
    out, words = [], {v['w'] for v in L['vocab']}
    for k, q in enumerate(L['quiz'], 1):
        if q['answer'] not in q['options']:
            errs.append(f'bài {no}: đố vui {k} thiếu đáp án trong lựa chọn')
        for o in q['options']:
            if o not in words:
                errs.append(f'bài {no}: đố vui {k}: “{o}” không phải từ của bài')
        opts = ''.join(f'<button type="button" lang="en"{" data-ok=\"1\"" if o == q["answer"] else ""}>{esc(o)}</button>' for o in q['options'])
        out.append(f'''          <div class="pick">{icon(q['icon'], errs, f'bài {no} đố vui {k}', 'pi')}<div class="opts">{opts}</div></div>''')
    return '\n'.join(out)

def article(L, errs):
    no = f"{L['no']:02d}"
    vocab = L['vocab']
    if not 3 <= len(vocab) <= 10:
        errs.append(f'bài {no}: cần 3–10 từ, đang có {len(vocab)}')
    answers = ' · '.join(q['answer'] for q in L['quiz'])
    m = L['moral']
    return f'''  <article class="page">

    <header class="hero" data-no="{no}">
      <div class="hero-txt">
        <div>
          <p class="kicker">Cổ tích chêm · Bài {no}</p>
          <h1>{esc(L['title_vi'])}</h1>
          <p class="sub" lang="en">{esc(L['title_en'])}</p>
        </div>
        <ul class="meta">
          <li><span>Trình độ</span><b>A1</b></li>
          <li><span>Từ mới</span><b>{len(vocab)} từ</b></li>
          <li><span>Lứa tuổi</span><b>{esc(L.get('age', '6+'))}</b></li>
          <li><span>Thể loại</span><b>Cổ tích Việt Nam</b></li>
        </ul>
      </div>
      <figure class="cover">{cover_svg(L['cover'], errs, f'bài {no} bìa', L['title_vi'], L.get('cover_bg', 'land'))}</figure>
    </header>

    <ol class="steps" aria-label="Cách học">
      <li><b>Đọc truyện</b><span>Xem tranh, đoán nghĩa</span></li>
      <li><b>Nghe từ</b><span>Bấm từ, đọc to theo</span></li>
      <li><b>Thẻ từ</b><span>Hình, nghĩa, ví dụ</span></li>
      <li><b>Truyện tiếng Anh</b><span>Nghe, đọc theo</span></li>
      <li><b>Đố vui</b><span>Nhìn hình, chọn từ</span></li>
    </ol>

    <section class="reading">
      <h2 class="sec">Truyện <small>IPA in trên từ chêm<span class="screen-only tts"> · bấm vào từ để nghe</span></small></h2>
      <div class="scenes">
{scenes_html(L, errs, no)}
      </div>
    </section>

    <section class="vocab-cards">
      <h2 class="sec">Thẻ từ <small>{len(vocab)} từ · âm màu cam là trọng âm</small></h2>
      <div class="cards">
{cards_html(L, errs, no)}
      </div>
    </section>

    <section class="retell">
      <h2 class="sec">Truyện bằng tiếng Anh <small>câu đơn giản · đọc to theo từng câu</small></h2>
      <ol>
{retell_html(L)}
      </ol>
    </section>

    <div class="duo2">
      <section class="quiz">
        <h2 class="sec">Đố vui <small>nhìn hình, chọn đúng từ</small></h2>
        <div class="picks">
{picks_html(L, errs, no)}
        </div>
        <p class="score" id="score" aria-live="polite"></p>
      </section>
      <section>
        <h2 class="sec">Bài học</h2>
        <div class="moral">
          <h3>Ý nghĩa câu chuyện</h3>
          <p>{inline(m['vi'])}</p>
          <p class="en" lang="en">{inline(m['en'])} {say_btn(plain(m['en']), 'Nghe câu này')}</p>
        </div>
        <p class="parents"><b>Gợi ý cho phụ huynh:</b> {inline(L.get('parents', 'Đọc truyện tiếng Việt cho bé nghe trước, dừng ở mỗi từ tiếng Anh để bé đọc to theo. Sau đó cho bé chỉ vào tranh và nói từ tiếng Anh.'))}</p>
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
      <div class="key" aria-hidden="true">Đáp án đố vui: {esc(answers)}</div>
      <div class="brand">Cổ tích chêm · {no}</div>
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
    for L in lessons:
        L['file'] = f"bai-{L['no']:02d}-{slugify(L['title_vi'])}.html"
    for i, L in enumerate(lessons):
        body = article(L, errs)
        page = (TPL.replace('{{NO}}', f"{L['no']:02d}")
                   .replace('{{TITLE}}', esc(L['title_vi']))
                   .replace('{{PREV}}', nav(lessons[i - 1] if i else None, 'Bài trước', ARROW_L))
                   .replace('{{NEXT}}', nav(lessons[i + 1] if i + 1 < len(lessons) else None, 'Bài sau', ARROW_R))
                   .replace('{{ARTICLE}}', body)
                   .replace('{{ART}}', art_defs(body)))
        (OUT / L['file']).write_text(page, encoding='utf-8')
    keep = {L['file'] for L in lessons}
    for f in OUT.glob('bai-*.html'):
        if f.name not in keep:
            f.unlink()
    build_index(lessons, errs)
    for e in errs:
        print('CẢNH BÁO:', e)
    print(f'Đã dựng {len(lessons)} bài, {sum(len(L["vocab"]) for L in lessons)} từ.')
    return 1 if errs else 0

def build_index(lessons, errs):
    tpl = (SRC / 'index-template.html').read_text(encoding='utf-8')
    cards = []
    for L in lessons:
        no = f"{L['no']:02d}"
        words = ', '.join(v['w'] for v in L['vocab'])
        cov = cover_svg(L['cover'], errs, f'bài {no} bìa', L['title_vi'], L.get('cover_bg', 'land'))
        cards.append(f'''      <a class="story" href="{L['file']}">
        <span class="cov">{cov}</span>
        <span class="txt"><span class="no">Bài {no}</span><span class="vi-t">{esc(L['title_vi'])}</span><span class="en" lang="en">{esc(L['title_en'])}</span><span class="w" lang="en">{esc(words)}</span></span>
      </a>''')
    body = '\n'.join(cards)
    n_words = len({v['w'].lower() for L in lessons for v in L['vocab']})
    out = (tpl.replace('{{COUNT}}', str(len(lessons)))
              .replace('{{WORDS}}', str(n_words))
              .replace('{{CARDS}}', body)
              .replace('{{ART}}', art_defs(body)))
    (OUT / 'index.html').write_text(out, encoding='utf-8')

if __name__ == '__main__':
    sys.exit(main())
