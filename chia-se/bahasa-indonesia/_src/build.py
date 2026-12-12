#!/usr/bin/env python3
"""Sinh các bài Bahasa Indonesia (bài 2–40) và trang mục lục từ dữ liệu trong lessons_*.py.

Bài 1 viết tay (bai-01-chu-cai-va-phat-am.html); script chỉ sửa thanh chuyển bài của nó.

Ký hiệu trong chuỗi:  «từ Indonesia»  → <span class="id" lang="id">…</span>
                      **đậm**         → <strong>…</strong>

Khối nội dung (trong mỗi phần):
  ("p", html) ("tip", html) ("note", html) ("h3", text) ("list", [html, …])
  ("words", [(id, nghĩa, ghi_chú, đọc≈), …])      ghi_chú, đọc≈ có thể bỏ
  ("tbl", [tiêu đề…], [[id, …], …])               cột đầu đọc to được
  ("lines", [(id, nghĩa), …])                      câu mẫu
  ("dlg", [(người nói, id, nghĩa), …])            hội thoại, có nút nghe cả bài
  ("read", id_đoạn_văn, nghĩa_đoạn_văn)            đoạn đọc hiểu
Câu hỏi ôn tập: (hỏi, đáp_án, [phương án sai], giải thích) hoặc thêm phần tử thứ 5 = câu để nghe.
"""
import html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))

ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>'


def md(s):
    s = re.sub(r'«(.+?)»', r'<span class="id" lang="id">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def plain(s):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'[«»*]', '', s)))
    return re.sub(r'\s+([,.!?])', r'\1', re.sub(r'\s+', ' ', t)).strip()


def say_btn(text, label=None):
    t = html.escape(plain(text), quote=True)
    return f'<button class="say" type="button" data-say="{t}" aria-label="Nghe {html.escape(label or plain(text), quote=True)}">{ICON}</button>'


def block(b):
    k = b[0]
    if k == 'p':
        return f'<p>{md(b[1])}</p>'
    if k == 'tip':
        return f'<p class="tip">{md(b[1])}</p>'
    if k == 'note':
        return f'<p class="note">{md(b[1])}</p>'
    if k == 'h3':
        return f'<h3>{md(b[1])}</h3>'
    if k == 'list':
        return '<ul class="dots">' + ''.join(f'<li>{md(x)}</li>' for x in b[1]) + '</ul>'
    if k == 'words':
        out = []
        for w in b[1]:
            w = list(w) + [''] * (4 - len(w))
            idw, vn, note, rd = w[:4]
            out.append(
                f'<div class="wd">{say_btn(idw)}<span class="wd__id" lang="id">{md(idw)}</span>'
                + (f'<span class="wd__rd">≈ {md(rd)}</span>' if rd else '')
                + f'<span class="wd__vn">{md(vn)}</span>'
                + (f'<span class="wd__note">{md(note)}</span>' if note else '')
                + '</div>')
        return '<div class="words">' + ''.join(out) + '</div>'
    if k == 'tbl':
        head, rows = b[1], b[2]
        th = ''.join(f'<th>{h}</th>' for h in head) + '<th></th>'
        trs = []
        for r in rows:
            cells = [f'<td><span class="id" lang="id">{md(r[0])}</span></td>'] + [f'<td>{md(c)}</td>' for c in r[1:]]
            trs.append('<tr>' + ''.join(cells) + f'<td>{say_btn(r[0])}</td></tr>')
        return f'<div class="tblwrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
    if k == 'lines':
        out = []
        for idl, vn in b[1]:
            out.append(f'<div class="ln"><div class="ln__t"><div class="ln__id" lang="id">{md(idl)}</div>'
                       f'<div class="ln__vn">{md(vn)}</div></div><div class="btns">{say_btn(idl)}</div></div>')
        return '<div class="lines">' + ''.join(out) + '</div>'
    if k == 'dlg':
        allt = ' '.join(plain(x[1]) for x in b[1])
        out, whos = [], []
        for who, idl, vn in b[1]:
            if who not in whos:
                whos.append(who)
            cls = ' dl--b' if whos.index(who) % 2 else ''
            out.append(f'<div class="dl{cls}"><span class="dl__who">{html.escape(who)}</span><div class="dl__t">'
                       f'<div class="dl__id" lang="id">{md(idl)}</div><div class="dl__vn">{md(vn)}</div></div>{say_btn(idl)}</div>')
        return (f'<div class="dlg"><div class="dlg__bar"><span>Hội thoại</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(allt, quote=True)}">{ICON} Nghe cả bài</button></div>'
                + ''.join(out) + '</div>')
    if k == 'read':
        return (f'<div class="reading"><div class="reading__bar"><span>Bài đọc</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(plain(b[1]), quote=True)}">{ICON} Nghe</button></div>'
                f'<div class="reading__id" lang="id">{md(b[1])}</div>'
                f'<details class="reading__vn"><summary>Xem bản dịch</summary><div>{md(b[2])}</div></details></div>')
    raise ValueError(k)


THEME_BTNS = '''<aside class="rail" aria-label="Giao diện"><div class="rail__in">
  <a class="theme-btn" href="./" aria-label="Về mục lục Bahasa Indonesia" title="Mục lục"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></a>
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Literata:opsz,wght@7..72,400;7..72,600;7..72,700;7..72,800&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="bahasa.css?v=2">
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-say" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></symbol></svg>
<div class="wrap">
<div class="row">
<div class="main">
'''

VOICEBAR = '''  <div class="voicebar" role="region" aria-label="Giọng đọc">
    <span>Giọng đọc: <b id="voice-name">đang tìm…</b></span>
    <label><input type="checkbox" id="slow"> Đọc chậm</label>
    <span class="spacer"></span>
    <span class="warn" id="voice-warn" hidden>Máy chưa có giọng tiếng Indonesia. Thử Chrome, hoặc cài giọng “Indonesian” trong phần cài đặt giọng nói của máy.</span>
  </div>
'''

TAIL = '''</div>
''' + THEME_BTNS + '''
</div>
</div>
{scripts}
<script src="bahasa.js?v=2"></script>
</body>
</html>
'''


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · Bahasa Indonesia · Nguyen Phan",
                         desc=esc(L['lead']))]
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">Bahasa Indonesia</a> · Bài {L['no']}</span>
    <h1>{md(L['title'])}</h1>
    <p class="lead">{md(L['lead'])}</p>
    <ul class="meta">
      <li><span>Trình độ</span><b>{L['level']}</b></li>
      <li><span>Thời gian</span><b>{L.get('time', 'khoảng 45 phút')}</b></li>
      <li><span>Bạn sẽ</span><b>{md(L['goal'])}</b></li>
    </ul>
  </header>
''')
    parts.append(VOICEBAR)
    for i, s in enumerate(L['secs']):
        kick = s.get('k', f'Phần {i + 1}')
        body = '\n    '.join(block(b) for b in s['b'])
        parts.append(f'''
  <section class="card">
    <h2><small>{kick}</small>{md(s['h'])}</h2>
    {body}
  </section>
''')
    quiz = []
    for q in L['quiz']:
        items = []
        for it in q['items']:
            ask, ans, wrong, why = it[:4]
            d = {'ask': md(ask), 'opts': [ans] + list(wrong), 'ans': ans, 'why': plain(why)}
            if len(it) > 4:
                d['say'] = it[4]
            items.append(d)
        blk = {'title': q['title'], 'items': items}
        if q.get('hint'):
            blk['hint'] = q['hint']
        if q.get('idw'):
            blk['idw'] = True
        quiz.append(blk)
    if quiz:
        parts.append('''
  <section class="card" id="on-tap">
    <h2><small>Ôn tập</small>Tự kiểm tra</h2>
    <div id="quiz"></div>
    <p class="score" id="score" aria-live="polite"></p>
  </section>
''')
    pl = f'<a href="{fname(prev)}">← Bài {prev["no"]} · {md(prev["title"])}</a>' if prev else '<a href="./">← Mục lục</a>'
    nl = f'<a href="{fname(nxt)}">Bài {nxt["no"]} · {md(nxt["title"])} →</a>' if nxt else '<a href="./">Về mục lục →</a>'
    parts.append(f'''  <nav class="pager" aria-label="Chuyển bài">{pl}{nl}</nav>
  <p class="foot">Giọng đọc dùng bộ đọc văn bản có sẵn trong trình duyệt của bạn (tiếng Indonesia, id-ID).</p>
''')
    scripts = '<script>window.BI_QUIZ = ' + json.dumps(quiz, ensure_ascii=False) + ';</script>' if quiz else ''
    parts.append(TAIL.format(scripts=scripts))
    return ''.join(parts)


PHASES = [
    (1, 10, 'Chặng 1 · A1', 'Nền móng', 'Phát âm, chào hỏi, xưng hô, số đếm, câu hỏi, thời gian. Học xong bạn tự giới thiệu được.'),
    (11, 20, 'Chặng 2 · A2', 'Đời sống', 'Ăn uống, mua sắm, hỏi đường, sức khoẻ, thời tiết, so sánh. Học xong bạn đọc được một đoạn văn ngắn.'),
    (21, 32, 'Chặng 3 · B1', 'Phụ tố', 'Cửa ải duy nhất của ngữ pháp Indonesia: ber-, me-, di-, ter-, -kan, -i, pe-an, ke-an, và tiếng lóng Jakarta.'),
    (33, 40, 'Chặng 4 · B1', 'Đọc và văn hoá', 'Tin nhắn, báo, tục ngữ, truyện dân gian, pantun, từ mượn. Kết thúc bằng một bài đọc dài.'),
]


def render_index(all_lessons):
    cards = []
    for a, b, kick, name, desc in PHASES:
        items = ''.join(
            f'<a class="toc__it" href="{fname(L)}"><span class="toc__no">{L["no"]:02d}</span>'
            f'<span><b>{md(L["title"])}</b><small>{md(L["goal"])}</small></span></a>'
            for L in all_lessons if a <= L['no'] <= b)
        cards.append(f'''
  <section class="card">
    <h2><small>{kick} · Bài {a}–{b}</small>{name}</h2>
    <p>{desc}</p>
    <div class="toc">{items}</div>
  </section>
''')
    body = HEAD.format(title='Bahasa Indonesia cho người Việt · 40 bài · Nguyen Phan',
                       desc='40 bài học tiếng Indonesia cho người Việt, từ bảng chữ cái tới đọc báo và truyện dân gian. Có giọng đọc, hội thoại và bài tự kiểm tra.')
    body += '''  <header class="hero" data-bg="ID">
    <span class="kicker"><a href="../">Chia sẻ</a> · Bahasa Indonesia</span>
    <h1>Bahasa Indonesia cho người Việt</h1>
    <p class="lead">Chữ Latin, đọc sao viết vậy, không thanh điệu, không chia động từ. 40 bài, đi từ bảng chữ cái tới đọc báo và truyện dân gian, tương đương trình độ B1 về đọc.</p>
    <ul class="meta">
      <li><span>Số bài</span><b>40 bài · 4 chặng</b></li>
      <li><span>Mỗi bài</span><b>khoảng 45 phút</b></li>
      <li><span>Đích đến</span><b>đọc B1 · nói A2+</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Cách học</small>Ba bài một tuần, bốn tháng là xong</h2>
    <ul class="dots">
      <li>Mỗi bài có <strong>nút nghe</strong> cho từng từ và từng câu. Hãy đọc to theo, đừng chỉ đọc thầm.</li>
      <li>Làm phần <strong>Tự kiểm tra</strong> cuối bài. Sai câu nào thì đọc lại phần đó.</li>
      <li>Bài web giúp bạn <strong>đọc</strong> tốt. Để <strong>nói</strong> được, hãy nghe thêm: podcast, vlog, phim Indonesia có phụ đề.</li>
    </ul>
  </section>
'''
    body += ''.join(cards)
    body += '  <p class="foot">Giọng đọc dùng bộ đọc văn bản có sẵn trong trình duyệt của bạn (tiếng Indonesia, id-ID).</p>\n'
    body += TAIL.format(scripts='').replace('href="./" aria-label="Về mục lục Bahasa Indonesia" title="Mục lục"', 'href="../" aria-label="Về trang Chia sẻ" title="Chia sẻ"')
    return body


def main():
    import importlib
    lessons = []
    for mod in ('lessons_a1', 'lessons_a2', 'lessons_b1a', 'lessons_b1b'):
        try:
            lessons += importlib.import_module(mod).LESSONS
        except ModuleNotFoundError:
            pass
    lessons.sort(key=lambda L: L['no'])
    first = {'no': 1, 'slug': 'chu-cai-va-phat-am', 'title': 'Chữ cái và phát âm', 'goal': 'đọc to được mọi chữ'}
    all_l = [first] + lessons
    for i, L in enumerate(all_l):
        if L['no'] == 1:
            continue
        prev = all_l[i - 1]
        nxt = all_l[i + 1] if i + 1 < len(all_l) else None
        (OUT / fname(L)).write_text(render(L, prev, nxt), encoding='utf-8')
    (OUT / 'index.html').write_text(render_index(all_l), encoding='utf-8')
    # thanh chuyển bài của Bài 1
    b1 = OUT / fname(first)
    s = b1.read_text(encoding='utf-8')
    if len(all_l) > 1:
        s = re.sub(r'<nav class="pager".*?</nav>',
                   f'<nav class="pager" aria-label="Chuyển bài"><a href="./">← Mục lục</a><a href="{fname(all_l[1])}">Bài 2 · {all_l[1]["title"]} →</a></nav>',
                   s, flags=re.S)
        s = s.replace('<a href="../">Chia sẻ</a> · Bahasa Indonesia · Bài 1', '<a href="../">Chia sẻ</a> · <a href="./">Bahasa Indonesia</a> · Bài 1')
        s = s.replace('<a class="theme-btn" href="../" aria-label="Về trang Chia sẻ" title="Chia sẻ">', '<a class="theme-btn" href="./" aria-label="Về mục lục Bahasa Indonesia" title="Mục lục">')
        b1.write_text(s, encoding='utf-8')
    print(f'{len(lessons)} bài + mục lục')


if __name__ == '__main__':
    main()
