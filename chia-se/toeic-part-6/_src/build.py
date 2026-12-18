#!/usr/bin/env python3
"""Sinh các trang TOEIC Part 6 (mục lục, bài theo dạng, đề tổng hợp) từ dữ liệu trong lessons_*.py.

Ký hiệu trong chuỗi (giống Part 5):
  {n:từ} tô màu từ loại · «tiếng Anh» chữ có chân · **đậm** · ___ chỗ trống

Khối nội dung: mọi khối của Part 5 (p, tip, note, h3, list, tbl, legend, mnemo, train, formula, tree,
timeline, funnel, scale, pair, chips, ex) và thêm:
  ("doc", loại, icon, [dòng đầu thư…], [(nhãn, đoạn, màu)…], chú_thích)     văn bản mẫu có tô từng phần
  ("chain", [("s", câu) | ("q", câu chèn) | ("l", nhãn mối nối)…], chú_thích)  chuỗi câu bắt tay nhau
  ("lamp", [(icon, tên, mô_tả)…], chú_thích)                                 các “đèn pin” soi manh mối

Đoạn văn Part 6 (L['ps']): dict
  kind  'e-mail' | 'memo' | 'notice' | 'letter' | 'advertisement' | 'article' | 'web page' | 'announcement'
  head  [(nhãn, giá trị)…]   (To/From/Date/Subject…)       title  tiêu đề in đậm (tuỳ chọn)
  text  các đoạn cách nhau bởi dòng trống; [1]…[4] là chỗ trống
  qs    [(dạng, [đúng, sai, sai, sai], giải_thích)…] theo thứ tự [1]…[4]
        dạng: mau · thi · noi · dai · vung · loai · chen
  vn    tóm tắt tiếng Việt
"""
import hashlib, html, importlib, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))
V = '2'
POSN = {'n': 'Danh từ', 'v': 'Động từ', 'a': 'Tính từ', 'd': 'Trạng từ', 'p': 'Giới từ', 'c': 'Liên từ', 'r': 'Đại từ', 'x': 'Mạo từ · hạn định'}
QTYPE = {  # dạng câu hỏi → (tên, bài chính)
    'mau': ('Cụm mẫu & bố cục', 1), 'thi': ('Thì theo ngữ cảnh', 2), 'noi': ('Từ nối giữa câu', 3),
    'dai': ('Đại từ & quy chiếu', 4), 'vung': ('Từ vựng theo ngữ cảnh', 5), 'loai': ('Từ loại & cấu trúc', 6),
    'chen': ('Chèn câu', 7),
}
KIND = {'e-mail': '✉️', 'memo': '📝', 'notice': '📌', 'letter': '📮', 'advertisement': '📣', 'article': '📰',
        'web page': '🌐', 'announcement': '📢', 'press release': '🗞️', 'review': '⭐'}


def md(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r'\{([nvadpcrx]):(.+?)\}', r'<span class="pos pos-\1">\2</span>', s)
    s = re.sub(r'«(.+?)»', r'<span class="en">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'_{3,}', '<span class="bl"></span>', s)
    return s


def mdq(s):  # giữ ___ để JS vẽ chỗ trống
    s = re.sub(r'\{([nvadpcrx]):(.+?)\}', r'<span class="pos pos-\1">\2</span>', s)
    s = re.sub(r'«(.+?)»', r'<span class="en">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def deep(o, f=md):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [deep(x, f) for x in o]
    if isinstance(o, dict):
        return {k: (deep(v, mdq) if k in ('q', 's') else deep(v, f)) for k, v in o.items()}
    return o


def plain(s):
    t = re.sub(r'\{[nvadpcrx]:(.+?)\}', r'\1', s)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'[«»*]', '', t)))
    return re.sub(r'\s+', ' ', t).strip()


def cap(c):
    return f'<p class="fig__cap">{md(c)}</p>' if c else ''


def fig(inner, c, t=None):
    return f'<div class="fig">{f"<div class=fig__t>{md(t)}</div>" if t else ""}{inner}{cap(c)}</div>'


def tl_svg(shapes):
    X = lambda x: 150 + x * 135
    o = ['<svg viewBox="0 0 300 30" aria-hidden="true">',
         '<line x1="6" y1="15" x2="294" y2="15" stroke="var(--line)" stroke-width="3" stroke-linecap="round"/>',
         '<line x1="150" y1="2" x2="150" y2="28" stroke="var(--o500)" stroke-width="2" stroke-dasharray="3 3"/>']
    for s in shapes:
        k = s[0]
        if k == 'dot':
            o.append(f'<circle cx="{X(s[1])}" cy="15" r="7" fill="var(--p600)"/>')
        elif k == 'ring':
            o.append(f'<circle cx="{X(s[1])}" cy="15" r="6.5" fill="var(--surface)" stroke="var(--p600)" stroke-width="3"/>')
        elif k == 'bar':
            a, b = X(s[1]), X(s[2])
            o.append(f'<rect x="{a}" y="9" width="{b - a}" height="12" rx="6" fill="var(--p600)" opacity=".85"/>')
        elif k == 'arrow':
            a, b = X(s[1]), X(s[2])
            o.append(f'<line x1="{a}" y1="15" x2="{b - 8}" y2="15" stroke="var(--p600)" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="M{b - 10} 7 L{b + 2} 15 L{b - 10} 23z" fill="var(--p600)"/>')
    o.append('</svg>')
    return ''.join(o)


def block(b):
    k = b[0]
    if k == 'p':
        return f'<p>{md(b[1])}</p>'
    if k in ('tip', 'note'):
        return f'<p class="{k}">{md(b[1])}</p>'
    if k == 'h3':
        return f'<h3>{md(b[1])}</h3>'
    if k == 'list':
        return '<ul class="dots">' + ''.join(f'<li>{md(x)}</li>' for x in b[1]) + '</ul>'
    if k == 'legend':
        return '<div class="legend">' + ''.join(f'<span class="pos pos-{c}">{n}</span>' for c, n in POSN.items()) + '</div>'
    if k == 'tbl':
        th = ''.join(f'<th>{md(x)}</th>' for x in b[1])
        trs = ''.join('<tr>' + ''.join(f'<td>{md(c)}</td>' for c in r) + '</tr>' for r in b[2])
        return f'<div class="tblwrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
    if k == 'mnemo':
        return f'<div class="mnemo"><b>{md(b[1])}</b><span>{md(b[2])}</span></div>'
    if k == 'train':
        cars = []
        for w, lab, pos in b[1]:
            if w == '→':
                cars.append('<span class="train__arrow">→</span>')
                continue
            q, off = lab.startswith('?'), lab.startswith('~')
            cars.append(f'<span class="car pos-{pos}{" car--q" if q else ""}{" car--off" if off else ""}"><span class="car__w">{md(w)}</span>'
                        f'<span class="car__l">{md(lab.lstrip("?~"))}</span></span>')
        return fig(f'<div class="train">{"".join(cars)}</div>', b[2], b[3] if len(b) > 3 else None)
    if k == 'formula':
        rows = []
        for name, parts in b[1]:
            ps = [f'<span class="formula__name">{md(name)}</span>'] if name else []
            for p in parts:
                if isinstance(p, str):
                    ps.append(f'<span class="op">{p}</span>')
                else:
                    t, sm, pos = p
                    ps.append(f'<span class="chip pos-{pos}">{md(t)}{f"<small>{md(sm)}</small>" if sm else ""}</span>')
            rows.append(f'<div class="formula">{"".join(ps)}</div>')
        return fig(''.join(rows), b[2], b[3] if len(b) > 3 else None)
    if k == 'tree':
        br = ''.join(f'<div class="tree__b"><span class="tree__c">{md(c)}</span><span class="tree__r pos-{p}">{md(r)}</span>'
                     f'<span class="tree__x">{md(x)}</span></div>' for c, r, p, x in b[2])
        return fig(f'<div class="tree"><div class="tree__q">{md(b[1])}</div><div class="tree__br">{br}</div></div>', b[3])
    if k == 'timeline':
        rows = ['<div class="tl__axis"><span></span><div><span>← Quá khứ</span><span style="color:var(--o600)">Ngày gửi thư</span><span>Tương lai →</span></div></div>']
        for name, ex, shapes, sig in b[1]:
            rows.append(f'<div class="tl__row"><div class="tl__name">{md(name)}<small>{md(ex)}</small></div>'
                        f'<div class="tl__track">{tl_svg(shapes)}</div><div class="tl__sig">{md(sig)}</div></div>')
        return fig(f'<div class="tl">{"".join(rows)}</div>', b[2])
    if k == 'pair':
        def side(s):
            ic, w, m, ex = s
            return f'<div class="pair__c"><div class="pair__ic">{ic}</div><div class="pair__w">{md(w)}</div><div class="pair__m">{md(m)}</div><div class="pair__ex">{md(ex)}</div></div>'
        return fig(f'<div class="pair">{side(b[1])}<span class="pair__vs">vs</span>{side(b[2])}</div>', b[3])
    if k == 'chips':
        gs = ''.join(f'<div class="cg pos-{p}"><h4>{md(t)}</h4><ul>{"".join(f"<li>{md(x)}</li>" for x in items)}</ul></div>' for t, p, items in b[1])
        return fig(f'<div class="chips">{gs}</div>', b[2])
    if k == 'ex':
        s, opts, a, steps = b[1:5]
        o = ''.join(f'<span{" class=ok" if i == a else ""}><b>({"ABCD"[i]})</b>{md(x)}</span>' for i, x in enumerate(opts))
        st = ''.join(f'<li>{md(x)}</li>' for x in steps)
        return f'<div class="ex"><div class="ex__s">{md(s)}</div><div class="ex__o">{o}</div><ol>{st}</ol></div>'
    if k == 'doc':
        kind, icon, head, parts, c = b[1:6]
        hd = ''.join(f'<div class="dm__h">{md(x)}</div>' for x in head)
        ps = ''.join(f'<div class="dm__p" style="--c:{col}"><span class="dm__lab">{md(lab)}</span><div>{md(t)}</div></div>' for lab, t, col in parts)
        return fig(f'<div class="dm"><div class="dm__top"><span class="dm__ic">{icon}</span><b>{md(kind)}</b></div>{hd}<div class="dm__body">{ps}</div></div>', c)
    if k == 'chain':
        o = []
        for it in b[1]:
            if it[0] == 'l':
                o.append(f'<div class="ch__l"><span>🔗 {md(it[1])}</span></div>')
            else:
                o.append(f'<div class="ch__s{" ch__s--q" if it[0] == "q" else ""}">{md(it[1])}</div>')
        return fig(f'<div class="ch">{"".join(o)}</div>', b[2], b[3] if len(b) > 3 else None)
    if k == 'lamp':
        ls = ''.join(f'<div class="lamp__i"><div class="lamp__ic">{ic}</div><b>{md(n)}</b><span>{md(d)}</span></div>' for ic, n, d in b[1])
        return fig(f'<div class="lamp">{ls}</div>', b[2])
    raise ValueError(k)


RAIL = '''<aside class="rail" aria-label="Giao diện"><div class="rail__in">
  <a class="theme-btn" href="{home}" aria-label="{home_label}" title="{home_title}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></a>
  <button class="theme-btn" id="theme-btn" type="button" aria-pressed="false" aria-label="Chuyển giao diện sáng/tối" title="Sáng / tối">
    <svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>
    <svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
  </button>
</div></aside>'''

HEAD = '''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/x-icon" href="../../favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Literata:opsz,wght@7..72,400;7..72,500;7..72,600;7..72,700;7..72,800&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="toeic.css?v=''' + V + '''">
</head>
<body>
<div class="wrap">
<div class="row">
<div class="main">
'''

FOOT = ('  <p class="foot">Đoạn văn và câu hỏi do AI Claude soạn theo cấu trúc đề TOEIC Reading Part 6, không sao chép từ đề thi thật. '
        'Có góp ý xin gửi về <a href="mailto:thainguyenfan@gmail.com">thainguyenfan@gmail.com</a>.{x}</p>\n')


def tail(scripts='', home='./', home_label='Về mục lục TOEIC Part 6', home_title='Mục lục'):
    return ('</div>\n' + RAIL.format(home=home, home_label=home_label, home_title=home_title)
            + f'\n</div>\n</div>\n{scripts}\n<script src="toeic.js?v={V}"></script>\n</body>\n</html>\n')


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)


GAP = re.compile(r'\[(\d)\]')


def passage(P, key):
    """Chuẩn hoá một đoạn Part 6 thành dữ liệu cho JS (đáp án xáo cố định theo nội dung)."""
    paras = [p.strip() for p in P['text'].strip().split('\n\n')]
    body = ''.join(f'<p>{GAP.sub(lambda m: f"<span class=gap data-k={int(m.group(1)) - 1}></span>", mdq(p))}</p>' for p in paras)
    qs = []
    for i, (t, opts, why) in enumerate(P['qs']):
        rnd = random.Random(int(hashlib.md5((key + opts[0]).encode()).hexdigest(), 16))
        order = list(range(4))
        rnd.shuffle(order)
        # lời giải viết theo thứ tự gốc (A) = đáp án đúng; đổi chữ cái cho khớp thứ tự đã xáo
        why = re.sub(r'\(([ABCD])\)', lambda m: '(' + 'ABCD'[order.index('ABCD'.index(m.group(1)))] + ')', why)
        qs.append({'t': t, 'o': [md(opts[j]) for j in order], 'a': order.index(0), 'why': md(why)})
    return {'kind': P['kind'], 'ic': KIND[P['kind']], 'head': [[md(a), md(b)] for a, b in P.get('head', [])],
            'title': md(P.get('title', '')), 'body': body, 'qs': qs, 'vn': md(P.get('vn', ''))}


def check(L):
    for P in L['ps']:
        gaps = [int(x) for x in GAP.findall(P['text'])]
        assert gaps == [1, 2, 3, 4], (L['no'], gaps, P['text'][:60])
        assert len(P['qs']) == 4, (L['no'], P['text'][:60])
        assert P['kind'] in KIND, P['kind']
        for t, opts, why in P['qs']:
            assert t in QTYPE, (L['no'], t)
            assert len(opts) == 4 and len(set(opts)) == 4, (L['no'], opts)
        assert sum(1 for q in P['qs'] if q[0] == 'chen') == 1, (L['no'], 'mỗi đoạn đúng 1 câu chèn', P['text'][:60])
    for t in L.get('tasks', []):
        if t['type'] == 'fix':
            for it in t['items']:
                assert 0 <= it['bad'] < len(it['t']), (L['no'], it)
        if t['type'] == 'spot':
            for it in t['items']:
                assert all(0 <= j < len(it['t']) for j in it['hit']), (L['no'], it)
        if t['type'] == 'fill':
            for ln in t['lines']:
                assert ln['s'].count('___') == 1, (L['no'], ln)
        if t['type'] == 'sort':
            for it in t['items']:
                assert 0 <= it['b'] < len(t['buckets']), (L['no'], it)
        if t['type'] == 'speed':
            for it in t['items']:
                assert 0 <= it['c'] < len(t['cats']), (L['no'], it)
        if t['type'] == 'insert':
            for it in t['items']:
                assert 0 <= it['at'] <= len(it['ss']), (L['no'], it)


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · TOEIC Part 6 · Nguyen Phan", desc=esc(L['lead']))]
    nq = len(L['ps']) * 4
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 6</a> · Dạng {L['no']}</span>
    <h1>{md(L['title'])}</h1>
    <p class="lead">{md(L['lead'])}</p>
    <ul class="meta">
      <li><span>Trong đề</span><b>{L['freq']}</b></li>
      <li><span>Thời gian</span><b>{L.get('time', 'khoảng 35 phút')}</b></li>
      <li><span>Bạn sẽ</span><b>{md(L['goal'])}</b></li>
    </ul>
  </header>
''')
    for i, s in enumerate(L['secs']):
        body = '\n    '.join(block(b) for b in s['b'])
        parts.append(f'''
  <section class="card">
    <h2><small>{s.get('k', f'Phần {i + 1}')}</small>{md(s['h'])}</h2>
    {body}
  </section>
''')
    if L.get('tasks'):
        parts.append('''
  <section class="card" id="tuong-tac">
    <h2><small>Luyện tay</small>Bài tập tương tác</h2>
    <p>Làm các bài này trước để “ngấm” cách tìm manh mối, rồi mới sang đoạn văn kiểu đề thi bên dưới.</p>
    <div id="tasks"></div>
  </section>
''')
    parts.append(f'''
  <section class="card" id="luyen-tap">
    <h2><small>Luyện đề</small>{len(L['ps'])} đoạn văn · {nq} câu kiểu Part 6</h2>
    <p>Chọn đáp án, chỗ trống trong đoạn văn được điền ngay và lời giải hiện ra. Bấm vào chỗ trống trong bài để nhảy tới câu hỏi của nó. Đề thật cho khoảng <strong>2 phút mỗi đoạn</strong>.</p>
    <div class="statbar" role="status"><span>Đúng <b id="st-right">0</b></span><span>Đã làm <b id="st-done">0</b></span><span>TB <b id="st-avg">–</b>/câu</span><span class="spacer"></span><span class="clock" id="st-time">0:00</span><button class="btn" id="p6-reset" type="button">Làm lại</button><div class="meter"><i id="st-meter"></i></div></div>
    <div id="p6"></div>
    <p class="score" id="p6-end" aria-live="polite" style="font-weight:800;color:var(--p700)"></p>
  </section>
''')
    pl = f'<a href="{fname(prev)}">← Dạng {prev["no"]} · {md(prev["title"])}</a>' if prev else '<a href="./">← Mục lục</a>'
    nl = f'<a href="{fname(nxt)}">Dạng {nxt["no"]} · {md(nxt["title"])} →</a>' if nxt else '<a href="de-tong-hop.html">Làm đề tổng hợp →</a>'
    parts.append(f'  <nav class="pager" aria-label="Chuyển bài">{pl}{nl}</nav>\n' + FOOT.format(x=''))
    data = {'id': L['no'], 'tasks': deep(L.get('tasks', [])),
            'ps': [passage(P, f"{L['no']}-{i}") for i, P in enumerate(L['ps'])], 'qt': {k: v[0] for k, v in QTYPE.items()}}
    parts.append(tail('<script>window.T6 = ' + json.dumps(data, ensure_ascii=False) + ';</script>'))
    return ''.join(parts)


GROUPS = [
    (1, 1, 'Nhóm 1', 'Nhìn toàn cảnh', 'Trước khi điền, biết mình đang đọc loại văn bản gì, phần nào nói gì. Những cụm câu mẫu của thư từ công việc cũng hay ra thành câu hỏi.'),
    (2, 6, 'Nhóm 2', 'Ba câu điền từ', 'Mỗi đoạn có 3 câu điền từ hoặc cụm từ. Khác Part 5 ở chỗ: manh mối thường nằm ở <strong>câu khác</strong>, không phải ngay cạnh chỗ trống.'),
    (7, 8, 'Nhóm 3', 'Câu chèn câu', 'Mỗi đoạn có đúng 1 câu chọn cả một câu để chèn vào. Đây là câu khó nhất Part 6, nhưng có cách làm rõ ràng.'),
]


def render_index(all_l):
    cards = []
    for a, b, kick, name, desc in GROUPS:
        items = ''.join(
            f'<a class="toc__it" href="{fname(L)}" data-id="{L["no"]}"><span class="toc__no">{L["no"]:02d}</span>'
            f'<span><b>{md(L["title"])}</b><small>{md(L["short"])}</small><span class="freq">{L["freq"]}</span></span><em></em></a>'
            for L in all_l if a <= L['no'] <= b)
        cards.append(f'''
  <section class="card">
    <h2><small>{kick} · Dạng {a}{f"–{b}" if b != a else ""}</small>{name}</h2>
    <p>{desc}</p>
    <div class="toc">{items}</div>
  </section>
''')
    n_p = sum(len(L['ps']) for L in all_l)
    n_t = sum(len(L.get('tasks', [])) for L in all_l)
    body = HEAD.format(title=f'TOEIC Part 6 theo dạng · {len(all_l)} dạng · Nguyen Phan',
                       desc=f'Luyện TOEIC Reading Part 6 (điền vào đoạn văn) theo {len(all_l)} dạng: hình minh hoạ dễ nhớ, bài kéo thả chèn câu, săn manh mối, {n_p} đoạn văn với {n_p * 4} câu có giải thích và đề tổng hợp tính giờ.')
    body += f'''  <header class="hero" data-bg="P6">
    <span class="kicker"><a href="../">Chia sẻ</a> · TOEIC Part 6</span>
    <h1>TOEIC Part 6: điền vào đoạn văn</h1>
    <p class="lead">Part 6 có 4 đoạn văn ngắn (e-mail, thông báo, quảng cáo, bài báo…), mỗi đoạn 4 chỗ trống, tổng 16 câu. Ba chỗ trống điền từ, một chỗ trống chèn cả câu. Ở đây mình tách Part 6 thành {len(all_l)} dạng để luyện từng kỹ năng, rồi gộp lại trong đề tổng hợp.</p>
    <ul class="meta">
      <li><span>Số dạng</span><b>{len(all_l)} dạng · 3 nhóm</b></li>
      <li><span>Bài tương tác</span><b>{n_t} bài</b></li>
      <li><span>Đoạn văn kiểu đề</span><b>{n_p} đoạn · {n_p * 4} câu</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Khác Part 5 ở đâu?</small>Manh mối không nằm cạnh chỗ trống</h2>
    <p>Part 5 là một câu đơn lẻ: nhìn 2–3 từ quanh chỗ trống là đủ. Part 6 là cả đoạn văn, nên nhiều câu <strong>có hai đáp án đều đúng ngữ pháp</strong>, chỉ một đáp án đúng với nội dung. Muốn chọn đúng phải soi thêm ba chỗ:</p>
    {block(("lamp", [
        ("🔦", "Soi lên đầu", "Ngày gửi, tiêu đề, người gửi, người nhận: cho biết **thì** và **chủ đề**."),
        ("⬅️", "Soi câu trước", "Câu trước nói gì? Chỗ trống tiếp nối, đối lập hay giải thích nó?"),
        ("➡️", "Soi câu sau", "Câu sau thường “tố” đáp án: một đại từ, một ví dụ, một kết quả."),
    ], "Ba đèn pin này dùng cho **mọi** dạng câu trong Part 6. Gặp câu khó, hãy bật lần lượt từng đèn."))}
    {block(("mnemo", "4 chỗ trống = 3 từ + 1 câu", "Mỗi đoạn luôn có đúng 1 câu chèn câu. Đọc lướt cả đoạn trước, làm 3 câu điền từ, để câu chèn câu sau cùng: lúc đó bạn đã hiểu mạch văn."))}
  </section>

  <section class="card cta">
    <div><h2 style="font-size:20px"><small>Kiểm tra</small>Đề tổng hợp tính giờ</h2><p>Bốc ngẫu nhiên 4 đoạn văn, đánh số 131–146 như đề thật, chấm điểm và chỉ ra dạng câu bạn còn yếu.</p></div>
    <a class="btn btn--main" href="de-tong-hop.html" style="display:inline-flex;align-items:center;text-decoration:none">Vào làm đề →</a>
  </section>
'''
    body += ''.join(cards)
    body += FOOT.format(x=' TOEIC là nhãn hiệu của ETS.')
    body += tail(home='../', home_label='Về trang Chia sẻ', home_title='Chia sẻ')
    return body


def render_exam(all_l):
    bank = []
    for L in all_l:
        for i, P in enumerate(L['ps']):
            d = passage(P, f"{L['no']}-{i}")
            d.update({'lid': L['no']})
            bank.append(d)
    links = {k: {'t': v[0], 'href': fname(next(L for L in all_l if L['no'] == v[1]))} for k, v in QTYPE.items()}
    (OUT / 'bank.js').write_text('window.T6_BANK = ' + json.dumps({'ps': bank, 'qt': links}, ensure_ascii=False) + ';\n', encoding='utf-8')
    body = HEAD.format(title='Đề tổng hợp · TOEIC Part 6 · Nguyen Phan', desc='Đề TOEIC Part 6 tổng hợp: bốc ngẫu nhiên đoạn văn, đánh số 131–146, tính giờ, chấm điểm và thống kê theo dạng câu hỏi.')
    body += f'''  <header class="hero" data-bg="⏱">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 6</a> · Đề tổng hợp</span>
    <h1>Đề tổng hợp tính giờ</h1>
    <p class="lead">Đoạn văn bốc ngẫu nhiên từ ngân hàng {len(bank)} đoạn, mỗi lần làm là một đề mới. Đồng hồ cho 2 phút một đoạn (30 giây một câu). Bài chỉ chấm khi bạn nộp, giống phòng thi.</p>
    <ul class="meta"><li><span>Ngân hàng</span><b>{len(bank)} đoạn · {len(bank) * 4} câu</b></li><li><span>Nhịp</span><b>2 phút / đoạn</b></li><li><span>Sau khi nộp</span><b>lời giải + thống kê theo dạng</b></li></ul>
  </header>

  <section class="card" id="exam">
    <div id="ex-setup">
      <h2><small>Chọn độ dài</small>Bạn muốn làm bao nhiêu đoạn?</h2>
      <div class="task__bar">
        <button class="btn" type="button" data-n="2">2 đoạn · 8 câu · 4 phút</button>
        <button class="btn btn--main" type="button" data-n="4">4 đoạn · 16 câu · 8 phút (như đề thật)</button>
        <button class="btn" type="button" data-n="6">6 đoạn · 24 câu · 12 phút</button>
      </div>
      <p id="ex-best"></p>
    </div>
    <div id="ex-run" hidden>
      <h2><small>Đang làm bài</small>Chọn đáp án rồi bấm Nộp bài</h2>
      <div class="statbar"><span>Đã chọn <b id="ex-count">0</b></span><span class="spacer"></span><span class="clock" id="ex-clock">8:00</span><button class="btn btn--main" id="ex-submit" type="button">Nộp bài</button><div class="meter"><i id="ex-meter"></i></div></div>
    </div>
    <div id="ex-result" class="result" hidden>
      <h2><small>Kết quả</small>Điểm của bạn</h2>
      <div class="result__big" id="ex-score"></div>
      <p id="ex-note"></p>
      <h3>Theo dạng câu hỏi (yếu nhất ở trên)</h3>
      <div class="bars" id="ex-bars"></div>
      <div class="task__bar"><button class="btn btn--main" id="ex-again" type="button">Làm đề mới</button></div>
      <h3>Lời giải từng câu</h3>
    </div>
    <div id="ex-qs" hidden></div>
  </section>
  <nav class="pager" aria-label="Chuyển bài"><a href="./">← Mục lục</a><a href="{fname(all_l[0])}">Dạng 1 · {md(all_l[0]["title"])} →</a></nav>
''' + FOOT.format(x='')
    body += tail(f'<script src="bank.js?v={V}"></script>')
    return body


def main():
    lessons = []
    for mod in ('lessons_1', 'lessons_2', 'lessons_3', 'lessons_4'):
        try:
            lessons += importlib.import_module(mod).LESSONS
        except ModuleNotFoundError:
            pass
    lessons.sort(key=lambda L: L['no'])
    for L in lessons:
        check(L)
    for i, L in enumerate(lessons):
        prev = lessons[i - 1] if i else None
        nxt = lessons[i + 1] if i + 1 < len(lessons) else None
        (OUT / fname(L)).write_text(render(L, prev, nxt), encoding='utf-8')
    (OUT / 'index.html').write_text(render_index(lessons), encoding='utf-8')
    (OUT / 'de-tong-hop.html').write_text(render_exam(lessons), encoding='utf-8')
    from collections import Counter
    c = Counter(q[0] for L in lessons for P in L['ps'] for q in P['qs'])
    print(f'{len(lessons)} dạng · {sum(len(L["ps"]) for L in lessons)} đoạn · {sum(len(L.get("tasks", [])) for L in lessons)} bài tương tác · {dict(c)}')


if __name__ == '__main__':
    main()
