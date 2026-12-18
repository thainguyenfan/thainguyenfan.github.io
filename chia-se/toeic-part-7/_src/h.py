"""Hàm viết tắt để soạn bài tập (TOEIC Part 6, dùng lại từ Part 5).

F("The *informations|information* is useful.", why)   tìm lỗi sai: *sai|đúng*, dấu _ trong cụm = khoảng trắng
S("We have *already* finished.", why)                  săn dấu hiệu: mọi *từ* là manh mối
O("The new manager | will start | on Monday", vn)      sắp xếp: tách theo | nếu có, không thì theo khoảng trắng
"""
import re


def _toks(s):
    return s.split()


def F(s, why):
    toks, bad, fix = [], None, None
    for i, t in enumerate(_toks(s)):
        m = re.match(r'^(.*)\*(.+?)\|(.+?)\*(.*)$', t)
        if m:
            bad, fix = i, m.group(3).replace('_', ' ')
            t = m.group(1) + m.group(2).replace('_', ' ') + m.group(4)
        toks.append(t)
    assert bad is not None, s
    return {'t': toks, 'bad': bad, 'fix': fix, 'why': why}


def S(s, why):
    toks, hit = [], []
    for i, t in enumerate(_toks(s)):
        if '*' in t:
            hit.append(i)
            t = t.replace('*', '')
        toks.append(t.replace('_', ' '))
    assert hit, s
    return {'t': toks, 'hit': hit, 'why': why}


def O(s, vn='', alt=None, why=''):
    w = [x.strip() for x in s.split('|')] if '|' in s else s.split()
    d = {'w': w, 'vn': vn}
    if alt:
        d['alt'] = alt
    if why:
        d['why'] = why
    return d


def sort(title, buckets, groups, hint=None):
    """buckets: [(tên, loại)], groups: [[từ…] cho từng nhóm]"""
    d = {'type': 'sort', 'title': title, 'buckets': [{'name': n, 'pos': p} for n, p in buckets],
         'items': [{'w': w, 'b': i} for i, g in enumerate(groups) for w in g]}
    if hint:
        d['hint'] = hint
    return d


def speed(title, cats, groups, secs=45, whys=None):
    """groups: [[từ…] cho từng nhóm]; từ có thể là (từ, giải_thích)"""
    items = []
    for i, g in enumerate(groups):
        for w in g:
            if isinstance(w, tuple):
                items.append({'w': w[0], 'c': i, 'why': w[1]})
            else:
                items.append({'w': w, 'c': i})
    return {'type': 'speed', 'title': title, 'cats': [{'name': n, 'pos': p} for n, p in cats], 'items': items, 'secs': secs}


def fill(title, lines, extra=(), hint=None):
    """lines: [(câu có ___, đáp án)]"""
    d = {'type': 'fill', 'title': title, 'lines': [{'s': s, 'a': a} for s, a in lines], 'extra': list(extra)}
    if hint:
        d['hint'] = hint
    return d


def order(title, items, hint=None):
    d = {'type': 'order', 'title': title, 'items': items}
    if hint:
        d['hint'] = hint
    return d


def fix(title, items):
    return {'type': 'fix', 'title': title, 'items': items}


def spot(title, items, hint=None):
    d = {'type': 'spot', 'title': title, 'items': items}
    if hint:
        d['hint'] = hint
    return d


def match(title, pairs, hint=None):
    d = {'type': 'match', 'title': title, 'pairs': [list(p) for p in pairs]}
    if hint:
        d['hint'] = hint
    return d


def flip(title, cards):
    return {'type': 'flip', 'title': title, 'cards': [{'f': f, 'b': b} for f, b in cards]}


def typ(title, items, hint=None):
    """items: [(câu/đề, [đáp án chấp nhận], giải thích)]"""
    d = {'type': 'type', 'title': title, 'items': [{'q': q, 'a': a if isinstance(a, list) else [a], 'why': w} for q, a, w in items]}
    if hint:
        d['hint'] = hint
    return d


def para(title, items, hint=None):
    """Sắp xếp câu thành đoạn văn (dọc). items: [([câu theo đúng thứ tự…], ghi_chú)]"""
    d = {'type': 'order', 'vert': True, 'title': title, 'items': [{'w': ws, 'vn': vn} for ws, vn in items],
         'hint': hint or 'Chạm từng câu theo đúng thứ tự để xếp thành đoạn văn (hoặc kéo thả). Chạm câu đã xếp để trả xuống.'}
    return d


def insert(title, items, hint=None):
    """Kéo câu vào đúng vị trí trong đoạn. items: [([câu…], vị_trí, câu_chèn, giải_thích)]; vị_trí 0 = trước câu đầu."""
    d = {'type': 'insert', 'title': title, 'items': [{'ss': ss, 'at': at, 's': s, 'why': why} for ss, at, s, why in items]}
    if hint:
        d['hint'] = hint
    return d
