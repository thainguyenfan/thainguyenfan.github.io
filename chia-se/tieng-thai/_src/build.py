#!/usr/bin/env python3
"""Sinh các bài Tiếng Thái và trang mục lục từ dữ liệu trong lessons_*.py.

Ký hiệu trong chuỗi:  «chữ Thái»     → <span class="th" lang="th">…</span>
                      ‹phiên âm›     → phiên âm, mỗi âm tiết tô màu theo thanh
                      **đậm**        → <strong>…</strong>

Phiên âm (kiểu Paiboon, phụ âm bật hơi viết kh/th/ph):
  không dấu = thanh ngang · à = thấp · â = xuống · á = cao · ǎ = lên
Thanh được nhận ra tự động từ dấu trên nguyên âm, nên chỉ cần gõ đúng phiên âm.

Khối nội dung (trong mỗi phần):
  ("p", html) ("tip", html) ("note", html) ("h3", text) ("list", [html, …]) ("html", raw)
  ("words", [(thái, phiên_âm, nghĩa, ghi_chú), …])     ghi_chú có thể bỏ
  ("tbl", [tiêu đề…], [[ô, …], …], cột_đọc)            cột_đọc: chỉ số cột chứa chữ Thái để nút nghe đọc (mặc định 0)
  ("lines", [(thái, phiên_âm, nghĩa), …])
  ("dlg", tiêu_đề, [(người nói, thái, phiên_âm, nghĩa), …])
  ("read", thái, phiên_âm, nghĩa)
  ("facts", [(tiêu_đề, html), …])
  ("contour",)                                           sơ đồ 5 thanh
  ("tones", [(thái, phiên_âm, nghĩa), …])               5 thẻ bấm nghe, theo thứ tự ngang-thấp-xuống-cao-lên
  ("cmp", [html × 5])                                    so với thanh tiếng Việt
  ("anatomy", thái, phiên_âm, nghĩa, [(mảnh, vai_trò, kiểu), …], giải_thích)
                                                         kiểu: c phụ âm · v nguyên âm · s câm · t dấu thanh
  ("game", hướng_dẫn)                                    trò luyện tai, dữ liệu ở L['game']
Câu hỏi: (hỏi, đáp_án, [sai…], giải_thích[, câu_để_nghe])
"""
import html, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))

ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>'

# ---------------- thanh điệu ----------------
# (mã, tên Việt, tên Thái, phiên âm tên, các bậc cao độ, số Chao, dấu phiên âm)
TONES = [
    ('m', 'Thanh ngang', 'สามัญ', 'sǎa-man', [3, 3], '33', 'không dấu'),
    ('l', 'Thanh thấp', 'เอก', 'èek', [2, 1], '21', 'à'),
    ('f', 'Thanh xuống', 'โท', 'thoo', [5, 1], '51', 'â'),
    ('h', 'Thanh cao', 'ตรี', 'trii', [4, 5], '45', 'á'),
    ('r', 'Thanh lên', 'จัตวา', 'jàt-tà-waa', [2, 1, 4], '214', 'ǎ'),
]
CLS = {'m': 'Lớp trung', 'h': 'Lớp cao', 'l': 'Lớp thấp'}
MARK = {'̀': 'l', '̂': 'f', '́': 'h', '̌': 'r'}


def tone_of(syl):
    for ch in unicodedata.normalize('NFD', syl):
        if ch in MARK:
            return MARK[ch]
    return 'm'


def rom(s):
    """Tô màu từng âm tiết của phiên âm."""
    out = []
    for part in re.split(r'([\s\-–/,.!?()…]+)', s):
        if not part or re.fullmatch(r'[\s\-–/,.!?()…]+', part):
            out.append(html.escape(part))
        else:
            out.append(f'<i class="t-{tone_of(part)}">{html.escape(part)}</i>')
    return '<span class="rm">' + ''.join(out) + '</span>'


def md(s):
    s = re.sub(r'«(.+?)»', r'<span class="th" lang="th">\1</span>', s)
    s = re.sub(r'‹(.+?)›', lambda m: rom(m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def plain(s):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'[«»*]', '', re.sub(r'‹.*?›', '', s))))
    return re.sub(r'\s+([,.!?])', r'\1', re.sub(r'\s+', ' ', t)).strip()


def thai_only(s):
    """Chỉ giữ chữ Thái (và khoảng trắng) để đưa cho giọng đọc."""
    s = plain(s)
    parts = re.findall(r'[฀-๿]+', s)
    return ' '.join(parts) if parts else s


def say_btn(text, label=None):
    t = html.escape(thai_only(text), quote=True)
    return f'<button class="say" type="button" data-say="{t}" aria-label="Nghe {html.escape(label or thai_only(text), quote=True)}">{ICON}</button>'


def contour_path(lv, x0, w):
    y = lambda l: 30 + (5 - l) * 40
    n = len(lv) - 1
    pts = [(x0 + w * i / n, y(l)) for i, l in enumerate(lv)]
    d = f'M{pts[0][0]:.0f} {pts[0][1]:.0f}' + ''.join(f'L{x:.0f} {yy:.0f}' for x, yy in pts[1:])
    return d


def mini_svg(lv):
    y = lambda l: 4 + (5 - l) * 6.5
    n = len(lv) - 1
    d = 'M' + 'L'.join(f'{6 + 42 * i / n:.0f} {y(l):.0f}' for i, l in enumerate(lv))
    return f'<svg viewBox="0 0 54 34" aria-hidden="true"><path d="{d}"/></svg>'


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
    if k == 'html':
        return b[1]
    if k == 'list':
        return '<ul class="dots">' + ''.join(f'<li>{md(x)}</li>' for x in b[1]) + '</ul>'
    if k == 'words':
        out = []
        for w in b[1]:
            w = list(w) + [''] * (4 - len(w))
            th, rm, vn, note = w[:4]
            out.append(
                f'<div class="wd">{say_btn(th)}<span class="wd__th" lang="th">{html.escape(th)}</span>'
                f'<span class="wd__rm">{rom(rm)}</span>'
                f'<span class="wd__vn">{md(vn)}</span>'
                + (f'<span class="wd__note">{md(note)}</span>' if note else '')
                + '</div>')
        return '<div class="words">' + ''.join(out) + '</div>'
    if k == 'tbl':
        head, rows = b[1], b[2]
        col = b[3] if len(b) > 3 else 0
        th = ''.join(f'<th>{md(h)}</th>' for h in head) + '<th></th>'
        trs = []
        for r in rows:
            cells = ''.join(f'<td>{md(c)}</td>' for c in r)
            btn = say_btn(r[col]) if re.search('[\u0E00-\u0E7F]', r[col]) else ''
            trs.append(f'<tr>{cells}<td>{btn}</td></tr>')
        return f'<div class="tblwrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
    if k == 'lines':
        out = []
        for th, rm, vn in b[1]:
            out.append(f'<div class="ln"><div class="ln__t"><div class="ln__th" lang="th">{md(th)}</div>'
                       f'<div class="ln__rm">{rom(rm)}</div><div class="ln__vn">{md(vn)}</div></div>'
                       f'<div class="btns">{say_btn(th)}</div></div>')
        return '<div class="lines">' + ''.join(out) + '</div>'
    if k == 'dlg':
        title, rows = b[1], b[2]
        allt = ' '.join(thai_only(x[1]) for x in rows)
        out, whos = [], []
        for who, th, rm, vn in rows:
            if who not in whos:
                whos.append(who)
            cls = ' dl--b' if whos.index(who) % 2 else ''
            out.append(f'<div class="dl{cls}"><span class="dl__who">{html.escape(who)}</span><div class="dl__t">'
                       f'<div class="dl__th" lang="th">{md(th)}</div><div class="dl__rm">{rom(rm)}</div>'
                       f'<div class="dl__vn">{md(vn)}</div></div>{say_btn(th)}</div>')
        return (f'<div class="dlg"><div class="dlg__bar"><span>{html.escape(title)}</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(allt, quote=True)}">{ICON} Nghe cả bài</button></div>'
                + ''.join(out) + '</div>')
    if k == 'read':
        return (f'<div class="reading"><div class="reading__bar"><span>Bài đọc</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(thai_only(b[1]), quote=True)}">{ICON} Nghe</button></div>'
                f'<div class="reading__th" lang="th">{md(b[1])}</div>'
                f'<div class="reading__rm">{rom(b[2])}</div>'
                f'<details class="reading__vn"><summary>Xem bản dịch</summary><div>{md(b[3])}</div></details></div>')
    if k == 'facts':
        return '<div class="facts">' + ''.join(f'<div class="fact"><h3>{md(h)}</h3><p>{md(t)}</p></div>' for h, t in b[1]) + '</div>'
    if k == 'contour':
        grid = ''.join(f'<line x1="40" y1="{y}" x2="590" y2="{y}"/>' for y in (30, 70, 110, 150, 190))
        lv = ('<text class="lvl" x="4" y="34">5 cao</text><text class="lvl" x="22" y="74">4</text>'
              '<text class="lvl" x="22" y="114">3</text><text class="lvl" x="22" y="154">2</text>'
              '<text class="lvl" x="2" y="194">1 thấp</text>')
        paths, labels = [], []
        for i, t in enumerate(TONES):
            x0 = 62 + i * 108
            paths.append(f'<path class="tl t-{t[0]}" d="{contour_path(t[4], x0, 76)}"/>')
            labels.append(f'<text class="ttl t-{t[0]}" x="{x0 + 38}" y="218" text-anchor="middle">{t[1][6:].capitalize()} ({t[5]})</text>')
        desc = 'Đường đi cao độ của năm thanh trên thang 5 bậc: ngang giữ ở bậc 3; thấp từ bậc 2 xuống bậc 1; xuống rơi từ bậc 5 xuống bậc 1; cao đi từ bậc 4 lên bậc 5; lên chùng xuống bậc 1 rồi vọt lên bậc 4.'
        return (f'<figure class="contour"><svg viewBox="0 0 600 228" role="img" aria-labelledby="ct-t"><title id="ct-t">{desc}</title>'
                f'<g class="grid">{grid}</g>{lv}{"".join(paths)}{"".join(labels)}</svg>'
                '<figcaption>Giọng của bạn chia làm 5 bậc, từ 1 (thấp nhất) tới 5 (cao nhất). Số trong ngoặc là các bậc giọng đi qua. Đây là hình dáng gần đúng: người Thái nói nhanh thì đường thanh ngắn và mềm hơn.</figcaption></figure>')
    if k == 'tones':
        out = []
        for t, (th, rm, vn) in zip(TONES, b[1]):
            out.append(f'<button class="tn t-{t[0]}" type="button" data-say="{html.escape(th)}" aria-label="Nghe {th}, {t[1].lower()}">'
                       f'<span class="tn__n">{t[1]}</span>{mini_svg(t[4])}'
                       f'<span class="tn__th" lang="th">{html.escape(th)}</span><span class="tn__rm">{html.escape(rm)}</span>'
                       f'<span class="tn__vn">{md(vn)}</span></button>')
        return '<div class="tones">' + ''.join(out) + '</div>'
    if k == 'cmp':
        return '<div class="cmp">' + ''.join(
            f'<div class="cmp__it t-{t[0]}"><h3>{t[1]} · {md("«" + t[2] + "»")}</h3><p>{md(x)}</p></div>'
            for t, x in zip(TONES, b[1])) + '</div>'
    if k == 'anatomy':
        _, th, rm, vn, pieces, expl = b
        cells = ''.join(f'<span class="an__p an--{kind}"><b lang="th">{html.escape(p)}</b><small>{md(role)}</small></span>'
                        for p, role, kind in pieces)
        return (f'<div class="anat"><div class="anat__top"><span class="anat__w" lang="th">{html.escape(th)}</span>'
                f'<span class="anat__m">{rom(rm)}<br><span>{md(vn)}</span></span>{say_btn(th)}</div>'
                f'<div class="anat__ps">{cells}</div><p>{md(expl)}</p></div>')
    if k == 'letters':
        out = []
        for ch, cls, nth, nrm, nvn, ini, fin, note in b[1]:
            out.append(f'<div class="lt lt--{cls}">{say_btn(nth)}<span class="lt__ch" lang="th">{html.escape(ch)}</span>'
                       f'<span class="lt__cls">{CLS[cls]}</span>'
                       f'<span class="lt__nm"><span lang="th">{html.escape(nth)}</span> {rom(nrm)} · {md(nvn)}</span>'
                       f'<span class="lt__snd">Đầu: <b>{md(ini)}</b> · Cuối: <b>{md(fin)}</b></span>'
                       + (f'<span class="lt__note">{md(note)}</span>' if note else '') + '</div>')
        return '<div class="letters">' + ''.join(out) + '</div>'
    if k == 'calc':
        sel = lambda name, opts: f'<label>{name}<select>' + ''.join(f'<option value="{v}">{t}</option>' for v, t in opts) + '</select></label>'
        return ('<div class="calc" id="tone-calc">'
                + sel('Lớp phụ âm đầu', [('m', 'Trung'), ('h', 'Cao'), ('l', 'Thấp')])
                + sel('Âm tiết', [('live', 'Sống'), ('ds', 'Chết, nguyên âm ngắn'), ('dl', 'Chết, nguyên âm dài')])
                + sel('Dấu thanh', [('0', 'Không dấu'), ('1', 'ไม้เอก ่'), ('2', 'ไม้โท ้'), ('3', 'ไม้ตรี ๊'), ('4', 'ไม้จัตวา ๋')])
                + '<p class="calc__out" aria-live="polite"></p></div>')
    if k == 'game':
        labels = L.get('game_opts')
        if labels:
            opts = ''.join(f'<button type="button" data-i="{i}" disabled>{md(t)}</button>' for i, t in enumerate(labels))
        else:
            opts = ''.join(f'<button type="button" class="t-{t[0]}" data-i="{i}" disabled>{t[1]}</button>' for i, t in enumerate(TONES))
        return (f'<p>{md(b[1])}</p><div class="game" id="tone-game" data-ask="{html.escape(L.get("game_ask", "Từ này mang thanh gì?"))}"><button class="game__play" type="button">{ICON}<span> Nghe một từ</span></button>'
                f'<div class="game__opts">{opts}</div><p class="game__msg" aria-live="polite"></p><p class="game__stat"></p></div>')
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Literata:opsz,wght@7..72,400;7..72,600;7..72,700;7..72,800&family=Sarabun:wght@400;500;600;700&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="thai.css?v=2">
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
    <label><input type="checkbox" id="hide-rm"> Ẩn phiên âm</label>
    <label><input type="checkbox" id="hide-vn"> Ẩn nghĩa</label>
    <span class="spacer"></span>
    <span class="warn" id="voice-warn" hidden>Máy chưa có giọng tiếng Thái. Thử Chrome, hoặc cài giọng “Thai” trong phần cài đặt giọng nói của máy.</span>
  </div>
'''

TAIL = '''</div>
{rail}
</div>
</div>
{scripts}
<script src="thai.js?v=2"></script>
</body>
</html>
'''

FOOT = '  <p class="foot">Giọng đọc dùng bộ đọc văn bản có sẵn trong trình duyệt của bạn (tiếng Thái, th-TH). Phiên âm theo kiểu Paiboon, phụ âm bật hơi viết kh, th, ph.</p>\n'

# ---------------- lộ trình 50 bài ----------------
PLAN = [
    (1, 'tong-quan-va-thanh-dieu', 'Tổng quan và năm thanh điệu', 'nghe ra và đọc theo năm thanh'),
    (2, 'phu-am-trung', 'Phụ âm lớp trung', 'đọc 9 phụ âm lớp trung'),
    (3, 'nguyen-am-1', 'Nguyên âm (1): dài và ngắn', 'đọc nguyên âm đơn quanh phụ âm'),
    (4, 'phu-am-cao', 'Phụ âm lớp cao', 'đọc 11 phụ âm lớp cao'),
    (5, 'phu-am-thap-cap', 'Phụ âm lớp thấp (1): loại có cặp', 'ghép cặp phụ âm cao và thấp'),
    (6, 'phu-am-thap-don', 'Phụ âm lớp thấp (2): loại đơn', 'đọc ง ญ น ม ย ร ล ว'),
    (7, 'nguyen-am-2', 'Nguyên âm (2): phức và đặc biệt', 'đọc ำ ใ ไ เา và nguyên âm đôi'),
    (8, 'am-cuoi-song-chet', 'Âm cuối, âm tiết sống và chết', 'nhận ra 6 âm cuối, sống/chết'),
    (9, 'dau-thanh-va-quy-tac', 'Dấu thanh và quy tắc tính thanh', 'tự tính thanh của mọi âm tiết'),
    (10, 'on-tap-chu-viet', 'Ôn tập chữ viết', 'đọc câu viết liền không dấu cách'),
    (11, 'chao-hoi-khrap-kha', 'Chào hỏi, ครับ và ค่ะ', 'chào, cảm ơn, xin lỗi lịch sự'),
    (12, 'dai-tu-xung-ho', 'Đại từ và xưng hô', 'xưng hô theo tuổi như พี่, น้อง'),
    (13, 'pen-khue-phu-dinh', 'เป็น, คือ và câu phủ định', 'nói “A là B”, “không phải”'),
    (14, 'so-dem-va-tien', 'Số đếm và tiền baht', 'đếm, hỏi giá, trả tiền'),
    (15, 'tu-de-hoi', 'Từ để hỏi', 'hỏi gì, ở đâu, ai, có không'),
    (16, 'gia-dinh', 'Gia đình', 'giới thiệu gia đình'),
    (17, 'luong-tu', 'Lượng từ', 'dùng đúng lượng từ như tiếng Việt'),
    (18, 'on-tap-1', 'Ôn tập 1', 'tự giới thiệu bằng tiếng Thái'),
    (19, 'ngay-thang-nam', 'Ngày, tháng, năm Phật lịch', 'nói ngày tháng, đổi năm Phật lịch'),
    (20, 'gio-giac', 'Giờ giấc', 'nói giờ theo kiểu Thái'),
    (21, 'an-uong', 'Ăn uống', 'gọi món, dặn bớt cay'),
    (22, 'mua-sam', 'Mua sắm và mặc cả', 'hỏi giá, mặc cả ở chợ'),
    (23, 'hoi-duong-di-lai', 'Hỏi đường và đi lại', 'đi taxi, tuk-tuk, BTS'),
    (24, 'tong-ket-a1', 'Tổng kết A1', 'hội thoại đời thường đơn giản'),
    (25, 'laeo-kamlang-ja', 'แล้ว, กำลัง, จะ', 'nói đã, đang, sẽ'),
    (26, 'khoei-yang', 'เคย và ยัง', 'nói “từng”, “chưa”'),
    (27, 'kha-nang', 'Khả năng: ได้, เป็น, ไหว', 'nói “có thể”, “biết làm”'),
    (28, 'so-sanh', 'So sánh', 'dùng กว่า, ที่สุด'),
    (29, 'muon-can-nen', 'Muốn, phải, nên', 'dùng อยาก, ต้อง, ควร'),
    (30, 'on-tap-3', 'Ôn tập 3', 'kể một ngày của mình'),
    (31, 'suc-khoe', 'Sức khoẻ, đi khám', 'tả triệu chứng, mua thuốc'),
    (32, 'nha-cua-thue-phong', 'Nhà cửa, thuê phòng', 'thuê phòng, nói về nhà'),
    (33, 'du-lich-khach-san', 'Du lịch và khách sạn', 'đặt phòng, hỏi dịch vụ'),
    (34, 'thoi-tiet-mua', 'Thời tiết và mùa', 'nói chuyện thời tiết'),
    (35, 'so-thich', 'Sở thích', 'nói điều mình thích làm'),
    (36, 'tro-tu-cuoi-cau', 'Trợ từ cuối câu', 'dùng นะ, สิ, หรอก, เลย, จัง'),
    (37, 'goi-dien-nhan-tin', 'Gọi điện, nhắn tin LINE', 'đọc và viết tin nhắn'),
    (38, 'tong-ket-a2', 'Tổng kết A2', 'xử lý tình huống du lịch'),
    (39, 'cau-phuc', 'Câu phức', 'dùng เพราะ, ถ้า, แม้ว่า, ก็'),
    (40, 'menh-de-thi-sueng', 'Mệnh đề ที่ và ซึ่ง', 'nói “cái mà…”, “người mà…”'),
    (41, 'bi-dong', 'Câu bị động ถูก, โดน', 'nói “bị…”'),
    (42, 'bo-ngu-huong', 'Bổ ngữ hướng', 'dùng ไป, มา, ขึ้น, ลง'),
    (43, 'cau-gay-khien', 'Câu gây khiến ให้, ทำให้', 'nói “làm cho”, “bảo ai làm”'),
    (44, 'on-tap-5', 'Ôn tập 5', 'đọc một đoạn văn dài'),
    (45, 'cong-viec-phong-van', 'Công việc và phỏng vấn', 'nói về nghề nghiệp'),
    (46, 'doc-tin-bien-bao', 'Đọc tin tức và biển báo', 'đọc biển báo, tin ngắn'),
    (47, 'tu-muon-pali-sanskrit', 'Từ mượn Pali-Sanskrit', 'đọc chữ đặc biệt ฤ, ทร'),
    (48, 'thanh-ngu-tuc-ngu', 'Thành ngữ, tục ngữ', 'hiểu 20 thành ngữ thông dụng'),
    (49, 'van-hoa', 'Văn hoá Thái', 'wai, Songkran, Loy Krathong'),
    (50, 'tong-ket-b1', 'Tổng kết B1', 'đọc hiểu và hội thoại trung cấp'),
]

PHASES = [
    (1, 10, 'Chặng 0 · Nhập môn', 'Chữ và âm', 'Năm thanh, 44 phụ âm chia ba lớp, nguyên âm viết quanh phụ âm, và bảng quy tắc tính thanh. Phần khó nhất của tiếng Thái nằm cả ở đây.'),
    (11, 24, 'Chặng 1 · A1', 'Nền móng', 'Chào hỏi, xưng hô, số đếm, câu hỏi, thời gian, ăn uống, mua sắm. Học xong bạn tự giới thiệu và đi chợ được.'),
    (25, 38, 'Chặng 2 · A2', 'Đời sống', 'Thời và thể, khả năng, so sánh, trợ từ cuối câu, sức khoẻ, du lịch, nhắn tin.'),
    (39, 50, 'Chặng 3 · B1', 'Trung cấp', 'Câu phức, mệnh đề, bị động, bổ ngữ hướng, đọc báo, từ mượn Pali-Sanskrit, thành ngữ và văn hoá.'),
]


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · Tiếng Thái · Nguyen Phan", desc=esc(L['lead']))]
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">Tiếng Thái</a> · Bài {L['no']}</span>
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
        body = '\n    '.join(block(b, L) for b in s['b'])
        sid = f' id="{s["id"]}"' if s.get('id') else ''
        parts.append(f'''
  <section class="card"{sid}>
    <h2><small>{kick}</small>{md(s['h'])}</h2>
    {body}
  </section>
''')
    quiz = []
    for q in L.get('quiz', []):
        items = []
        for it in q['items']:
            ask, ans, wrong, why = it[:4]
            d = {'ask': md(ask), 'opts': [md(ans)] + [md(w) for w in wrong], 'ans': md(ans), 'why': md(why)}
            if len(it) > 4:
                d['say'] = it[4]
            items.append(d)
        quiz.append({'title': q['title'], 'hint': q.get('hint', ''), 'items': items})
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
        nxt_txt = f'Bài {nxt["no"]}' if nxt else 'bài tiếp theo'
        scripts.append('<script>window.TH_NEXT = ' + json.dumps(nxt_txt, ensure_ascii=False) + '; window.TH_QUIZ = ' + json.dumps(quiz, ensure_ascii=False) + ';</script>')
    if L.get('game'):
        g = [[th, rom(rm), i, vn] for th, rm, i, vn in L['game']]
        scripts.append('<script>window.TH_GAME = ' + json.dumps(g, ensure_ascii=False) + ';</script>')
    parts.append(TAIL.format(rail=THEME_BTNS.format(home='./', home_label='Về mục lục Tiếng Thái'), scripts='\n'.join(scripts)))
    return ''.join(parts)


def render_index(built):
    cards = []
    for a, b, kick, name, desc in PHASES:
        items = []
        for no, slug, title, goal in PLAN:
            if not a <= no <= b:
                continue
            if no in built:
                L = built[no]
                items.append(f'<a class="toc__it" href="{fname(L)}"><span class="toc__no">{no:02d}</span>'
                             f'<span><b>{md(L["title"])}</b><small>{md(L["goal"])}</small></span></a>')
            else:
                items.append(f'<span class="toc__it toc__it--soon"><span class="toc__no">{no:02d}</span>'
                             f'<span><b>{md(title)}</b><small>{md(goal)} · sắp có</small></span></span>')
        cards.append(f'''
  <section class="card">
    <h2><small>{kick} · Bài {a}–{b}</small>{name}</h2>
    <p>{desc}</p>
    <div class="toc">{"".join(items)}</div>
  </section>
''')
    body = HEAD.format(title='Tiếng Thái cho người Việt · 50 bài · Nguyen Phan',
                       desc='50 bài học tiếng Thái cho người Việt, từ năm thanh điệu và bảng chữ cái tới trình độ trung cấp. Có giọng đọc, phiên âm tô màu theo thanh, hội thoại và bài tự kiểm tra.')
    body += '''  <header class="hero" data-bg="ไทย">
    <span class="kicker"><a href="../">Chia sẻ</a> · Tiếng Thái</span>
    <h1>Tiếng Thái cho người Việt</h1>
    <p class="lead">Ngữ pháp gần tiếng Việt tới bất ngờ: không chia động từ, có lượng từ, xưng anh xưng em. Cửa ải là chữ viết và năm thanh. 50 bài, đi từ thanh điệu tới đọc báo, tương đương trình độ trung cấp B1.</p>
    <ul class="meta">
      <li><span>Số bài</span><b>50 bài · 4 chặng</b></li>
      <li><span>Mỗi bài</span><b>khoảng 45 phút</b></li>
      <li><span>Đích đến</span><b>trung cấp B1</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Cách học</small>Ba bài một tuần, khoảng bốn tháng</h2>
    <ul class="dots">
      <li>Đừng bỏ qua <strong>Chặng 0</strong>. Mười bài chữ viết nghe có vẻ chậm, nhưng học xong bạn đọc được mọi từ và tự biết thanh của nó.</li>
      <li>Phiên âm được <strong>tô màu theo thanh</strong>. Khi đã đọc được chữ Thái, hãy bật <strong>Ẩn phiên âm</strong> ở thanh giọng đọc.</li>
      <li>Mỗi từ, mỗi câu đều có <strong>nút nghe</strong>. Đọc to theo, rồi làm phần <strong>Tự kiểm tra</strong> cuối bài.</li>
    </ul>
  </section>
'''
    body += ''.join(cards) + FOOT
    body += TAIL.format(rail=THEME_BTNS.format(home='../', home_label='Về trang Chia sẻ'), scripts='')
    return body


def main():
    import importlib
    lessons = []
    for mod in ('lessons_0', 'lessons_0b', 'lessons_1a', 'lessons_1b', 'lessons_2a', 'lessons_2b', 'lessons_3a', 'lessons_3b'):
        try:
            lessons += importlib.import_module(mod).LESSONS
        except ModuleNotFoundError:
            pass
    lessons.sort(key=lambda L: L['no'])
    built = {L['no']: L for L in lessons}
    for i, L in enumerate(lessons):
        prev = lessons[i - 1] if i else None
        nxt = lessons[i + 1] if i + 1 < len(lessons) else None
        (OUT / fname(L)).write_text(render(L, prev, nxt), encoding='utf-8')
    (OUT / 'index.html').write_text(render_index(built), encoding='utf-8')
    print(f'{len(lessons)} bài + mục lục')


if __name__ == '__main__':
    main()
