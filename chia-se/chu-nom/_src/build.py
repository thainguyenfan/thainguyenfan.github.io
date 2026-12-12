"""Sinh các trang bài học chữ Nôm.

    python3 build.py        # ghi ../bai-XX-*.html, ../data/*.js, ../index.html

Nội dung nằm trong content*.py; nét chữ do compose.py ghép.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import compose  # noqa: E402
from content1 import LESSONS as L1  # noqa: E402
from content2 import LESSONS as L2  # noqa: E402
from content3 import LESSONS as L3  # noqa: E402

LESSONS = sorted(L1 + L2 + L3, key=lambda l: l['n'])
PARTS = ['Phần I · Nhập môn', 'Phần II · Từ vựng nền tảng', 'Phần III · Đời sống',
         'Phần IV · Hư từ và ngữ pháp', 'Phần V · Đọc văn bản Nôm', 'Phần VI · Truyện Kiều']
KIEU = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'kieu1871.json'), encoding='utf-8')).items()}
PUA = re.compile(r'[-\U000f0000-\U0010ffff]')
VER = '2'

LAYOUT = {'⿰': 'trái–phải', '⿱': 'trên–dưới', '⿲': 'trái–giữa–phải', '⿳': 'trên–giữa–dưới',
          '⿴': 'bao quanh', '⿵': 'bao trên', '⿶': 'bao dưới', '⿷': 'bao trái', '⿸': 'bao trên–trái',
          '⿹': 'bao trên–phải', '⿺': 'bao dưới–trái', '⿻': 'chồng lên nhau'}
ROLE_TXT = {'y': 'chỉ nghĩa', 'a': 'gợi âm', 'w': ''}
KIND = {'ya': 'Nghĩa + âm', 'ay': 'Âm + nghĩa', 'yy': 'Nghĩa + nghĩa', 'aa': 'Âm + âm'}

esc = html.escape


def ng(chars, extra=''):
    return f'<span class="ng" data-c="{esc(chars)}"{extra}></span>'


def slug_file(l):
    return f"bai-{l['n']:02d}-{l['slug']}.html"


def layout_of(ch):
    compose.load_data()
    if ch in compose.SPECS:
        ids = compose.IDS.get(ch, '')
    elif ch in compose.G:
        ids = (compose.D.get(ch) or {}).get('decomposition', '')
    else:
        ids = compose.IDS.get(ch, '')
    op = ids[:1] if ids else ''
    return LAYOUT.get(op, 'một khối')


def roles_of(c):
    parts = c.get('parts', [])
    if len(parts) >= 2:
        return ''.join(p[3] for p in parts)
    return ''


def kind_of(c):
    if c.get('kind'):
        return c['kind']
    r = roles_of(c)
    return KIND.get(r, 'Ghép chữ' if r else 'Mượn chữ Hán')


BAD_LINES = set()


def _drawable(nom):
    _, miss = compose.build(sorted(set(nom)))
    return not miss


def kieu_example(ch, skip_lines=()):
    """Một câu Truyện Kiều (bản 1871) có chữ này, ưu tiên câu sáu chữ."""
    best = None
    for n in sorted(KIEU):
        nom, qn = KIEU[n]
        if ch in nom and n not in skip_lines and not PUA.search(nom) and nom not in BAD_LINES:
            if best is None or (len(nom) == 6 and len(KIEU[best][0]) != 6):
                if not _drawable(nom):
                    BAD_LINES.add(nom)
                    continue
                best = n
                if len(nom) == 6:
                    break
    return best


def syllables(qn):
    return [w for w in re.split(r'[\s,.;:!?“”"()\-–]+', qn) if w]


# ---------------------------------------------------------------- khối HTML
def text_block(t, featured):
    rows = []
    for row in t['rows']:
        nom, qn = row[0], row[1]
        syl = syllables(qn)
        chars = list(nom)
        if len(syl) != len(chars):
            print('  ! lệch âm tiết:', nom, qn, file=sys.stderr)
            syl = (syl + [''] * len(chars))[:len(chars)]
        cells = []
        for ch, s in zip(chars, syl):
            if ch in featured:
                cells.append(f'<a class="syl" href="#c-{featured[ch]}">{ng(ch)}<span>{esc(s)}</span></a>')
            else:
                cells.append(f'<div class="syl{" muted" if t.get("mute") else ""}">{ng(ch)}<span>{esc(s)}</span></div>')
        num = f'<span class="lno">{row[2]}</span>' if len(row) > 2 and t.get('numbers') else ''
        rows.append(f'<div class="scroll__row">{num}{"".join(cells)}</div>')
    mean = f'<p class="scroll__mean">{t["mean"]}</p>' if t.get('mean') else ''
    src = f'<p class="scroll__src">{t["source"]}</p>' if t.get('source') else ''
    return f'<section class="scroll" aria-label="{esc(t.get("label", "Văn bản"))}">{"".join(rows)}{mean}{src}</section>'


def formula(c):
    parts = c.get('parts', [])
    if not parts:
        return ''
    out = []
    if len(parts) == 1:
        ch, hv, note, _ = parts[0]
        out.append(f'<div class="part w">{ng(ch)}<div><b>{esc(ch)} {esc(hv)}</b><small>{note}</small></div></div>')
        out.append('<span class="op">→</span>')
        out.append(f'<div class="part a">{ng(c["c"])}<div><b>{esc(c["r"])} (Nôm)</b><small>{c.get("nomnote", "dùng để ghi tiếng Việt")}</small></div></div>')
    else:
        for i, (ch, hv, note, role) in enumerate(parts):
            if i:
                out.append('<span class="op">+</span>')
            tail = f'<br>→ {ROLE_TXT[role]}' if ROLE_TXT.get(role) else ''
            out.append(f'<div class="part {role}">{ng(ch)}<div><b>{esc(ch)} {esc(hv)}</b><small>{note}{tail}</small></div></div>')
        out.append('<span class="op">=</span>')
        out.append(f'<span class="result ng" data-c="{esc(c["c"])}" data-roles="{roles_of(c)}"></span>')
    return '<div class="formula">' + ''.join(out) + '</div>'


def card(c, i, total, data, lesson_lines):
    ch = c['c']
    n = len(data[ch]['s'])
    cp = f'U+{ord(ch):04X}'
    kieu = ''
    if c.get('kieu', True):
        k = kieu_example(ch, lesson_lines)
        if k:
            nom, qn = KIEU[k]
            kieu = f'<li class="kieu">{ng(nom)}<div><b>{esc(qn)}</b><small>Truyện Kiều, câu {k} (bản 1871)</small></div></li>'
    exs = ''.join(f'<li>{ng(e[0])}<div><b>{esc(e[1])}</b><small>{e[2]}</small></div></li>' for e in c.get('ex', []))
    ex_block = f'<ul class="ex">{exs}{kieu}</ul>' if (exs or kieu) else ''
    note = f'<div class="note">{c["note"]}</div>' if c.get('note') else ''
    extra = ''.join(f'<p>{p}</p>' for p in ([c['about']] if isinstance(c.get('about'), str) else c.get('about', [])))
    tip = f'<p class="tip">{c["tip"]}</p>' if c.get('tip') else ''
    return f'''
  <section class="card char" id="c-{i}">
    <div class="char__head">
      <div><div class="char__no">Chữ {i} / {total}</div><div class="char__read">{esc(c["r"])}</div></div>
      <div class="char__meta"><span class="chip">{n} nét</span><span class="chip">{layout_of(ch)}</span><span class="chip">{cp}</span><span class="chip o">{esc(kind_of(c))}</span></div>
    </div>
    <div class="char__body">
      <div><div class="nw" data-c="{esc(ch)}"></div></div>
      <div>
        <h3 style="margin-top:0">Cấu tạo</h3>
        {formula(c)}
        {extra}
        <h3>Giải nghĩa</h3>
        <p>{c["mean"]}</p>
        {ex_block}
        {note}
        {tip}
      </div>
    </div>
    <h3>Từng nét</h3>
    <div class="nw-strip" data-c="{esc(ch)}"></div>
  </section>'''


def quiz_data(l):
    chars = l['chars']
    read = [[c['c'], c['r'], c.get('why', short_why(c))] for c in chars]
    sound = []
    for c in chars:
        p = c.get('parts', [])
        if len(p) == 2 and {p[0][3], p[1][3]} == {'y', 'a'}:
            a = p[0] if p[0][3] == 'a' else p[1]
            y = p[1] if a is p[0] else p[0]
            sound.append([c['c'], c['r'], [y[0], y[1]], [a[0], a[1]],
                          f'{a[0]} ({a[1]}) gợi âm, {y[0]} ({y[1]}) chỉ nghĩa.'])
    fill = []
    if l.get('text'):
        feat = [c['c'] for c in chars]
        for row in l['text']['rows']:
            nom, qn = row[0], row[1]
            syl = syllables(qn)
            if len(syl) != len(nom):
                continue
            for j, ch in enumerate(nom):
                if ch in feat and not any(f[1] == ch for f in fill):
                    fill.append([nom, ch, j, qn])
                    break
    order = l.get('order')
    return {'read': read, 'sound': sound[:6], 'fill': fill[:6], 'order': order,
            'extra': l.get('extra_readings', ['nước', 'trời', 'đất', 'người', 'nhà', 'đi'])}


def short_why(c):
    p = c.get('parts', [])
    if len(p) >= 2:
        return ', '.join(f'{x[0]} ({x[1]}) {ROLE_TXT[x[3]] or "là một bộ phận"}' for x in p) + '.'
    if len(p) == 1:
        return f'Mượn chữ Hán {p[0][0]} ({p[0][1]}), đọc là “{c["r"]}”.'
    return f'Chữ này đọc là “{c["r"]}”.'


def section(s):
    small = f'<small>{s["small"]}</small>' if s.get('small') else ''
    return f'<section class="card"><h2>{small}{s["h2"]}</h2>{s["html"]}</section>'


def page(l, prev, nxt):
    featured = {c['c']: i + 1 for i, c in enumerate(l['chars'])}
    lesson_lines = set()
    if l.get('text'):
        lesson_lines = {r[2] for r in l['text']['rows'] if len(r) > 2}
    # dữ liệu nét: gom mọi chữ trên trang
    body_parts = []
    hero = ng(l.get('hero', l['chars'][0]['c']), ' aria-hidden="true"')
    body_parts.append(f'''
  <header class="hero">
    <span class="bg-glyph">{hero}</span>
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">Chữ Nôm</a> · Bài {l["n"]}</span>
    <h1>{l["title"]}</h1>
    <p class="lead">{l["lead"]}</p>
  </header>''')
    if l.get('text'):
        body_parts.append(text_block(l['text'], featured))
    for s in l.get('sections', []):
        body_parts.append(section(s))
    nav = ''.join(f'<a href="#c-{i + 1}">{ng(c["c"])}<span>{esc(c["r"])}</span></a>' for i, c in enumerate(l['chars']))
    body_parts.append(f'<nav class="jump" aria-label="Các chữ trong bài">{nav}</nav>')
    total = len(l['chars'])
    # tạm thời dựng thẻ sau khi có dữ liệu nét
    html_pre = '\n'.join(body_parts)
    summary = section(l['summary']) if l.get('summary') else ''
    quiz = '''
  <section class="card" id="on-tap">
    <h2><small>Ôn tập</small>Tự kiểm tra</h2>
    <div id="quiz"></div>
    <p class="score" id="score" aria-live="polite"></p>
  </section>'''
    prev_a = f'<a href="{slug_file(prev)}">← Bài {prev["n"]} · {prev["title"]}</a>' if prev else '<a href="./">← Mục lục chữ Nôm</a>'
    next_a = f'<a href="{slug_file(nxt)}">Bài {nxt["n"]} · {nxt["title"]} →</a>' if nxt else '<a href="./">Mục lục chữ Nôm →</a>'
    qd = quiz_data(l)
    # gom chữ
    need = set()
    for m in re.finditer(r'data-c="([^"]+)"', html_pre + summary):
        need.update(html.unescape(m.group(1)))
    for c in l['chars']:
        need.add(c['c'])
        for p in c.get('parts', []):
            need.update(p[0])
        for e in c.get('ex', []):
            need.update(e[0])
        k = kieu_example(c['c'], lesson_lines) if c.get('kieu', True) else None
        if k:
            need.update(KIEU[k][0])
    for x in qd['read']:
        need.add(x[0])
    for x in qd['sound']:
        need.update([x[2][0], x[3][0]])
    for x in qd['fill']:
        need.update(x[0])
    data, missing = compose.build(sorted(need))
    if missing:
        print('  ! thiếu nét:', missing, file=sys.stderr)
    # thử lại những ký tự hợp (ví dụ chữ ở chú thích)
    cards = ''.join(card(c, i + 1, total, data, lesson_lines) for i, c in enumerate(l['chars']))
    more = set()
    for m in re.finditer(r'data-c="([^"]+)"', cards):
        more.update(html.unescape(m.group(1)))
    more -= set(data)
    if more:
        d2, miss2 = compose.build(sorted(more))
        data.update(d2)
        if miss2:
            print('  ! thiếu nét:', miss2, file=sys.stderr)
    js_name = f'data/bai-{l["n"]:02d}.js'
    with open(os.path.join(OUT, js_name), 'w', encoding='utf-8') as fh:
        fh.write('/* Nét chữ cho Bài %d — sinh bởi _src/build.py */\nwindow.NOM_STROKES=' % l['n']
                 + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    desc = re.sub(r'<[^>]+>', '', l['lead'])
    return f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bài {l["n"]} · {re.sub(r"<[^>]+>", "", l["title"])} · Chữ Nôm · Nguyen Phan</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" type="image/x-icon" href="../../favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Noto+Serif:ital,wght@0,400;0,700;0,800;1,400&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="nom.css?v={VER}">
</head>
<body>
<div class="wrap">
<div class="row">
<div class="main">
{html_pre}
{cards}
{summary}
{quiz}
  <nav class="pager" aria-label="Chuyển bài">{prev_a}{next_a}</nav>
  <p class="foot">Nét chữ ghép từ dữ liệu <a href="https://github.com/skishore/makemeahanzi" rel="noopener">Make Me a Hanzi</a> (Arphic Public License). Cấu tạo chữ theo <a href="https://github.com/cjkvi/cjkvi-ids" rel="noopener">CJKVI IDS</a> và <a href="https://www.babelstone.co.uk/CJK/IDS.HTML" rel="noopener">BabelStone IDS</a>. Văn bản Nôm cổ theo <a href="https://nomfoundation.org/" rel="noopener">Quỹ Bảo tồn di sản chữ Nôm (VNPF)</a>.</p>
</div>
{RAIL}
</div>
</div>
<script src="{js_name}?v={VER}"></script>
<script src="nom.js?v={VER}"></script>
<script>window.NOM_QUIZ={json.dumps(qd, ensure_ascii=False)};</script>
<script src="lesson.js?v={VER}"></script>
</body>
</html>
'''


RAIL = '''<aside class="rail" aria-label="Giao diện"><div class="rail__in">
  <a class="theme-btn" href="./" aria-label="Về mục lục chữ Nôm" title="Mục lục chữ Nôm"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></a>
  <button class="theme-btn" id="theme-btn" type="button" aria-pressed="false" aria-label="Chuyển giao diện sáng/tối" title="Sáng / tối">
    <svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>
    <svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
  </button>
</div></aside>'''


def build_index():
    tpl = open(os.path.join(HERE, 'index-template.html'), encoding='utf-8').read()
    plan = []
    for part in PARTS:
        ls = [l for l in LESSONS if l['part'] == part]
        plan.append([part, [[re.sub(r'<[^>]+>', '', l['title']), l['blurb'], slug_file(l)] for l in ls]])
    out = tpl.replace('/*PLAN*/', json.dumps(plan, ensure_ascii=False))
    need = set()
    for m in re.finditer(r'data-c="([^"]+)"', out):
        need.update(html.unescape(m.group(1)))
    data, missing = compose.build(sorted(need))
    with open(os.path.join(OUT, 'data/index.js'), 'w', encoding='utf-8') as fh:
        fh.write('/* Nét chữ cho trang mục lục — sinh bởi _src/build.py */\nwindow.NOM_STROKES='
                 + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
    out = out.replace('/*VER*/', VER)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(out)


def main():
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    only = set(int(a) for a in sys.argv[1:] if a.isdigit())
    for i, l in enumerate(LESSONS):
        if only and l['n'] not in only:
            continue
        prev = LESSONS[i - 1] if i else None
        nxt = LESSONS[i + 1] if i + 1 < len(LESSONS) else None
        print('Bài', l['n'], l['slug'])
        open(os.path.join(OUT, slug_file(l)), 'w', encoding='utf-8').write(page(l, prev, nxt))
    build_index()
    print('xong', len(LESSONS), 'bài')


if __name__ == '__main__':
    main()
