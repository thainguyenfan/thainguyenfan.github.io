#!/usr/bin/env python3
"""Sinh các trang TOEIC Part 7 (mục lục, bài theo dạng, đề tổng hợp) từ dữ liệu trong lessons_*.py.

Ký hiệu và khối nội dung giống Part 6 (doc, chain, lamp, tree, timeline, pair, chips, ex…).

Bộ đọc Part 7 (L['ps']): dict
  docs  [văn bản…], mỗi văn bản: kind, head [(nhãn, giá trị)], title, text
        text: đoạn cách nhau dòng trống · dòng bắt đầu bằng "|" là hàng bảng (hàng đầu là tiêu đề)
              dòng "- " là gạch đầu dòng · [1]…[4] là vị trí chèn câu
              kind 'text-message chain' / 'online chat': mỗi dòng "Tên (giờ): lời nhắn"
  qs    [(dạng, câu hỏi, [đúng, sai, sai, sai], giải_thích, bằng_chứng)]
        bằng_chứng: chuỗi (hoặc list chuỗi) có nguyên văn trong text, được tô sáng khi lộ đáp án
        dạng vitri: câu hỏi là câu cần chèn; phương án là "[1]".."[4]" (không xáo)
  vn    tóm tắt tiếng Việt
"""
import hashlib, html, importlib, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))
V = '1'
POSN = {'n': 'Danh từ', 'v': 'Động từ', 'a': 'Tính từ', 'd': 'Trạng từ', 'p': 'Giới từ', 'c': 'Liên từ', 'r': 'Đại từ', 'x': 'Mạo từ · hạn định'}
QTYPE = {  # dạng câu hỏi → (tên, bài chính)
    'muc': ('Mục đích & ý chính', 1), 'chi': ('Chi tiết & paraphrase', 2), 'not': ('Câu NOT / TRUE', 3),
    'suy': ('Suy luận', 4), 'dong': ('Từ đồng nghĩa', 5), 'chat': ('Ý người viết trong tin nhắn', 6),
    'vitri': ('Vị trí chèn câu', 7), 'noi': ('Nối thông tin nhiều văn bản', 8),
}
KIND = {'e-mail': '✉️', 'memo': '📝', 'notice': '📌', 'letter': '📮', 'advertisement': '📣', 'article': '📰',
        'web page': '🌐', 'announcement': '📢', 'press release': '🗞️', 'review': '⭐', 'invoice': '🧾',
        'form': '📋', 'schedule': '🗓️', 'text-message chain': '💬', 'online chat': '💬', 'flyer': '📄',
        'receipt': '🧾', 'coupon': '🎟️', 'information': 'ℹ️', 'brochure': '📖', 'survey': '📊', 'itinerary': '🧳'}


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
    if k == 'scale':
        ms = ''.join(f'<div class="scale__m" style="left:{p}%"><b>{md(w)}</b><small>{md(nt)}</small></div>' for p, w, nt in b[1])
        return fig(f'<div class="scale">{ms}<div class="scale__bar"></div></div>', b[4])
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

FOOT = ('  <p class="foot">Văn bản và câu hỏi do AI Claude soạn theo cấu trúc đề TOEIC Reading Part 7, không sao chép từ đề thi thật. '
        'Có góp ý xin gửi về <a href="mailto:thainguyenfan@gmail.com">thainguyenfan@gmail.com</a>.{x}</p>\n')


def tail(scripts='', home='./', home_label='Về mục lục TOEIC Part 7', home_title='Mục lục'):
    return ('</div>\n' + RAIL.format(home=home, home_label=home_label, home_title=home_title)
            + f'\n</div>\n</div>\n{scripts}\n<script src="toeic.js?v={V}"></script>\n</body>\n</html>\n')


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)




CHAT = ('text-message chain', 'online chat')
VTQ = 'In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?'


def doc_html(D, marks):
    """Một văn bản → HTML. marks: [(chuỗi bằng chứng, số câu)] cần tô."""
    text = html.escape(D['text'].strip(), quote=False)
    for ev, k in marks:
        e = html.escape(ev, quote=False)
        i = text.find(e)
        if i < 0:
            continue
        text = text[:i] + f'\x01{k}\x02' + e + '\x03' + text[i + len(e):]
    out = []
    if D['kind'] in CHAT:
        names = []
        for ln in text.split('\n'):
            ln = ln.strip()
            if not ln:
                continue
            m = re.match(r'^(.+?) \((.+?)\):\s*(.*)$', ln)
            assert m, ln
            who, t, msg = m.groups()
            if who not in names:
                names.append(who)
            side = 'r' if names.index(who) % 2 else 'l'
            out.append(f'<div class="bub bub--{side}"><div class="bub__who">{who} <span>{t}</span></div><div class="bub__m">{mdq(msg)}</div></div>')
        body = f'<div class="chat">{"".join(out)}</div>'
    else:
        for blk in text.split('\n\n'):
            lines = [x for x in blk.strip().split('\n') if x.strip()]
            if not lines:
                continue
            if all(x.lstrip().startswith('|') for x in lines):
                rows = [[c.strip() for c in x.strip().strip('|').split('|')] for x in lines]
                th = ''.join(f'<th>{mdq(c)}</th>' for c in rows[0])
                trs = ''.join('<tr>' + ''.join(f'<td>{mdq(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
                out.append(f'<div class="tblwrap"><table class="dtbl"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            elif all(x.lstrip().startswith('- ') for x in lines):
                out.append('<ul>' + ''.join(f'<li>{mdq(x.lstrip()[2:])}</li>' for x in lines) + '</ul>')
            else:
                out.append('<p>' + '<br>'.join(mdq(x) for x in lines) + '</p>')
        body = ''.join(out)
    body = re.sub(r'\[(\d)\]', lambda m: f'<span class="vt" data-k="{int(m.group(1)) - 1}">[{m.group(1)}]</span>', body)
    body = re.sub(r'\x01(\d+)\x02', r'<mark class="ev" data-q="\1">', body).replace('\x03', '</mark>')
    head = ''.join(f'<dt>{md(a)}</dt><dd>{md(b)}</dd>' for a, b in D.get('head', []))
    return (f'<article class="doc doc--{D["kind"].replace(" ", "-")}"><div class="doc__top"><span class="doc__ic">{KIND[D["kind"]]}</span>'
            f'<span class="doc__k">{D["kind"]}</span></div>{f"<dl class=doc__head>{head}</dl>" if head else ""}'
            f'{('<h4 class="doc__title">' + md(D['title']) + '</h4>') if D.get('title') else ''}'
            f'<div class="doc__body">{body}</div></article>')


def joinkinds(ks):
    if len(ks) == 1:
        return ks[0]
    if len(ks) == 2:
        return f'{ks[0]} and {ks[1]}'
    return ', '.join(ks[:-1]) + ', and ' + ks[-1]


def pset(P, key):
    """Chuẩn hoá một bộ đọc Part 7 cho JS. Phương án xáo cố định theo nội dung; chữ cái trong lời giải đổi theo."""
    qs, marks = [], []
    for k, q in enumerate(P['qs']):
        t = q[0]
        if t == 'vitri':
            _, sent, at, why = q[:4]
            ev = q[4] if len(q) > 4 else None
            qs.append({'t': t, 'q': VTQ, 's': mdq(sent), 'o': ['[1]', '[2]', '[3]', '[4]'], 'a': at, 'why': md(why)})
        else:
            _, qq, opts, why = q[:4]
            ev = q[4] if len(q) > 4 else None
            rnd = random.Random(int(hashlib.md5((key + qq + opts[0]).encode()).hexdigest(), 16))
            order = list(range(4))
            rnd.shuffle(order)
            why = re.sub(r'\(([ABCD])\)', lambda m: '(' + 'ABCD'[order.index('ABCD'.index(m.group(1)))] + ')', why)
            qs.append({'t': t, 'q': mdq(qq), 'o': [md(opts[j]) for j in order], 'a': order.index(0), 'why': md(why)})
        for e in ([ev] if isinstance(ev, str) else ev or []):
            marks.append((e, k))
    docs = ''.join(doc_html(D, marks) for D in P['docs'])
    return {'lab': joinkinds([D['kind'] for D in P['docs']]), 'docs': docs, 'n': len(P['docs']), 'qs': qs, 'vn': md(P.get('vn', ''))}


def check(L):
    for P in L['ps']:
        alltext = '\n'.join(D['text'] for D in P['docs'])
        for D in P['docs']:
            assert D['kind'] in KIND, D['kind']
        nvt = 0
        for q in P['qs']:
            assert q[0] in QTYPE, (L['no'], q[0])
            if q[0] == 'vitri':
                nvt += 1
                assert all(f'[{i}]' in alltext for i in (1, 2, 3, 4)), (L['no'], 'thiếu [1]-[4]')
                assert 0 <= q[2] <= 3
            else:
                assert len(q[2]) == 4 and len(set(q[2])) == 4, (L['no'], q[1])
            ev = q[4] if len(q) > 4 else None
            for e in ([ev] if isinstance(ev, str) else ev or []):
                assert e in alltext, (L['no'], 'không thấy bằng chứng', e)
                assert '|' not in e and '\n' not in e, (L['no'], 'bằng chứng vắt qua ô bảng / dòng', e)
        assert nvt <= 1
        if not nvt:
            assert not re.search(r'\[[1-4]\]', alltext), (L['no'], 'có [n] mà không có câu vitri')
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
        if t['type'] == 'insert':
            for it in t['items']:
                assert 0 <= it['at'] <= len(it['ss']), (L['no'], it)


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · TOEIC Part 7 · Nguyen Phan", desc=esc(L['lead']))]
    nq = sum(len(P['qs']) for P in L['ps'])
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 7</a> · Dạng {L['no']}</span>
    <h1>{md(L['title'])}</h1>
    <p class="lead">{md(L['lead'])}</p>
    <ul class="meta">
      <li><span>Trong đề</span><b>{L['freq']}</b></li>
      <li><span>Thời gian</span><b>{L.get('time', 'khoảng 40 phút')}</b></li>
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
    <p>Làm các bài này trước để “ngấm” cách tìm đáp án, rồi mới sang bộ đọc kiểu đề thi bên dưới.</p>
    <div id="tasks"></div>
  </section>
''')
    parts.append(f'''
  <section class="card" id="luyen-tap">
    <h2><small>Luyện đề</small>{len(L['ps'])} bộ đọc · {nq} câu kiểu Part 7</h2>
    <p>Chọn đáp án, lời giải hiện ngay và <mark class="ev on" style="padding:0 4px">câu chứa bằng chứng</mark> được tô sáng trong văn bản. Bấm “Xem bằng chứng” để nhảy tới đó. Đề thật cho khoảng <strong>1 phút mỗi câu</strong>, tính cả thời gian đọc.</p>
    <div class="statbar" role="status"><span>Đúng <b id="st-right">0</b></span><span>Đã làm <b id="st-done">0</b></span><span>TB <b id="st-avg">–</b>/câu</span><span class="spacer"></span><span class="clock" id="st-time">0:00</span><button class="btn" id="p7-reset" type="button">Làm lại</button><div class="meter"><i id="st-meter"></i></div></div>
    <div id="p7"></div>
    <p class="score" id="p7-end" aria-live="polite" style="font-weight:800;color:var(--p700)"></p>
  </section>
''')
    pl = f'<a href="{fname(prev)}">← Dạng {prev["no"]} · {md(prev["title"])}</a>' if prev else '<a href="./">← Mục lục</a>'
    nl = f'<a href="{fname(nxt)}">Dạng {nxt["no"]} · {md(nxt["title"])} →</a>' if nxt else '<a href="de-tong-hop.html">Làm đề tổng hợp →</a>'
    parts.append(f'  <nav class="pager" aria-label="Chuyển bài">{pl}{nl}</nav>\n' + FOOT.format(x=''))
    data = {'id': L['no'], 'tasks': deep(L.get('tasks', [])),
            'ps': [pset(P, f"{L['no']}-{i}") for i, P in enumerate(L['ps'])], 'qt': {k: v[0] for k, v in QTYPE.items()}}
    parts.append(tail('<script>window.T7 = ' + json.dumps(data, ensure_ascii=False) + ';</script>'))
    return ''.join(parts)


GROUPS = [
    (1, 5, 'Nhóm 1', 'Năm kiểu câu hỏi kinh điển', 'Hơn 3/4 số câu Part 7 thuộc năm kiểu này. Mỗi kiểu có một chỗ “hay giấu đáp án” và một cái bẫy riêng.'),
    (6, 7, 'Nhóm 2', 'Hai kiểu câu đặc biệt', 'Câu hỏi ý người viết trong tin nhắn (2 câu mỗi đề) và câu chọn vị trí [1]–[4] để chèn câu (2 câu mỗi đề).'),
    (8, 8, 'Nhóm 3', 'Đọc nhiều văn bản', '25 câu cuối đề là bộ 2 và 3 văn bản. Mỗi bộ luôn có câu bắt bạn ghép thông tin của hai văn bản.'),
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
    n_q = sum(len(P['qs']) for L in all_l for P in L['ps'])
    n_t = sum(len(L.get('tasks', [])) for L in all_l)
    body = HEAD.format(title=f'TOEIC Part 7 theo dạng · {len(all_l)} dạng · Nguyen Phan',
                       desc=f'Luyện TOEIC Reading Part 7 (đọc hiểu) theo {len(all_l)} dạng câu hỏi: hình minh hoạ dễ nhớ, tô sáng bằng chứng, tin nhắn, bảng biểu, bộ 2–3 văn bản, {n_q} câu có giải thích và đề tổng hợp tính giờ.')
    body += f'''  <header class="hero" data-bg="P7">
    <span class="kicker"><a href="../">Chia sẻ</a> · TOEIC Part 7</span>
    <h1>TOEIC Part 7: đọc hiểu</h1>
    <p class="lead">Part 7 là phần dài nhất đề thi: 54 câu, khoảng 15 bộ văn bản, từ một tin nhắn hai dòng tới bộ ba văn bản. Câu hỏi thì chỉ có vài kiểu lặp đi lặp lại. Ở đây mình tách thành {len(all_l)} kiểu để luyện riêng, rồi gộp lại trong đề tổng hợp.</p>
    <ul class="meta">
      <li><span>Số dạng</span><b>{len(all_l)} dạng · 3 nhóm</b></li>
      <li><span>Bài tương tác</span><b>{n_t} bài</b></li>
      <li><span>Bộ đọc kiểu đề</span><b>{n_p} bộ · {n_q} câu</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Chiến thuật chung</small>Đọc câu hỏi trước, đọc bài sau</h2>
    <p>Part 7 thiếu thời gian chứ không thiếu kiến thức. Đừng đọc kỹ cả bài rồi mới xem câu hỏi. Đọc câu hỏi trước để biết cần tìm gì, rồi đọc bài <strong>có mục tiêu</strong>.</p>
    {block(("tbl", ["Phần", "Số câu", "Nên dành", "Nhịp"], [
        ["Văn bản đơn (147–175)", "29 câu · 10 bộ", "khoảng 25 phút", "≈ 50 giây / câu"],
        ["Bộ 2 văn bản (176–185)", "10 câu · 2 bộ", "khoảng 11 phút", "≈ 5 phút / bộ"],
        ["Bộ 3 văn bản (186–200)", "15 câu · 3 bộ", "khoảng 18 phút", "≈ 6 phút / bộ"],
    ]))}
    {block(("lamp", [
        ("👀", "Đọc câu hỏi", "Gạch từ khoá: tên người, con số, ngày, và **từ hỏi**: purpose, NOT, most likely, closest in meaning…"),
        ("🔎", "Đọc bài có mục tiêu", "Lướt tìm đúng chỗ chứa từ khoá (hoặc từ đồng nghĩa của nó). Đọc kỹ **câu đó và câu kế bên**."),
        ("✍️", "Chọn bằng bằng chứng", "Chỉ chọn đáp án bạn chỉ được tay vào câu chứng minh. Không chỉ được → đang đoán."),
    ], "Ở mọi bài luyện, sau khi bạn chọn, câu bằng chứng được **tô sáng** trong văn bản. Hãy tập nhìn xem bằng chứng hay nằm ở đâu."))}
    {block(("mnemo", "Đáp án đúng không mặc lại áo cũ", "Đáp án đúng gần như luôn diễn đạt lại (paraphrase) câu trong bài. Đáp án chép nguyên văn nhiều từ trong bài thường là bẫy."))}
  </section>

  <section class="card cta">
    <div><h2 style="font-size:20px"><small>Kiểm tra</small>Đề tổng hợp tính giờ</h2><p>Bốc ngẫu nhiên các bộ đọc, đánh số từ 147 như đề thật, 1 phút mỗi câu, chấm điểm và chỉ ra kiểu câu bạn còn yếu.</p></div>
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
            d = pset(P, f"{L['no']}-{i}")
            d['lid'] = L['no']
            bank.append(d)
    links = {k: {'t': v[0], 'href': fname(next(L for L in all_l if L['no'] == v[1]))} for k, v in QTYPE.items()}
    (OUT / 'bank.js').write_text('window.T7_BANK = ' + json.dumps({'ps': bank, 'qt': links}, ensure_ascii=False) + ';\n', encoding='utf-8')
    nq = sum(len(p['qs']) for p in bank)
    body = HEAD.format(title='Đề tổng hợp · TOEIC Part 7 · Nguyen Phan', desc='Đề TOEIC Part 7 tổng hợp: bốc ngẫu nhiên bộ đọc đơn và bộ nhiều văn bản, đánh số từ 147, tính giờ, chấm điểm và thống kê theo kiểu câu hỏi.')
    body += f'''  <header class="hero" data-bg="⏱">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 7</a> · Đề tổng hợp</span>
    <h1>Đề tổng hợp tính giờ</h1>
    <p class="lead">Bộ đọc bốc ngẫu nhiên từ ngân hàng {len(bank)} bộ, trộn văn bản đơn và bộ nhiều văn bản theo tỉ lệ gần với đề thật. Đồng hồ cho 1 phút mỗi câu. Bài chỉ chấm khi bạn nộp, giống phòng thi.</p>
    <ul class="meta"><li><span>Ngân hàng</span><b>{len(bank)} bộ · {nq} câu</b></li><li><span>Nhịp</span><b>1 phút / câu</b></li><li><span>Sau khi nộp</span><b>lời giải + bằng chứng + thống kê</b></li></ul>
  </header>

  <section class="card" id="exam">
    <div id="ex-setup">
      <h2><small>Chọn độ dài</small>Bạn muốn làm khoảng bao nhiêu câu?</h2>
      <div class="task__bar">
        <button class="btn" type="button" data-n="12">≈ 12 câu · 12 phút</button>
        <button class="btn btn--main" type="button" data-n="25">≈ 25 câu · 25 phút</button>
        <button class="btn" type="button" data-n="54">≈ 54 câu · 55 phút (như đề thật)</button>
      </div>
      <p id="ex-best"></p>
    </div>
    <div id="ex-run" hidden>
      <h2><small>Đang làm bài</small>Chọn đáp án rồi bấm Nộp bài</h2>
      <div class="statbar"><span>Đã chọn <b id="ex-count">0</b></span><span class="spacer"></span><span class="clock" id="ex-clock">0:00</span><button class="btn btn--main" id="ex-submit" type="button">Nộp bài</button><div class="meter"><i id="ex-meter"></i></div></div>
    </div>
    <div id="ex-result" class="result" hidden>
      <h2><small>Kết quả</small>Điểm của bạn</h2>
      <div class="result__big" id="ex-score"></div>
      <p id="ex-note"></p>
      <h3>Theo kiểu câu hỏi (yếu nhất ở trên)</h3>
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
    print(f'{len(lessons)} dạng · {sum(len(L["ps"]) for L in lessons)} bộ · {sum(c.values())} câu · {sum(len(L.get("tasks", [])) for L in lessons)} bài tương tác · {dict(c)}')


if __name__ == '__main__':
    main()
