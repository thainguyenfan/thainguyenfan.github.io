#!/usr/bin/env python3
"""Sinh các bài Tiếng Hàn và trang mục lục từ dữ liệu trong lessons_*.py.

Ký hiệu trong chuỗi:  «한글»        → <span class="ko" lang="ko">…</span>
                      ‹phiên âm›     → phiên âm La-tinh (Romaja chính thức, viết theo cách đọc)
                      **đậm**        → <strong>…</strong>

Khối nội dung (trong mỗi phần):
  ("p", html) ("tip", html) ("note", html) ("h3", text) ("list", [html, …]) ("html", raw)
  ("facts", [(tiêu_đề, html), …])
  ("words", [(hàn, phiên_âm, nghĩa, ghi_chú), …])      ghi_chú có thể bỏ
  ("tbl", [tiêu đề…], [[ô, …], …], cột_đọc)             cột_đọc: cột chứa chữ Hàn để nút nghe (mặc định 0, None = không)
  ("lines", [(hàn, phiên_âm, nghĩa), …])
  ("dlg", tiêu_đề, [(người nói, hàn, phiên_âm, nghĩa), …])
  ("read", hàn, phiên_âm, nghĩa)
  ("anatomy", khối, phiên_âm, nghĩa, [(mảnh, vai_trò, kiểu), …], giải_thích)
                                                          kiểu: c phụ âm đầu · v nguyên âm · f patchim
  ("shapes", [(kiểu, khối, phiên_âm, ghi_chú), …])       kiểu: v h m vf hf mf (xem SHAPES)
  ("jamo", [(chữ, phiên_âm, tên, mô_tả, câu_đọc), …])    thẻ chữ cái + hoạt hình thứ tự nét (STROKES)
  ("grid", "phụ âm…", "nguyên âm…")                       bảng ghép, tự tính khối âm tiết
  ("trip", [(hàn, phiên_âm, nghĩa) | None × 3], …)        bộ ba âm thường / bật hơi / căng
  ("game", hướng_dẫn)                                     luyện tai, dữ liệu ở L['game'] = [(hàn, phiên_âm, số_đáp_án, nghĩa)], nhãn ở L['game_opts']
Câu hỏi: (hỏi, đáp_án, [sai…], giải_thích[, câu_để_nghe])
"""
import html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))

ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-say"/></svg>'

# ---------------- ghép khối âm tiết ----------------
CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
R_CHO = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 'ss', '', 'j', 'jj', 'ch', 'k', 't', 'p', 'h']
R_JUNG = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe', 'yo', 'u', 'wo', 'we', 'wi', 'yu', 'eu', 'ui', 'i']


def compose(c, v):
    return chr(0xAC00 + (CHO.index(c) * 21 + JUNG.index(v)) * 28)


def rr(c, v):
    return R_CHO[CHO.index(c)] + R_JUNG[JUNG.index(v)]


# ---------------- thứ tự nét (ô 100×100) ----------------
def ring(cx, cy, r):
    return f'M{cx} {cy - r} A{r} {r} 0 0 0 {cx} {cy + r} A{r} {r} 0 0 0 {cx} {cy - r}'


STROKES = {
    'ㄱ': ['M22 22 H76 V82'],
    'ㄴ': ['M26 18 V78 H82'],
    'ㄷ': ['M24 22 H78', 'M24 22 V78 H80'],
    'ㄹ': ['M24 18 H76 V48', 'M24 48 H76', 'M24 48 V82 H80'],
    'ㅁ': ['M24 20 V80', 'M24 20 H76 V80', 'M24 80 H76'],
    'ㅂ': ['M26 16 V84', 'M74 16 V84', 'M26 50 H74', 'M26 84 H74'],
    'ㅅ': ['M52 16 Q44 58 16 86', 'M50 46 Q62 70 86 86'],
    'ㅇ': [ring(50, 50, 32)],
    'ㅈ': ['M20 22 H76 Q58 62 18 86', 'M52 52 Q66 72 86 86'],
    'ㅎ': ['M38 12 H62', 'M20 30 H80', ring(50, 63, 21)],
    'ㅋ': ['M22 22 H76 V82', 'M22 52 H76'],
    'ㅌ': ['M24 20 H78', 'M24 50 H76', 'M24 20 V80 H80'],
    'ㅍ': ['M18 20 H82', 'M36 20 V78', 'M64 20 V78', 'M18 78 H82'],
    'ㅊ': ['M40 10 H60', 'M20 28 H76 Q58 64 18 88', 'M52 56 Q66 74 86 88'],
    'ㄲ': ['M12 22 H44 V82', 'M54 22 H88 V82'],
    'ㄸ': ['M12 22 H44', 'M12 22 V78 H46', 'M54 22 H88', 'M54 22 V78 H90'],
    'ㅃ': ['M12 16 V84', 'M42 16 V84', 'M12 50 H42', 'M12 84 H42', 'M58 16 V84', 'M88 16 V84', 'M58 50 H88', 'M58 84 H88'],
    'ㅆ': ['M30 16 Q26 58 10 86', 'M29 48 Q36 70 48 86', 'M72 16 Q68 58 52 86', 'M71 48 Q78 70 92 86'],
    'ㅉ': ['M10 22 H44 Q36 62 10 86', 'M30 54 Q38 72 48 86', 'M54 22 H90 Q80 62 54 86', 'M74 54 Q82 72 92 86'],
    'ㅏ': ['M42 10 V90', 'M42 48 H72'],
    'ㅓ': ['M28 48 H58', 'M58 10 V90'],
    'ㅗ': ['M50 34 V66', 'M12 66 H88'],
    'ㅜ': ['M12 36 H88', 'M50 36 V76'],
    'ㅡ': ['M12 50 H88'],
    'ㅣ': ['M50 10 V90'],
    'ㅑ': ['M42 10 V90', 'M42 38 H72', 'M42 62 H72'],
    'ㅕ': ['M28 38 H58', 'M28 62 H58', 'M58 10 V90'],
    'ㅛ': ['M38 34 V66', 'M62 34 V66', 'M12 66 H88'],
    'ㅠ': ['M12 36 H88', 'M38 36 V76', 'M62 36 V76'],
    'ㅐ': ['M34 10 V90', 'M34 48 H56', 'M66 10 V90'],
    'ㅔ': ['M24 48 H46', 'M46 10 V90', 'M68 10 V90'],
    'ㅒ': ['M34 10 V90', 'M34 38 H56', 'M34 62 H56', 'M66 10 V90'],
    'ㅖ': ['M22 38 H46', 'M22 62 H46', 'M46 10 V90', 'M68 10 V90'],
    'ㅘ': ['M30 40 V68', 'M8 68 H56', 'M66 10 V90', 'M66 48 H90'],
    'ㅙ': ['M26 40 V68', 'M6 68 H46', 'M56 10 V90', 'M56 48 H72', 'M82 10 V90'],
    'ㅚ': ['M32 40 V68', 'M8 68 H58', 'M72 10 V90'],
    'ㅝ': ['M8 40 H52', 'M32 40 V84', 'M54 52 H70', 'M70 10 V90'],
    'ㅞ': ['M6 40 H44', 'M26 40 V84', 'M48 52 H62', 'M62 10 V90', 'M82 10 V90'],
    'ㅟ': ['M8 40 H56', 'M32 40 V84', 'M72 10 V90'],
    'ㅢ': ['M8 56 H58', 'M72 10 V90'],
}


def stroke_svg(ch):
    ps = STROKES[ch]
    grid = '<path class="g" d="M50 0V100M0 50H100"/>'
    bg = ''.join(f'<path d="{d}"/>' for d in ps)
    nos, used = [], []
    for i, d in enumerate(ps):
        x, y = map(float, re.match(r'M([\d.]+) ([\d.]+)', d).groups())
        x, y = max(7, x - 7), max(7, y - 7)
        while any(abs(x - a) < 11 and abs(y - b) < 11 for a, b in used):
            y += 12
        used.append((x, y))
        nos.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.5"/><text x="{x:.0f}" y="{y + 3.8:.0f}" text-anchor="middle">{i + 1}</text>')
    return (f'<button class="sk" type="button" aria-label="Xem thứ tự nét chữ {ch}, {len(ps)} nét">'
            f'<svg viewBox="-4 -4 108 108" aria-hidden="true">{grid}<g class="bg">{bg}</g><g class="ink">{bg}</g><g class="no">{"".join(nos)}</g></svg>'
            f'<small>{len(ps)} nét · bấm xem</small></button>')


# ---------------- hình khối âm tiết ----------------
SHAPES = {
    'v':  [('C', 0, 0, 42, 80), ('V', 46, 0, 34, 80)],
    'h':  [('C', 0, 0, 80, 40), ('V', 0, 44, 80, 36)],
    'm':  [('C', 0, 0, 52, 40), ('V', 0, 44, 52, 36), ('V', 56, 0, 24, 80)],
    'vf': [('C', 0, 0, 42, 48), ('V', 46, 0, 34, 48), ('F', 0, 52, 80, 28)],
    'hf': [('C', 0, 0, 80, 26), ('V', 0, 30, 80, 22), ('F', 0, 56, 80, 24)],
    'mf': [('C', 0, 0, 52, 26), ('V', 0, 30, 52, 22), ('V', 56, 0, 24, 52), ('F', 0, 56, 80, 24)],
}
SHAPE_LBL = {'C': 'Đ', 'V': 'N', 'F': 'C'}


def shape_svg(kind):
    out = []
    for r, x, y, w, h in SHAPES[kind]:
        out.append(f'<rect class="s{r}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
                   f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + 5:.0f}" text-anchor="middle">{SHAPE_LBL[r]}</text>')
    return f'<svg viewBox="-2 -2 84 84" aria-hidden="true">{"".join(out)}</svg>'


# ---------------- tiện ích chuỗi ----------------
def rom(s):
    return '<span class="rm">' + html.escape(s) + '</span>'


def md(s):
    s = re.sub(r'«(.+?)»', r'<span class="ko" lang="ko">\1</span>', s)
    s = re.sub(r'‹(.+?)›', lambda m: rom(m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def plain(s):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'[«»*]', '', re.sub(r'‹.*?›', '', s))))
    return re.sub(r'\s+([,.!?])', r'\1', re.sub(r'\s+', ' ', t)).strip()


HANGUL = '[가-힣]'


def ko_only(s):
    """Chỉ giữ các khối chữ Hàn (và dấu câu) để đưa cho giọng đọc."""
    if '«' in s:
        s = ' '.join(re.findall(r'«(.+?)»', s))
    s = plain(s)
    parts = re.findall(r'[가-힣0-9][가-힣0-9%:.,]*[?!]?', s)
    return ' '.join(parts) if parts else s


def say_btn(text, label=None):
    t = html.escape(ko_only(text), quote=True)
    return f'<button class="say" type="button" data-say="{t}" aria-label="Nghe {html.escape(label or ko_only(text), quote=True)}">{ICON}</button>'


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
    if k == 'facts':
        return '<div class="facts">' + ''.join(f'<div class="fact"><h3>{md(h)}</h3><p>{md(t)}</p></div>' for h, t in b[1]) + '</div>'
    if k == 'words':
        out = []
        for w in b[1]:
            w = list(w) + [''] * (4 - len(w))
            ko, rm, vn, note = w[:4]
            out.append(
                f'<div class="wd">{say_btn(ko)}<span class="wd__ko" lang="ko">{html.escape(ko)}</span>'
                f'<span class="wd__rm">{rom(rm)}</span>'
                f'<span class="wd__vn">{md(vn)}</span>'
                + (f'<span class="wd__note">{md(note)}</span>' if note else '')
                + '</div>')
        return '<div class="words">' + ''.join(out) + '</div>'
    if k == 'tbl':
        head, rows = b[1], b[2]
        col = b[3] if len(b) > 3 else 0
        th = ''.join(f'<th>{md(h)}</th>' for h in head) + ('<th class="tbl__say"></th>' if col is not None else '')
        trs = []
        for r in rows:
            cells = ''.join(f'<td>{md(c)}</td>' for c in r)
            if col is not None:
                btn = say_btn(r[col]) if re.search(HANGUL, r[col]) else ''
                cells += f'<td class="tbl__say">{btn}</td>'
            trs.append(f'<tr>{cells}</tr>')
        return f'<div class="tblwrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
    if k == 'lines':
        out = []
        for ko, rm, vn in b[1]:
            out.append(f'<div class="ln"><div class="ln__t"><div class="ln__ko" lang="ko">{md(ko)}</div>'
                       f'<div class="ln__rm">{rom(rm)}</div><div class="ln__vn">{md(vn)}</div></div>'
                       f'<div class="btns">{say_btn(ko)}</div></div>')
        return '<div class="lines">' + ''.join(out) + '</div>'
    if k == 'dlg':
        title, rows = b[1], b[2]
        allt = ' '.join(ko_only(x[1]) for x in rows)
        out, whos = [], []
        for who, ko, rm, vn in rows:
            if who not in whos:
                whos.append(who)
            cls = ' dl--b' if whos.index(who) % 2 else ''
            out.append(f'<div class="dl{cls}"><span class="dl__who">{html.escape(who)}</span><div class="dl__t">'
                       f'<div class="dl__ko" lang="ko">{md(ko)}</div><div class="dl__rm">{rom(rm)}</div>'
                       f'<div class="dl__vn">{md(vn)}</div></div>{say_btn(ko)}</div>')
        return (f'<div class="dlg"><div class="dlg__bar"><span>{html.escape(title)}</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(allt, quote=True)}">{ICON} Nghe cả bài</button></div>'
                + ''.join(out) + '</div>')
    if k == 'read':
        return (f'<div class="reading"><div class="reading__bar"><span>Bài đọc</span>'
                f'<button class="btn-all" type="button" data-say="{html.escape(ko_only(b[1]), quote=True)}">{ICON} Nghe</button></div>'
                f'<div class="reading__ko" lang="ko">{md(b[1])}</div>'
                f'<div class="reading__rm">{rom(b[2])}</div>'
                f'<details class="reading__vn"><summary>Xem bản dịch</summary><div>{md(b[3])}</div></details></div>')
    if k == 'anatomy':
        _, ko, rm, vn, pieces, expl = b
        cells = []
        for i, (p, role, kind) in enumerate(pieces):
            if i:
                cells.append('<span class="an__p an--plus" aria-hidden="true">+</span>')
            cells.append(f'<span class="an__p an--{kind}"><b lang="ko">{html.escape(p)}</b><small>{md(role)}</small></span>')
        return (f'<div class="anat"><div class="anat__top"><span class="anat__w" lang="ko">{html.escape(ko)}</span>'
                f'<span class="anat__m">{rom(rm)}<br><span>{md(vn)}</span></span>{say_btn(ko)}</div>'
                f'<div class="anat__ps">{"".join(cells)}</div><p>{md(expl)}</p></div>')
    if k == 'shapes':
        out = []
        for kind, ko, rm, note in b[1]:
            out.append(f'<button class="shp" type="button" data-say="{html.escape(ko)}" aria-label="Nghe {html.escape(ko)}">{shape_svg(kind)}'
                       f'<span class="shp__ko" lang="ko">{html.escape(ko)}</span><span class="shp__rm">{html.escape(rm)}</span>'
                       f'<span class="shp__vn">{md(note)}</span></button>')
        return ('<div class="shapes">' + ''.join(out) + '</div>'
                '<p class="tip" style="font-size:13px">Đ = phụ âm đầu · N = nguyên âm · C = phụ âm cuối (patchim). Bấm vào khối để nghe.</p>')
    if k == 'jamo':
        out = []
        for ch, rm, name, desc, say in b[1]:
            kind = 'v' if ch in JUNG else 'c'
            out.append(f'<div class="jm jm--{kind}">{stroke_svg(ch)}<div class="jm__t">'
                       f'<span class="jm__ch" lang="ko">{ch}</span><span class="jm__rm">{html.escape(rm)}</span>'
                       f'<span class="jm__nm">{md(name)}</span><span class="jm__ds">{md(desc)}</span></div>'
                       f'<button class="say" type="button" data-say="{html.escape(say)}" aria-label="Nghe {html.escape(say)}">{ICON}</button></div>')
        return '<div class="jamo">' + ''.join(out) + '</div>'
    if k == 'grid':
        cons, vows = b[1], b[2]
        head = '<th></th>' + ''.join(f'<th>{v}</th>' for v in vows)
        rows = []
        for c in cons:
            tds = ''.join(f'<td><button type="button" data-say="{compose(c, v)}" aria-label="Nghe {compose(c, v)}"><b lang="ko">{compose(c, v)}</b><small>{rr(c, v)}</small></button></td>' for v in vows)
            rows.append(f'<tr><th>{c}</th>{tds}</tr>')
        return f'<div class="gridwrap"><table class="gd" lang="ko"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
    if k == 'trip':
        head = ''.join(f'<span>{h}</span>' for h in ('Âm thường', 'Bật hơi', 'Căng'))
        rows = []
        for r in b[1]:
            cells = []
            for c in r:
                if not c:
                    cells.append('<div class="tr tr--x"></div>')
                    continue
                ko, rm, vn = c
                cells.append(f'<div class="tr">{say_btn(ko)}<div class="tr__t"><span class="tr__ko" lang="ko">{html.escape(ko)}</span>'
                             f'<span class="tr__rm">{html.escape(rm)}</span><span class="tr__vn">{md(vn)}</span></div></div>')
            rows.append(f'<div class="trip__r">{"".join(cells)}</div>')
        return f'<div class="trip"><div class="trip__h">{head}</div>{"".join(rows)}</div>'
    if k == 'composer':
        fin = [0, 1, 2, 4, 7, 8, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27]
        JONG = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ']
        row = lambda lbl, p, items: (f'<div class="cz__row"><span>{lbl}</span><div>'
                                     + ''.join(f'<button type="button" data-p="{p}" data-i="{i}"{" class=none" if not ch else ""}>{ch or "không"}</button>' for i, ch in items)
                                     + '</div></div>')
        return ('<div class="cz"><div class="cz__out"><span class="cz__ch" lang="ko">한</span><span class="cz__meta"><span class="cz__rm">han</span><span class="cz__eq">ㅎ + ㅏ + ㄴ</span></span>'
                f'<button class="say" type="button" data-say="한" aria-label="Nghe khối chữ">{ICON}</button></div>'
                + row('Phụ âm đầu', 'c', list(enumerate(CHO))) + row('Nguyên âm', 'v', list(enumerate(JUNG)))
                + row('Patchim', 't', [(i, JONG[i]) for i in fin])
                + f'<label class="cz__split">Tách khối: gõ chữ Hàn bất kỳ<input class="cz__in" lang="ko" value="{html.escape(b[1] if len(b) > 1 else "한국어")}"></label><div class="cz__parts"></div></div>')
    if k == 'conj':
        mode, ex = b[1], b[2]
        chips = ''.join(f'<button type="button" data-v="{html.escape(v)}">{html.escape(v)}</button>' for v in ex)
        return (f'<div class="cj" data-mode="{mode}"><div class="cj__chips">{chips}</div>'
                f'<label>Gõ động từ / tính từ (dạng từ điển)<input class="cj__in" lang="ko" value="{html.escape(ex[0])}"></label><div class="cj__out" aria-live="polite"></div></div>')
    if k == 'num':
        chips = ''.join(f'<button type="button" data-n="{n}">{n}</button>' for n in b[1])
        return (f'<div class="nm"><div class="cj__chips">{chips}</div><label>Gõ một số<input inputmode="numeric" value="{b[1][0]}"></label>'
                '<div class="nm__out" aria-live="polite"></div></div>')
    if k == 'clock':
        hs = ''.join(f'<option value="{h}"{" selected" if h == 3 else ""}>{h}</option>' for h in range(1, 13))
        ms = ''.join(f'<option value="{m}"{" selected" if m == 30 else ""}>{m:02d}</option>' for m in range(0, 60, 5))
        return ('<div class="ck"><div class="ck__sel"><label>Buổi<select><option value="오전">오전 · sáng</option><option value="오후" selected>오후 · chiều</option></select></label>'
                f'<label>Giờ<select>{hs}</select></label><label>Phút<select>{ms}</select></label></div><div class="ck__out" aria-live="polite"></div></div>')
    if k == 'game':
        opts = ''.join(f'<button type="button" data-i="{i}" disabled>{md(t)}</button>' for i, t in enumerate(L['game_opts']))
        return (f'<p>{md(b[1])}</p><div class="game" id="ear-game" data-ask="{html.escape(L.get("game_ask", "Bạn nghe thấy gì?"))}"><button class="game__play" type="button">{ICON}<span> Nghe một âm</span></button>'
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Literata:opsz,wght@7..72,400;7..72,600;7..72,700;7..72,800&family=Noto+Sans+KR:wght@400;500;600;700&display=swap">
<script>try{{if(localStorage.getItem('ddn:theme')==='"dark"')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
<link rel="stylesheet" href="han.css?v=2">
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
    <span class="warn" id="voice-warn" hidden>Máy chưa có giọng tiếng Hàn. Thử Chrome, hoặc cài giọng “Korean” trong phần cài đặt giọng nói của máy.</span>
  </div>
'''

TAIL = '''</div>
{rail}
</div>
</div>
{scripts}
<script src="han.js?v=1"></script>
</body>
</html>
'''

FOOT = '  <p class="foot">Giọng đọc dùng bộ đọc văn bản có sẵn trong trình duyệt của bạn (tiếng Hàn, ko-KR). Phiên âm theo Romaja chính thức của Hàn Quốc, viết theo cách đọc thật.</p>\n'

# ---------------- lộ trình 60 bài ----------------
PLAN = [
    (1, 'tong-quan-va-hangeul', 'Tổng quan tiếng Hàn và chữ Hangeul', 'hiểu chữ Hangeul vận hành ra sao'),
    (2, 'nguyen-am-don', 'Nguyên âm đơn', 'đọc và viết ㅏ ㅓ ㅗ ㅜ ㅡ ㅣ'),
    (3, 'phu-am-co-ban', 'Phụ âm cơ bản', 'đọc 10 phụ âm, ghép thành chữ'),
    (4, 'phu-am-bat-hoi-va-cang', 'Phụ âm bật hơi và phụ âm căng', 'nghe ra bộ ba 가 · 카 · 까'),
    (5, 'nguyen-am-ghep', 'Nguyên âm ghép', 'đọc đủ 21 nguyên âm'),
    (6, 'ghep-khoi-am-tiet', 'Ghép khối âm tiết', 'tự ghép, tự tách mọi khối chữ'),
    (7, 'patchim', 'Patchim: bảy âm cuối', 'đọc đúng phụ âm cuối'),
    (8, 'bien-am-1', 'Biến âm (1): nối âm, căng hoá', 'đọc liền như người Hàn'),
    (9, 'bien-am-2', 'Biến âm (2): mũi hoá, ㄹ hoá, bật hơi hoá', 'hiểu vì sao viết một đằng đọc một nẻo'),
    (10, 'on-tap-hangeul', 'Ôn tập: đọc biển hiệu và thực đơn', 'đọc trôi chảy chữ Hangeul'),
    (11, 'chao-hoi', 'Chào hỏi', 'chào, cảm ơn, xin lỗi lịch sự'),
    (12, 'gioi-thieu-ban-than', 'Giới thiệu bản thân: 이에요/예요', 'nói tên, quốc tịch, nghề'),
    (13, 'tro-tu-chu-de-chu-ngu', 'Trợ từ 은/는 và 이/가', 'phân biệt chủ đề và chủ ngữ'),
    (14, 'so-dem', 'Số thuần Hàn và số Hán-Hàn', 'đếm hai hệ số'),
    (15, 'day-la-gi', 'Đây là gì? 있어요 / 없어요', 'hỏi đồ vật, có và không có'),
    (16, 'duoi-hae-yo', 'Đuôi câu 해요체', 'chia động từ -아요/-어요'),
    (17, 'tro-tu-tan-ngu-noi-chon', 'Trợ từ 을/를, 에, 에서', 'nói làm gì ở đâu'),
    (18, 'on-tap-1', 'Ôn tập 1', 'kể việc hằng ngày'),
    (19, 'ngay-thang-gio', 'Ngày tháng, thứ, giờ giấc', 'hẹn giờ, nói ngày tháng'),
    (20, 'qua-khu', 'Thì quá khứ -았/었어요', 'kể chuyện đã xảy ra'),
    (21, 'phu-dinh', 'Phủ định 안, 못, -지 않아요', 'nói “không”, “không thể”'),
    (22, 'an-uong', 'Ăn uống, gọi món', 'gọi món ở quán Hàn'),
    (23, 'mua-sam-don-vi-dem', 'Mua sắm và đơn vị đếm', 'hỏi giá, đếm đồ vật'),
    (24, 'tong-ket-a1', 'Tổng kết sơ cấp 1', 'hội thoại đời thường đơn giản'),
    (25, 'tuong-lai', 'Tương lai -(으)ㄹ 거예요', 'nói dự định'),
    (26, 'muon-va-ru', 'Muốn -고 싶다, rủ -(으)ㄹ까요?', 'nói mong muốn, rủ rê'),
    (27, 'noi-cau', 'Nối câu -고, -지만, -아서/어서', 'nói câu dài hơn'),
    (28, 'kha-nang', 'Khả năng -(으)ㄹ 수 있다', 'nói “có thể”, “không thể”'),
    (29, 'on-tap-2', 'Ôn tập 2', 'kể kế hoạch cuối tuần'),
    (30, 'kinh-ngu-1', 'Kính ngữ (1)', 'nói lịch sự với người trên'),
    (31, 'duoi-trang-trong', 'Đuôi trang trọng 합니다체', 'nói kiểu tin tức, công sở'),
    (32, 'bat-quy-tac', 'Động từ bất quy tắc', 'chia ㅂ, ㄷ, ㅅ, 르, ㅎ'),
    (33, 'dinh-ngu', 'Định ngữ -(으)ㄴ/는/(으)ㄹ', 'nói “cái mà…”, “người mà…”'),
    (34, 'duong-di-giao-thong', 'Đường đi và giao thông', 'đi tàu điện ngầm, xe buýt'),
    (35, 'suc-khoe', 'Sức khoẻ, đi khám', 'tả triệu chứng, mua thuốc'),
    (36, 'dien-thoai-nhan-tin', 'Điện thoại và nhắn tin', 'đọc, viết tin nhắn KakaoTalk'),
    (37, 'ban-mal-xung-ho', 'Nói trống không 반말 và xưng hô', 'gọi 오빠, 언니, 선배 đúng chỗ'),
    (38, 'tong-ket-a2', 'Tổng kết sơ cấp 2', 'xử lý tình huống du lịch'),
    (39, 'phong-doan', 'Phỏng đoán -(으)ㄴ/는 것 같다, -겠-', 'nói “hình như”, “chắc là”'),
    (40, 'dieu-kien', 'Điều kiện -(으)면, -아/어도', 'nói “nếu”, “dù”'),
    (41, 'ly-do', 'Lý do -기 때문에, -(으)니까, -느라고', 'giải thích nguyên nhân'),
    (42, 'cau-gian-tiep', 'Câu gián tiếp', 'thuật lại lời người khác'),
    (43, 'bi-dong-sai-khien', 'Bị động và sai khiến', 'nói “bị…”, “bắt ai làm”'),
    (44, 'on-tap-3', 'Ôn tập 3', 'đọc một đoạn văn trung cấp'),
    (45, 'trai-nghiem', 'Trải nghiệm và thử làm', 'nói “đã từng”, “thử làm”'),
    (46, 'thay-doi', 'Thay đổi -게 되다, -아/어지다', 'nói “trở nên”, “được dịp”'),
    (47, 'han-han-va-han-viet', 'Từ Hán-Hàn và Hán-Việt', 'đoán nghĩa từ Hán hàng loạt'),
    (48, 'cong-viec', 'Công việc và phỏng vấn', 'nói về nghề, đi phỏng vấn'),
    (49, 'van-hoa', 'Văn hoá Hàn Quốc', 'Seollal, Chuseok, cách tính tuổi'),
    (50, 'tong-ket-b1', 'Tổng kết trung cấp 1', 'hội thoại và đọc hiểu B1'),
    (51, 'van-viet', 'Văn viết -다/-는다', 'viết nhật ký, bài luận ngắn'),
    (52, 'muc-dich', 'Mục đích -(으)려고, -기 위해서, -도록', 'nói “để…”'),
    (53, 'nhuong-bo', 'Nhượng bộ và đối lập', 'nói “dù vậy”, “trái lại”'),
    (54, 'hoi-tuong', 'Hồi tưởng -더-, -던', 'kể điều mình từng thấy'),
    (55, 'on-tap-4', 'Ôn tập 4', 'viết đoạn văn 200 chữ'),
    (56, 'doc-tin-tuc', 'Đọc tin tức và thông báo', 'đọc tin ngắn, thông báo'),
    (57, 'tuc-ngu-thanh-ngu', 'Tục ngữ và thành ngữ', 'hiểu 속담 và 사자성어'),
    (58, 'tu-moi-k-drama', 'Từ lóng và ngôn ngữ K-drama', 'nghe hiểu phim, show'),
    (59, 'luyen-de-topik', 'Luyện đề TOPIK II', 'làm quen dạng đề nghe, đọc, viết'),
    (60, 'tong-ket-b2', 'Tổng kết trung cấp 2', 'tự học tiếp sau khoá'),
]

PHASES = [
    (1, 10, 'Chặng 0 · Nhập môn', 'Chữ Hangeul', '40 chữ cái, cách ghép khối âm tiết, phụ âm cuối và các quy tắc biến âm. Học xong bạn đọc được mọi chữ Hàn, dù chưa hiểu nghĩa.'),
    (11, 24, 'Chặng 1 · TOPIK 1', 'Sơ cấp 1', 'Chào hỏi, giới thiệu, trợ từ, số đếm, đuôi câu 해요체, thì quá khứ, ăn uống, mua sắm.'),
    (25, 38, 'Chặng 2 · TOPIK 2', 'Sơ cấp 2', 'Dự định, mong muốn, nối câu, kính ngữ, đuôi trang trọng, bất quy tắc, giao thông, sức khoẻ, cách xưng hô.'),
    (39, 50, 'Chặng 3 · TOPIK 3', 'Trung cấp 1', 'Phỏng đoán, điều kiện, lý do, câu gián tiếp, bị động, từ Hán-Hàn đối chiếu Hán-Việt, công việc và văn hoá.'),
    (51, 60, 'Chặng 4 · TOPIK 4', 'Trung cấp 2', 'Văn viết, ngữ pháp trung cấp cao, đọc tin tức, tục ngữ, ngôn ngữ phim ảnh và luyện đề TOPIK II.'),
]


def fname(L):
    return f"bai-{L['no']:02d}-{L['slug']}.html"


def esc(s):
    return html.escape(plain(s), quote=True)


def render(L, prev, nxt):
    parts = [HEAD.format(title=f"Bài {L['no']} · {esc(L['title'])} · Tiếng Hàn · Nguyen Phan", desc=esc(L['lead']))]
    parts.append(f'''  <header class="hero" data-bg="{html.escape(L.get('bg', str(L['no'])))}">
    <span class="kicker"><a href="../">Chia sẻ</a> · <a href="./">Tiếng Hàn</a> · Bài {L['no']}</span>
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
        scripts.append('<script>window.KO_NEXT = ' + json.dumps(nxt_txt, ensure_ascii=False) + '; window.KO_QUIZ = ' + json.dumps(quiz, ensure_ascii=False) + ';</script>')
    if L.get('game'):
        g = [[ko, rom(rm), i, md(vn)] for ko, rm, i, vn in L["game"]]
        scripts.append('<script>window.KO_GAME = ' + json.dumps(g, ensure_ascii=False) + ';</script>')
    parts.append(TAIL.format(rail=THEME_BTNS.format(home='./', home_label='Về mục lục Tiếng Hàn'), scripts='\n'.join(scripts)))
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
    body = HEAD.format(title='Tiếng Hàn cho người Việt · 60 bài · Nguyen Phan',
                       desc='60 bài học tiếng Hàn cho người Việt, từ bảng chữ Hangeul tới trung cấp TOPIK 4. Có giọng đọc, hoạt hình thứ tự nét, phiên âm, hội thoại và bài tự kiểm tra.')
    body += '''  <header class="hero" data-bg="한글">
    <span class="kicker"><a href="../">Chia sẻ</a> · Tiếng Hàn</span>
    <h1>Tiếng Hàn cho người Việt</h1>
    <p class="lead">Không có thanh điệu, chữ viết học trong một tuần, và hơn nửa vốn từ là từ gốc Hán nghe na ná âm Hán-Việt. Cửa ải là ngữ pháp đảo ngược và các đuôi câu. 60 bài, đi từ chữ Hangeul tới trung cấp TOPIK 4.</p>
    <ul class="meta">
      <li><span>Số bài</span><b>60 bài · 5 chặng</b></li>
      <li><span>Mỗi bài</span><b>khoảng 45 phút</b></li>
      <li><span>Đích đến</span><b>trung cấp TOPIK 4</b></li>
    </ul>
  </header>

  <section class="card">
    <h2><small>Cách học</small>Ba bài một tuần, khoảng năm tháng</h2>
    <ul class="dots">
      <li>Học kỹ <strong>Chặng 0</strong>. Chữ Hangeul rất dễ, nhưng phát âm ba hàng phụ âm và các quy tắc biến âm thì cần luyện tai.</li>
      <li>Bấm vào <strong>ô chữ cái</strong> để xem hoạt hình thứ tự nét, rồi tự viết ra giấy vài lần.</li>
      <li>Phiên âm La-tinh chỉ là chiếc nạng. Đọc được chữ Hàn rồi thì bật <strong>Ẩn phiên âm</strong> ở thanh giọng đọc.</li>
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
    for mod in ('lessons_0', 'lessons_0b', 'lessons_1a', 'lessons_1b', 'lessons_2a', 'lessons_2b', 'lessons_3a', 'lessons_3b', 'lessons_4a', 'lessons_4b'):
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
