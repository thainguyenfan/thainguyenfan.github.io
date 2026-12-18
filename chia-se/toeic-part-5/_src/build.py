#!/usr/bin/env python3
"""Sinh các trang TOEIC Part 5 (mục lục, bài theo dạng, đề tổng hợp) từ dữ liệu trong lessons_*.py.

Ký hiệu trong chuỗi:
  {n:từ}   tô màu từ loại: n danh từ · v động từ · a tính từ · d trạng từ · p giới từ
           c liên từ · r đại từ · x mạo từ / từ hạn định / khác
  «câu tiếng Anh»  → chữ có chân (serif)
  **đậm**  ___ chỗ trống

Khối nội dung:
  ("p", s) ("tip", s) ("note", s) ("h3", s) ("list", [s…]) ("tbl", [đầu cột…], [[ô…]…]) ("legend",)
  ("mnemo", câu_to, giải_thích)
  ("train", [(từ, nhãn, loại)…], chú_thích)          nhãn bắt đầu bằng "?" = ô trống đang hỏi, "~" = toa bị gạch bỏ; từ "→" = mũi tên
  ("formula", [(tên|None, [(chữ, chú_nhỏ, loại) | "+"…])…], chú_thích)
  ("tree", câu_hỏi, [(điều_kiện, kết_quả, loại, ví_dụ)…], chú_thích)
  ("timeline", [(tên, ví_dụ, hình, dấu_hiệu)…], chú_thích)   hình: [("dot",x) ("ring",x) ("bar",x1,x2) ("arrow",x1,x2)], x ∈ [-1,1], 0 = bây giờ
  ("funnel", [(từ, phạm_vi, ví_dụ, màu)…], chú_thích)
  ("scale", [(phần_trăm, từ, ghi_chú)…], đầu_trái, đầu_phải, chú_thích)
  ("pair", (icon, từ, nghĩa, ví_dụ), (icon, từ, nghĩa, ví_dụ), chú_thích)
  ("chips", [(tiêu_đề, loại, [mục…])…], chú_thích)
  ("ex", câu, [4 phương án], chỉ_số_đúng, [bước…])
Bài tập tương tác (tasks) là dict, xem toeic.js. Câu Part 5: (câu, [đúng, sai, sai, sai], giải_thích, dịch).
"""
import hashlib, html, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))
V = '1'
POSN = {'n': 'Danh từ', 'v': 'Động từ', 'a': 'Tính từ', 'd': 'Trạng từ', 'p': 'Giới từ', 'c': 'Liên từ', 'r': 'Đại từ', 'x': 'Mạo từ · hạn định'}


def md(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r'\{([nvadpcrx]):(.+?)\}', r'<span class="pos pos-\1">\2</span>', s)
    s = re.sub(r'«(.+?)»', r'<span class="en">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'_{3,}', '<span class="bl"></span>', s)
    return s


def mdp5(s):  # câu Part 5: giữ ___ để JS vẽ chỗ trống
    s = re.sub(r'\{([nvadpcrx]):(.+?)\}', r'<span class="pos pos-\1">\2</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def deep(o, f=md):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [deep(x, f) for x in o]
    if isinstance(o, dict):
        return {k: (deep(v, mdp5) if k in ('q', 's') else deep(v, f)) for k, v in o.items()}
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
        elif k == 'wave':
            a, b = X(s[1]), X(s[2])
            pts = ' '.join(f'{a + i * (b - a) / 12:.1f},{15 + (5 if i % 2 else -5)}' for i in range(13))
            o.append(f'<polyline points="{pts}" fill="none" stroke="var(--p600)" stroke-width="3" stroke-linejoin="round"/>')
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
        rows = ['<div class="tl__axis"><span></span><div><span>← Quá khứ</span><span style="color:var(--o600)">Bây giờ</span><span>Tương lai →</span></div></div>']
        for name, ex, shapes, sig in b[1]:
            rows.append(f'<div class="tl__row"><div class="tl__name">{md(name)}<small>{md(ex)}</small></div>'
                        f'<div class="tl__track">{tl_svg(shapes)}</div><div class="tl__sig">{md(sig)}</div></div>')
        return fig(f'<div class="tl">{"".join(rows)}</div>', b[2])
    if k == 'funnel':
        n = len(b[1])
        lv = []
        for i, (w, d, ex, col) in enumerate(b[1]):
            width = 100 - i * (34 / max(1, n - 1))
            lv.append(f'<div class="funnel__lv" style="width:{width:.0f}%;background:{col}"><b>{md(w)}</b><span>{md(d)}<i>{md(ex)}</i></span></div>')
        return fig(f'<div class="funnel">{"".join(lv)}</div>', b[2])
    if k == 'scale':
        ms = ''.join(f'<div class="scale__m" style="left:{p}%"><b>{md(w)}</b><small>{md(nt)}</small></div>' for p, w, nt in b[1])
        return fig(f'<div class="scale">{ms}<div class="scale__bar"></div></div><div class="scale__ends"><span>{md(b[2])}</span><span>{md(b[3])}</span></div>', b[4])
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


def tail(scripts='', home='./', home_label='Về mục lục TOEIC Part 5', home_title='Mục lục'):
    return ('</div>\n' + RAIL.format(home=home, home_label=home_label, home_title=home_title)
            + f'\n</div>\n</div>\n{scripts}\n<script src="toeic.js?v={V}"></script>\n</body>\n</html>\n')


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)


def p5items(L):
    out = []
    for i, q in enumerate(L['p5']):
        s, opts, why, vn = q
        rnd = random.Random(int(hashlib.md5(s.encode()).hexdigest(), 16))
        order = list(range(4))
        rnd.shuffle(order)
        o = [opts[j] for j in order]
        out.append({'s': mdp5(s), 'o': [md(x) for x in o], 'a': order.index(0), 'why': md(why), 'vn': md(vn)})
    return out


def check(L):
    for q in L['p5']:
        assert len(q) == 4 and len(q[1]) == 4, (L['no'], q)
        assert '___' in q[0], (L['no'], q[0])
        assert len(set(q[1])) == 4, (L['no'], q[1])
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


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · TOEIC Part 5 · Nguyen Phan", desc=esc(L['lead']))]
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 5</a> · Dạng {L['no']}</span>
    <h1>{md(L['title'])}</h1>
    <p class="lead">{md(L['lead'])}</p>
    <ul class="meta">
      <li><span>Tần suất</span><b>{L['freq']}</b></li>
      <li><span>Thời gian</span><b>{L.get('time', 'khoảng 30 phút')}</b></li>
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
    <p>Làm các bài này trước để “ngấm” quy tắc, rồi mới sang phần trắc nghiệm kiểu đề thi bên dưới.</p>
    <div id="tasks"></div>
  </section>
''')
    parts.append(f'''
  <section class="card" id="luyen-tap">
    <h2><small>Luyện đề</small>{len(L['p5'])} câu kiểu Part 5</h2>
    <p>Chọn một đáp án, lời giải hiện ngay. Đề thật cho khoảng <strong>20 giây một câu</strong>: hãy để ý đồng hồ.</p>
    <div class="statbar" role="status"><span>Đúng <b id="st-right">0</b></span><span>Đã làm <b id="st-done">0</b></span><span>TB <b id="st-avg">–</b>/câu</span><span class="spacer"></span><span class="clock" id="st-time">0:00</span><button class="btn" id="p5-reset" type="button">Làm lại</button><div class="meter"><i id="st-meter"></i></div></div>
    <div class="p5" id="p5"></div>
    <p class="score" id="p5-end" aria-live="polite" style="font-weight:800;color:var(--p700)"></p>
  </section>
''')
    pl = f'<a href="{fname(prev)}">← Dạng {prev["no"]} · {md(prev["title"])}</a>' if prev else '<a href="./">← Mục lục</a>'
    nl = f'<a href="{fname(nxt)}">Dạng {nxt["no"]} · {md(nxt["title"])} →</a>' if nxt else '<a href="de-tong-hop.html">Làm đề tổng hợp →</a>'
    parts.append(f'  <nav class="pager" aria-label="Chuyển bài">{pl}{nl}</nav>\n'
                 '  <p class="foot">Câu hỏi do AI Claude soạn theo cấu trúc đề TOEIC Reading Part 5, không sao chép từ đề thi thật. Có góp ý xin gửi về <a href="mailto:thainguyenfan@gmail.com">thainguyenfan@gmail.com</a>.</p>\n')
    data = {'id': L['no'], 'tasks': deep(L.get('tasks', [])), 'p5': p5items(L)}
    parts.append(tail('<script>window.T5 = ' + json.dumps(data, ensure_ascii=False) + ';</script>'))
    return ''.join(parts)


GROUPS = [
    (1, 4, 'Nhóm 1', 'Từ loại', 'Nhóm “ăn điểm” nhất: 4 đáp án cùng gốc từ, chỉ cần nhìn vị trí chỗ trống. Chiếm khoảng 1/3 số câu Part 5.'),
    (5, 9, 'Nhóm 2', 'Động từ', 'Thì, chủ động hay bị động, hoà hợp chủ ngữ, to V hay V-ing, phân từ -ing/-ed.'),
    (10, 14, 'Nhóm 3', 'Từ nối', 'Giới từ, liên từ, trạng từ liên kết, đại từ quan hệ và cặp liên từ: nhìn sau chỗ trống là “cụm” hay “cả câu”.'),
    (15, 18, 'Nhóm 4', 'Cấu trúc hay ra', 'So sánh, lượng từ, câu điều kiện · đảo ngữ · giả định, và trạng từ đặc biệt.'),
    (19, 20, 'Nhóm 5', 'Từ vựng', 'Câu hỏi nghĩa: 4 từ cùng loại. Học theo cụm (collocation) thay vì học từ đơn lẻ.'),
]

STRATEGY = [
    ('tree', 'Nhìn 4 đáp án TRƯỚC khi đọc câu', [
        ('Cùng gốc, khác đuôi', 'Từ loại', 'n', '«succeed / success / successful / successfully»'),
        ('Cùng động từ, khác dạng', 'Thì · thể · V-ing', 'v', '«send / sent / is sending / will be sent»'),
        ('he / him / his / himself', 'Đại từ', 'r', 'nhìn vai trò trong câu'),
        ('Từ nối lẫn lộn', 'Giới từ / liên từ', 'c', '«despite / although / because of / so»'),
        ('Cùng loại, khác nghĩa', 'Từ vựng', 'x', 'phải đọc cả câu'),
    ], 'Ba loại đầu thường chỉ cần nhìn **2–3 từ quanh chỗ trống** là chọn được, mất 5–10 giây. Dành thời gian dư cho câu từ vựng.'),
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
    <h2><small>{kick} · Dạng {a}–{b}</small>{name}</h2>
    <p>{desc}</p>
    <div class="toc">{items}</div>
  </section>
''')
    n_q = sum(len(L['p5']) for L in all_l)
    n_t = sum(len(L.get('tasks', [])) for L in all_l)
    body = HEAD.format(title=f'TOEIC Part 5 theo dạng · {len(all_l)} dạng · Nguyen Phan',
                       desc=f'Luyện TOEIC Reading Part 5 theo {len(all_l)} dạng hay ra: hình minh hoạ dễ nhớ, bài tập kéo thả, thẻ lật, thử thách tốc độ, {n_q} câu kiểu đề thi có giải thích và đề tổng hợp tính giờ.')
    body += f'''  <header class="hero" data-bg="P5">
    <span class="kicker"><a href="../">Chia sẻ</a> · TOEIC Part 5</span>
    <h1>TOEIC Part 5 theo từng dạng</h1>
    <p class="lead">Part 5 có 30 câu điền vào chỗ trống, làm trong khoảng 10 phút. Ở đây mình chia các câu đó thành {len(all_l)} dạng hay ra. Mỗi dạng có hình minh hoạ để nhớ lâu, bài tập kéo thả để luyện tay và câu kiểu đề thi có lời giải.</p>
    <ul class="meta">
      <li><span>Số dạng</span><b>{len(all_l)} dạng · 5 nhóm</b></li>
      <li><span>Bài tương tác</span><b>{n_t} bài · 9 kiểu</b></li>
      <li><span>Câu kiểu đề</span><b>{n_q} câu có giải thích</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Chiến thuật</small>Đọc đáp án trước, đọc câu sau</h2>
    <p>Mỗi câu Part 5 chỉ có khoảng 20 giây. Đừng đọc câu từ đầu tới cuối ngay. Nhìn 4 đáp án trước để biết câu đang hỏi dạng gì:</p>
    {block(STRATEGY[0])}
    <h3>Bảng màu từ loại dùng trên mọi trang</h3>
    <p>Mỗi từ loại luôn mang một màu. Nhìn quen rồi, bạn sẽ “thấy màu” của chỗ trống trước khi kịp nghĩ.</p>
    {block(("legend",))}
  </section>

  <section class="card cta">
    <div><h2 style="font-size:20px"><small>Kiểm tra</small>Đề tổng hợp tính giờ</h2><p>Bốc ngẫu nhiên câu từ cả {len(all_l)} dạng, 20 giây một câu, chấm điểm và chỉ ra dạng bạn còn yếu.</p></div>
    <a class="btn btn--main" href="de-tong-hop.html" style="display:inline-flex;align-items:center;text-decoration:none">Vào làm đề →</a>
  </section>
'''
    body += ''.join(cards)
    body += '  <p class="foot">Câu hỏi do AI Claude soạn theo cấu trúc đề TOEIC Reading Part 5, không sao chép từ đề thi thật. Có góp ý xin gửi về <a href="mailto:thainguyenfan@gmail.com">thainguyenfan@gmail.com</a>. TOEIC là nhãn hiệu của ETS.</p>\n'
    body += tail(home='../', home_label='Về trang Chia sẻ', home_title='Chia sẻ')
    return body


def render_exam(all_l):
    bank = []
    for L in all_l:
        for q in p5items(L):
            q.update({'lid': L['no'], 'lno': L['no'], 'lt': plain(L['title']), 'href': fname(L)})
            bank.append(q)
    (OUT / 'bank.js').write_text('window.T5_BANK = ' + json.dumps(bank, ensure_ascii=False) + ';\n', encoding='utf-8')
    body = HEAD.format(title='Đề tổng hợp · TOEIC Part 5 · Nguyen Phan', desc='Đề TOEIC Part 5 tổng hợp, bốc ngẫu nhiên từ mọi dạng, tính giờ 20 giây một câu, chấm điểm và thống kê theo dạng.')
    body += f'''  <header class="hero" data-bg="⏱">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">TOEIC Part 5</a> · Đề tổng hợp</span>
    <h1>Đề tổng hợp tính giờ</h1>
    <p class="lead">Câu hỏi bốc ngẫu nhiên, trải đều {len(all_l)} dạng, mỗi lần làm là một đề mới. Đồng hồ cho 20 giây một câu, đúng nhịp đề thi thật. Bài chỉ chấm khi bạn nộp, giống phòng thi.</p>
    <ul class="meta"><li><span>Ngân hàng</span><b>{len(bank)} câu</b></li><li><span>Nhịp</span><b>20 giây / câu</b></li><li><span>Sau khi nộp</span><b>lời giải + thống kê theo dạng</b></li></ul>
  </header>

  <section class="card" id="exam">
    <div id="ex-setup">
      <h2><small>Chọn độ dài</small>Bạn muốn làm bao nhiêu câu?</h2>
      <div class="task__bar">
        <button class="btn" type="button" data-n="15">15 câu · 5 phút</button>
        <button class="btn btn--main" type="button" data-n="30">30 câu · 10 phút (như đề thật)</button>
        <button class="btn" type="button" data-n="45">45 câu · 15 phút</button>
      </div>
      <p id="ex-best"></p>
    </div>
    <div id="ex-run" hidden>
      <h2><small>Đang làm bài</small>Chọn đáp án rồi bấm Nộp bài</h2>
      <div class="statbar"><span>Đã chọn <b id="ex-count">0</b></span><span class="spacer"></span><span class="clock" id="ex-clock">10:00</span><button class="btn btn--main" id="ex-submit" type="button">Nộp bài</button><div class="meter"><i id="ex-meter"></i></div></div>
    </div>
    <div id="ex-result" class="result" hidden>
      <h2><small>Kết quả</small>Điểm của bạn</h2>
      <div class="result__big" id="ex-score"></div>
      <p id="ex-note"></p>
      <h3>Theo từng dạng (yếu nhất ở trên)</h3>
      <div class="bars" id="ex-bars"></div>
      <div class="task__bar"><button class="btn btn--main" id="ex-again" type="button">Làm đề mới</button></div>
      <h3>Lời giải từng câu</h3>
    </div>
    <div class="p5" id="ex-qs" hidden></div>
  </section>
  <nav class="pager" aria-label="Chuyển bài"><a href="./">← Mục lục</a><a href="{fname(all_l[0])}">Dạng 1 · {md(all_l[0]["title"])} →</a></nav>
  <p class="foot">Câu hỏi do AI Claude soạn theo cấu trúc đề TOEIC Reading Part 5, không sao chép từ đề thi thật. Có góp ý xin gửi về <a href="mailto:thainguyenfan@gmail.com">thainguyenfan@gmail.com</a>.</p>
'''
    body += tail(f'<script src="bank.js?v={V}"></script>')
    return body


def main():
    import importlib
    lessons = []
    for mod in ('lessons_1', 'lessons_2', 'lessons_3', 'lessons_4', 'lessons_5'):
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
    print(f'{len(lessons)} dạng · {sum(len(L["p5"]) for L in lessons)} câu Part 5 · {sum(len(L.get("tasks", [])) for L in lessons)} bài tương tác')


if __name__ == '__main__':
    main()
