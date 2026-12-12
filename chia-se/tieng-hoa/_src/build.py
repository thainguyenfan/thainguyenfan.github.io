#!/usr/bin/env python3
"""Sinh các bài Tiếng Hoa (bài 2–60) và trang mục lục từ dữ liệu trong lessons_*.py.

Bài 1 viết tay (bai-01-thanh-dieu.html); script chỉ sửa thanh chuyển bài và đường dẫn của nó.

Ký hiệu trong chuỗi:  «汉字»      → chữ Hán            ‹pīnyīn› → pinyin tô màu theo thanh
                      ⟨Hán-Việt⟩ → âm Hán-Việt        **đậm**  → <strong>

Khối nội dung (trong mỗi phần, khoá 'b'):
  ("p", md) ("tip", md) ("note", md) ("h3", md) ("list", [md, …])
  ("words", [(chữ, pinyin, hán_việt, nghĩa[, ghi_chú]), …])
  ("tbl", [tiêu đề…], [[md, …], …])          nút nghe đọc mọi «…» trong hàng
  ("lines", [(chữ, pinyin, nghĩa), …])
  ("dlg", tiêu_đề, [(người, chữ, pinyin, nghĩa), …])
  ("read", tiêu_đề, chữ, pinyin, nghĩa)       đoạn văn, xuống dòng = đoạn mới
  ("chars", [(chữ, pinyin, hán_việt, nghĩa, ghi_chú), …])   hoạt hình nét + tập viết
  ("game", tiêu_đề, hướng_dẫn)                trò luyện tai, dữ liệu ở L['game']
Câu hỏi: (hỏi, đáp_án, [sai…], giải_thích[, câu_để_nghe])
"""
import html, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))

ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>'

# ---------------- pinyin: tách âm tiết, tô màu theo thanh ----------------
TONED = {}
for base, marks in {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}.items():
    for t, ch in enumerate(marks, 1):
        TONED[ch] = (base, t)
        TONED[ch.upper()] = (base.upper(), t)

INITIALS = ['zh', 'ch', 'sh', 'b', 'p', 'm', 'f', 'd', 't', 'n', 'l', 'g', 'k', 'h', 'j', 'q', 'x', 'r', 'z', 'c', 's']
FINALS = ['a', 'o', 'e', 'i', 'u', 'ü', 'ai', 'ei', 'ao', 'ou', 'an', 'en', 'ang', 'eng', 'ong', 'ia', 'ie', 'iao', 'iu', 'ian',
          'in', 'iang', 'ing', 'iong', 'ua', 'uo', 'uai', 'ui', 'uan', 'un', 'uang', 'üe', 'üan', 'ün', 'ue']
ZERO = ['a', 'o', 'e', 'ai', 'ei', 'ao', 'ou', 'an', 'en', 'ang', 'eng', 'er', 'yi', 'ya', 'ye', 'yao', 'you', 'yan', 'yin', 'yang',
        'ying', 'yong', 'yu', 'yue', 'yuan', 'yun', 'wu', 'wa', 'wo', 'wai', 'wei', 'wan', 'wen', 'wang', 'weng', 'm', 'n', 'ng', 'hm']
SYL = set(ZERO) | {i + f for i in INITIALS for f in FINALS}


def strip_tone(s):
    out, tone = [], 0
    for ch in s:
        if ch in TONED:
            b, t = TONED[ch]
            out.append(b)
            tone = t
        else:
            out.append(ch)
    return ''.join(out), tone


def split_word(w):
    """Tách một từ pinyin (không dấu cách) thành các âm tiết; None nếu không tách được."""
    low = strip_tone(w)[0].lower().replace('v', 'ü')
    n = len(low)

    def go(i):
        if i == n:
            return []
        if low[i] == 'r' and i == n - 1 and i > 0:  # nhi hoá: nǎr, yīdiǎnr
            return [(i, n)]
        for j in range(min(n, i + 6), i, -1):
            seg = low[i:j]
            if seg in SYL and not (i > 0 and seg[0] in 'aoe'):
                rest = go(j)
                if rest is not None:
                    return [(i, j)] + rest
        return None

    r = go(0)
    return None if r is None else [w[a:b] for a, b in r]


def py(s):
    """Tô màu pinyin theo thanh. Giữ nguyên dấu câu và khoảng trắng."""
    def word(m):
        w = m.group(0)
        parts = split_word(w)
        if not parts:
            return html.escape(w)
        out, last = [], 0
        for p in parts:
            t = strip_tone(p)[1]
            if p == 'r' and out:
                t = last
            last = t
            out.append(f'<b class="t{t}">{html.escape(p)}</b>')
        return ''.join(out)
    return re.sub(r"[A-Za-zÀ-ɏüÜ]+", word, s)


# ---------------- định dạng chuỗi ----------------
def md(s):
    s = re.sub(r'«(.+?)»', r'<span class="zh" lang="zh-CN">\1</span>', s)
    s = re.sub(r'‹(.+?)›', lambda m: f'<span class="py">{py(m.group(1))}</span>', s)
    s = re.sub(r'⟨(.+?)⟩', r'<span class="hv">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def plain(s):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'[«»‹›⟨⟩*]', '', s)))
    return re.sub(r'\s+([,.!?])', r'\1', re.sub(r'\s+', ' ', t)).strip()


def esc(s):
    return html.escape(plain(s), quote=True)


def say_btn(text, label=None):
    return (f'<button class="say" type="button" data-say="{html.escape(text, quote=True)}" '
            f'aria-label="Nghe {html.escape(label or text, quote=True)}">{ICON}</button>')


def zh_of(s):
    return '，'.join(re.findall(r'«(.+?)»', s))


TOGGLES = ('<div class="toggles"><label><input type="checkbox" data-hide="hide-py"> Ẩn pinyin</label>'
           '<label><input type="checkbox" data-hide="hide-vn"> Ẩn bản dịch</label></div>')


def block(b, L):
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
            w = list(w) + [''] * (5 - len(w))
            zh, p, hv, vn, note = w[:5]
            out.append(
                f'<div class="wd">{say_btn(zh)}<span class="wd__id" lang="zh-CN">{zh}</span>'
                f'<span class="wd__py">{py(p)}</span>'
                + (f'<span class="wd__hv">{md(hv)}</span>' if hv else '')
                + f'<span class="wd__vn">{md(vn)}</span>'
                + (f'<span class="wd__note">{md(note)}</span>' if note else '')
                + '</div>')
        return '<div class="words">' + ''.join(out) + '</div>'
    if k == 'tbl':
        head, rows = b[1], b[2]
        th = ''.join(f'<th>{md(h)}</th>' for h in head) + '<th></th>'
        trs = []
        for r in rows:
            z = zh_of(''.join(r))
            trs.append('<tr>' + ''.join(f'<td>{md(c)}</td>' for c in r) + f'<td>{say_btn(z) if z else ""}</td></tr>')
        return f'<div class="tblwrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
    if k == 'lines':
        out = []
        for zh, p, vn in b[1]:
            out.append(f'<div class="ln"><div class="ln__t"><div class="ln__id" lang="zh-CN">{zh}</div>'
                       f'<div class="ln__py">{html.escape(p)}</div><div class="ln__vn">{md(vn)}</div></div>'
                       f'<div class="btns">{say_btn(zh)}</div></div>')
        return '<div class="lines">' + ''.join(out) + '</div>'
    if k == 'dlg':
        title, rows = b[1], b[2]
        allt = ''.join(r[1] for r in rows)
        out, whos = [], []
        for who, zh, p, vn in rows:
            if who not in whos:
                whos.append(who)
            cls = ' dl--b' if whos.index(who) % 2 else ''
            out.append(f'<div class="dl{cls}"><span class="dl__who">{html.escape(who)}</span><div class="dl__t">'
                       f'<div class="dl__id" lang="zh-CN">{zh}</div><div class="dl__py">{html.escape(p)}</div>'
                       f'<div class="dl__vn">{md(vn)}</div></div>{say_btn(zh)}</div>')
        return (TOGGLES + f'<div class="dlg"><div class="dlg__bar"><span>Hội thoại · {html.escape(title)}</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(allt, quote=True)}">{ICON} Nghe cả bài</button></div>'
                + ''.join(out) + '</div>')
    if k == 'read':
        title, zh, p, vn = b[1:5]
        zp = ''.join(f'<p lang="zh-CN">{x}</p>' for x in zh.strip().split('\n'))
        pp = ''.join(f'<p>{html.escape(x)}</p>' for x in p.strip().split('\n'))
        vp = ''.join(f'<p>{md(x)}</p>' for x in vn.strip().split('\n'))
        return (TOGGLES + f'<div class="reading"><div class="reading__bar"><span>Bài đọc · {html.escape(title)}</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(zh.replace(chr(10), ""), quote=True)}">{ICON} Nghe</button></div>'
                f'<div class="reading__zh">{zp}</div><div class="reading__py">{pp}</div>'
                f'<details class="reading__vn"><summary>Xem bản dịch</summary><div>{vp}</div></details></div>')
    if k == 'chars':
        out = []
        for ch, p, hv, vn, note in b[1]:
            out.append(
                f'<div class="ch"><div class="ch__pad" data-char="{ch}" lang="zh-CN"><span class="ch__fb">{ch}</span></div>'
                f'<div class="ch__info"><div class="ch__top"><span class="ch__py">{py(p)}</span>{say_btn(ch)}</div>'
                f'<div class="ch__hv">{md(hv)}</div><div class="ch__vn">{md(vn)}</div>'
                f'<div class="ch__note">{md(note)}</div>'
                f'<div class="ch__btns"><button type="button" class="ch__btn" data-act="anim">Xem thứ tự nét</button>'
                f'<button type="button" class="ch__btn" data-act="quiz">Tập viết</button></div></div></div>')
        return '<div class="chars">' + ''.join(out) + '</div>'
    if k == 'game':
        return (f'<p>{md(b[2])}</p><div class="game" id="tone-game"><button class="game__play" type="button">{ICON} Nghe một chữ</button>'
                '<div class="game__opts"></div><p class="game__msg" aria-live="polite"></p><p class="game__stat"></p></div>')
    raise ValueError(k)


THEME_BTNS = '''<aside class="rail" aria-label="Giao diện"><div class="rail__in">
  <a class="theme-btn" href="{home}" aria-label="{home_label}" title="Mục lục"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></a>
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Literata:opsz,wght@7..72,400;7..72,600;7..72,700;7..72,800&family=Noto+Serif+SC:wght@500;700&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="zh.css?v=2">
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
    <span class="warn" id="voice-warn" hidden>Máy chưa có giọng tiếng Hoa. Thử Chrome, hoặc cài giọng “Chinese (China)” trong phần cài đặt giọng nói của máy.</span>
  </div>
'''

TAIL = '''</div>
{rail}
</div>
</div>
{scripts}
<script src="zh.js?v=2"></script>
</body>
</html>
'''

FOOT = '  <p class="foot">Giọng đọc dùng bộ đọc văn bản có sẵn trong trình duyệt của bạn (tiếng Hoa phổ thông, zh-CN). Hoạt hình nét chữ dùng thư viện Hanzi Writer và dữ liệu Make Me a Hanzi.</p>\n'


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · Tiếng Hoa · Nguyen Phan", desc=esc(L['lead']))]
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', L['title'][0]))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">Tiếng Hoa</a> · Bài {L['no']}</span>
    <h1>{md(L['title'])}</h1>
    <p class="lead">{md(L['lead'])}</p>
    <ul class="meta">
      <li><span>Trình độ</span><b>{L['level']} · Bài {L['no']}/60</b></li>
      <li><span>Thời gian</span><b>{L.get('time', 'khoảng 45 phút')}</b></li>
      <li><span>Bạn sẽ</span><b>{md(L['goal'])}</b></li>
    </ul>
  </header>
''')
    parts.append(VOICEBAR)
    has_chars = False
    for i, s in enumerate(L['secs']):
        kick = s.get('k', f'Phần {i + 1}')
        has_chars = has_chars or any(b[0] == 'chars' for b in s['b'])
        body = '\n    '.join(block(b, L) for b in s['b'])
        parts.append(f'''
  <section class="card"{f' id="{s["id"]}"' if s.get('id') else ''}>
    <h2><small>{kick}</small>{md(s['h'])}</h2>
    {body}
  </section>
''')
    quiz = []
    for q in L.get('quiz', []):
        items = []
        for it in q['items']:
            ask, ans, wrong, why = it[:4]
            cl = lambda x: re.sub(r'[«»‹›⟨⟩]', '', x).replace('**', '')
            d = {'ask': md(ask), 'opts': [cl(ans)] + [cl(w) for w in wrong], 'ans': cl(ans), 'why': plain(why)}
            if len(it) > 4:
                d['say'] = it[4]
            items.append(d)
        blk = {'title': q['title'], 'items': items}
        for key in ('hint', 'zhw', 'keep'):
            if q.get(key):
                blk[key] = q[key]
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
    parts.append(f'  <nav class="pager" aria-label="Chuyển bài">{pl}{nl}</nav>\n' + FOOT)
    scripts = []
    if quiz:
        scripts.append('<script>window.ZH_QUIZ = ' + json.dumps(quiz, ensure_ascii=False) + ';</script>')
    if L.get('game'):
        scripts.append('<script>window.ZH_GAME = ' + json.dumps(L['game'], ensure_ascii=False) + ';</script>')
    if has_chars:
        scripts.append('<script src="https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.2/dist/hanzi-writer.min.js" defer></script>')
    parts.append(TAIL.format(rail=THEME_BTNS.format(home='./', home_label='Về mục lục Tiếng Hoa'), scripts='\n'.join(scripts)))
    return ''.join(parts)


PHASES = [
    (1, 6, 'Chặng 0 · Nhập môn', 'Âm và chữ', 'Thanh điệu, phụ âm, vần, biến điệu, cách viết pinyin, nét và bộ thủ. Học xong bạn đọc được mọi âm tiết pinyin.'),
    (7, 24, 'Chặng 1 · HSK 1', 'Nền móng', 'Chào hỏi, gia đình, số đếm, ngày giờ, tiền, ăn uống, nơi chốn. Khoảng 150 từ, đủ để tự giới thiệu và hỏi đáp đơn giản.'),
    (25, 42, 'Chặng 2 · HSK 2', 'Đời sống', '了, 过, 着, so sánh, bổ ngữ trình độ, mua sắm, hỏi đường, đi khám, du lịch. Tổng khoảng 300 từ.'),
    (43, 60, 'Chặng 3 · HSK 3', 'Sơ trung cấp', 'Bổ ngữ kết quả, xu hướng, khả năng, câu 把 và 被, câu phức, tin nhắn, thành ngữ, văn hoá, truyện ngụ ngôn. Tổng khoảng 600 từ.'),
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
    body = HEAD.format(title='Tiếng Hoa cho người Việt · 60 bài · Nguyen Phan',
                       desc='60 bài tiếng Hoa phổ thông cho người Việt, từ thanh điệu tới trình độ sơ trung cấp (HSK 3). Có pinyin, âm Hán-Việt, giọng đọc, hoạt hình nét chữ, hội thoại và bài tự kiểm tra.')
    body += '''  <header class="hero" data-bg="中文">
    <span class="kicker"><a href="../">Chia sẻ</a> · Tiếng Hoa</span>
    <h1>Tiếng Hoa cho người Việt</h1>
    <p class="lead">60 bài tiếng Hoa phổ thông, chữ giản thể, đi từ bốn thanh điệu tới trình độ sơ trung cấp. Mỗi từ có pinyin và âm Hán-Việt, vì người Việt đã biết sẵn một nửa số từ mà không hay.</p>
    <ul class="meta">
      <li><span>Số bài</span><b>60 bài · 4 chặng</b></li>
      <li><span>Mỗi bài</span><b>khoảng 45 phút</b></li>
      <li><span>Đích đến</span><b>HSK 3 · ~600 từ</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Cách học</small>Ba bài một tuần, năm tháng là xong</h2>
    <ul class="dots">
      <li>Mỗi từ có <strong>nút nghe</strong>. Hãy nhại theo thành tiếng, chú ý thanh điệu, đừng chỉ đọc thầm.</li>
      <li>Gặp từ mới, tra <strong>âm Hán-Việt</strong> trước rồi đoán thanh theo mẹo ở Bài 1, sau đó bấm nghe để kiểm tra.</li>
      <li>Từ Bài 7, mỗi bài có 4 chữ để <strong>tập viết</strong> theo đúng thứ tự nét. Viết tay giúp nhớ mặt chữ lâu hơn nhiều.</li>
      <li>Làm phần <strong>Tự kiểm tra</strong> cuối bài. Mỗi chặng có các bài ôn tập, đừng bỏ qua.</li>
    </ul>
  </section>
'''
    body += ''.join(cards)
    body += FOOT
    body += TAIL.format(rail=THEME_BTNS.format(home='../', home_label='Về trang Chia sẻ'), scripts='')
    return body


def main():
    import importlib
    lessons = []
    for mod in ('lessons_0', 'lessons_1a', 'lessons_1b', 'lessons_2a', 'lessons_2b', 'lessons_3a', 'lessons_3b'):
        try:
            lessons += importlib.import_module(mod).LESSONS
        except ModuleNotFoundError:
            pass
    lessons.sort(key=lambda L: L['no'])
    first = {'no': 1, 'slug': 'thanh-dieu', 'title': 'Bốn thanh điệu', 'goal': 'nghe và đọc đúng 4 thanh'}
    all_l = [first] + lessons
    nos = [L['no'] for L in all_l]
    assert nos == list(range(1, len(all_l) + 1)), nos
    for i, L in enumerate(all_l):
        if L['no'] == 1:
            continue
        nxt = all_l[i + 1] if i + 1 < len(all_l) else None
        (OUT / fname(L)).write_text(render(L, all_l[i - 1], nxt), encoding='utf-8')
    (OUT / 'index.html').write_text(render_index(all_l), encoding='utf-8')
    # Bài 1 viết tay: sửa thanh chuyển bài và đường dẫn về mục lục
    b1 = OUT / fname(first)
    s = b1.read_text(encoding='utf-8')
    if len(all_l) > 1:
        s = re.sub(r'<nav class="pager".*?</nav>',
                   f'<nav class="pager" aria-label="Chuyển bài"><a href="./">← Mục lục</a><a href="{fname(all_l[1])}">Bài 2 · {all_l[1]["title"]} →</a></nav>',
                   s, flags=re.S)
        s = s.replace('<a href="../">Chia sẻ</a> · Tiếng Hoa · Bài 1', '<a href="../">Chia sẻ</a> · <a href="./">Tiếng Hoa</a> · Bài 1')
        s = s.replace('<a class="theme-btn" href="../" aria-label="Về trang Chia sẻ" title="Chia sẻ">',
                      '<a class="theme-btn" href="./" aria-label="Về mục lục Tiếng Hoa" title="Mục lục">')
        s = s.replace('zh.css?v=1', 'zh.css?v=2').replace('zh.js?v=1', 'zh.js?v=2')
        b1.write_text(s, encoding='utf-8')
    # kiểm tra pinyin không tách được
    bad = set()
    for L in lessons:
        for s_ in L['secs']:
            for b in s_['b']:
                if b[0] == 'words':
                    for w in b[1]:
                        for tok in re.findall(r"[A-Za-zÀ-ɏüÜ]+", w[1]):
                            if not split_word(tok):
                                bad.add((L['no'], tok))
    if bad:
        print('Pinyin không tách được:', sorted(bad))
    print(f'{len(lessons)} bài + mục lục')


if __name__ == '__main__':
    main()
