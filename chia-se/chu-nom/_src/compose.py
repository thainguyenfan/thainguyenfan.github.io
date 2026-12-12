"""Ghép nét chữ Nôm từ dữ liệu nét chữ Hán.

Nhiều chữ Nôm (Unicode Ext B trở đi) không có dữ liệu nét sẵn. Ta tách chữ
theo IDS (cjkvi-ids), lấy nét của từng bộ phận từ Make Me a Hanzi rồi ghép
lại. Nếu có một chữ Hán "cho mượn" mang đúng bộ phận ở đúng vị trí, ta lấy
nét từ chữ đó để giữ tỉ lệ tự nhiên.

Dữ liệu nguồn (tải về thư mục NOM_DATA, không đưa lên git):
  https://raw.githubusercontent.com/skishore/makemeahanzi/master/graphics.txt
  https://raw.githubusercontent.com/skishore/makemeahanzi/master/dictionary.txt
  https://raw.githubusercontent.com/cjkvi/cjkvi-ids/master/ids.txt

Toạ độ: ô 1024×1024, trục y hướng xuống.
"""
import json, re, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('NOM_DATA', '/private/tmp/claude-501/s/985539134946/scratchpad/dl')

TOK = re.compile(r'[MLQCZ]|-?\d+(?:\.\d+)?')
OPS2 = set('⿰⿱⿴⿵⿶⿷⿸⿹⿺⿻')
OPS3 = set('⿲⿳')

G, D, IDS = {}, {}, {}


def load_data():
    if G:
        return
    for line in open(os.path.join(DATA, 'graphics.txt'), encoding='utf-8'):
        o = json.loads(line)
        G[o['character']] = o
    for line in open(os.path.join(DATA, 'dictionary.txt'), encoding='utf-8'):
        o = json.loads(line)
        D[o['character']] = o
    for line in open(os.path.join(DATA, 'ids.txt'), encoding='utf-8'):
        if line.startswith('#') or line.startswith(';'):
            continue
        p = line.rstrip('\n').split('\t')
        if len(p) < 3:
            continue
        alts = [re.sub(r'\[[^\]]*\]', '', a) for a in p[2:]]
        pick = alts[0]
        for raw, a in zip(p[2:], alts):
            tag = raw.split('[')[1] if '[' in raw else ''
            if 'V' in tag:
                pick = a
                break
        IDS[p[1]] = pick
    bs = os.path.join(DATA, 'bs_ids.txt')  # BabelStone IDS: bổ sung chữ Ext G… mà cjkvi chưa có
    if os.path.exists(bs):
        for line in open(bs, encoding='utf-8-sig'):
            p = line.rstrip('\r\n').split('\t')
            if len(p) < 3 or not p[0].startswith('U+') or (p[1] in IDS and IDS[p[1]] != p[1]):
                continue
            cands = []
            for a in p[2:]:
                m = re.match(r'\^(.*)\$\(([^)]*)\)', a)
                if m and '{' not in m.group(1) and '㇯' not in m.group(1) and m.group(1) != p[1]:
                    cands.append((0 if 'V' in m.group(2) else 1, m.group(1)))
            if cands:
                IDS[p[1]] = sorted(cands)[0][1]
    extra = os.path.join(HERE, 'ids-extra.txt')  # IDS tự bổ sung cho chữ thiếu
    if os.path.exists(extra):
        for line in open(extra, encoding='utf-8'):
            p = line.split()
            if len(p) >= 2 and not line.startswith('#'):
                IDS[p[0]] = p[1]
    build_donors()


# ---------- IDS ----------
def parse_ids(s, i=0):
    c = s[i]
    if c in OPS2 or c in OPS3:
        n = 3 if c in OPS3 else 2
        kids, j = [], i + 1
        for _ in range(n):
            k, j = parse_ids(s, j)
            kids.append(k)
        return (c, kids), j
    return c, i + 1


def tree_of(s):
    try:
        t, _ = parse_ids(s)
        return t
    except IndexError:
        return None


# ---------- nét ----------
def parse_path(path):
    toks = TOK.findall(path)
    out, i = [], 0
    while i < len(toks):
        c = toks[i]; i += 1
        n = {'M': 1, 'L': 1, 'Q': 2, 'C': 3, 'Z': 0}[c]
        pts = []
        for _ in range(n):
            pts.append((float(toks[i]), 900 - float(toks[i + 1]))); i += 2
        out.append((c, pts))
    return out


def raw_strokes(ch, pick=None):
    g = G[ch]
    res = []
    for k, (p, m) in enumerate(zip(g['strokes'], g['medians'])):
        if pick is not None:
            mt = D[ch]['matches'][k]
            if not mt or tuple(mt[:len(pick)]) != tuple(pick):
                continue
        res.append({'o': parse_path(p), 'm': [(x, 900 - y) for x, y in m]})
    return res


def bbox(st):
    xs = [x for s in st for _, pts in s['o'] for x, _ in pts]
    ys = [y for s in st for _, pts in s['o'] for _, y in pts]
    return [min(xs), min(ys), max(xs), max(ys)]


def xform(st, f):
    return [dict(s, o=[(c, [f(x, y) for x, y in pts]) for c, pts in s['o']],
                 m=[f(x, y) for x, y in s['m']]) for s in st]


def fit(st, box, keep=False, aniso=1.6):
    sx0, sy0, sx1, sy1 = bbox(st)
    tx0, ty0, tx1, ty1 = box
    w, h = max(sx1 - sx0, 1), max(sy1 - sy0, 1)
    kx, ky = (tx1 - tx0) / w, (ty1 - ty0) / h
    if keep:
        k = min(kx, ky); kx = ky = k
    elif aniso:
        if kx > ky * aniso: kx = ky * aniso
        if ky > kx * aniso: ky = kx * aniso
    ox = tx0 + ((tx1 - tx0) - w * kx) / 2
    oy = ty0 + ((ty1 - ty0) - h * ky) / 2
    return xform(st, lambda x, y: (ox + (x - sx0) * kx, oy + (y - sy0) * ky))


# ---------- chữ cho mượn ----------
DONORS = {}  # (comp, op, pos) -> [donor]


def build_donors():
    for ch, d in D.items():
        if ch not in G or not d.get('matches') or not d.get('decomposition'):
            continue
        t = tree_of(d['decomposition'])
        if not isinstance(t, tuple):
            continue
        op, kids = t
        for pos, k in enumerate(kids):
            if isinstance(k, str) and k != '？':
                if not any(m and m[0] == pos for m in d['matches']):
                    continue
                DONORS.setdefault((k, op, pos), []).append(ch)
    for v in DONORS.values():
        v.sort(key=lambda c: len(G[c]['strokes']))


def donor_part(comp, op, pos):
    for ch in DONORS.get((comp, op, pos), []):
        st = raw_strokes(ch, (pos,))
        if st:
            return st
    return None


# ---------- ghép ----------
TOP, BOT, LEFT, RIGHT = 70, 960, 60, 964
ENCL = {  # ô của phần bên trong, theo tỉ lệ
    '⿴': (.27, .27, .73, .76), '⿵': (.26, .36, .74, .95), '⿶': (.24, .06, .76, .66),
    '⿷': (.30, .20, .95, .80), '⿸': (.36, .36, .96, .96), '⿹': (.05, .36, .64, .96),
    '⿺': (.36, .06, .96, .70), '⿻': (0, 0, 1, 1),
}
FULL = [LEFT, TOP, RIGHT, BOT]


class Missing(Exception):
    pass


def compose_node(node, depth=0):
    """List nét; mỗi nét có 'k' = chỉ số bộ phận cấp trên cùng."""
    if depth > 8:
        raise Missing('quá sâu')
    if isinstance(node, str):
        if node in SPECS:
            return manual(SPECS[node])
        if node in G:
            return raw_strokes(node)
        if node in IDS and IDS[node] != node:
            t = tree_of(IDS[node])
            if t is not None and t != node:
                return compose_node(t, depth + 1)
        raise Missing(node)
    op, kids = node
    parts = []
    for pos, k in enumerate(kids):
        st = donor_part(k, op, pos) if isinstance(k, str) else None
        if st is not None:
            parts.append((st, True))
        else:
            parts.append((compose_node(k, depth + 1), False))
    if op in '⿰⿲':
        return arrange(parts, axis=0)
    if op in '⿱⿳':
        return arrange(parts, axis=1)
    (a, na), (b, nb) = parts
    outer = kids[0] if isinstance(kids[0], str) else ''
    if op == '⿺' and not (na and nb) and outer not in '辶廴⻌⻍走是麥鬼毛' :
        return tail_wrap(a, b)
    if not (na and nb):
        if not na:
            a = fit(a, FULL)
        bx = ENCL[op]
        box = [LEFT + bx[0] * (RIGHT - LEFT), TOP + bx[1] * (BOT - TOP),
               LEFT + bx[2] * (RIGHT - LEFT), TOP + bx[3] * (BOT - TOP)]
        b = fit(b, box, aniso=1.4)
    a = [dict(s, k=0) for s in a]
    b = [dict(s, k=1) for s in b]
    if op == '⿶' or (op == '⿺' and outer in '辶廴⻌⻍'):
        return b + a                      # viết phần trong trước
    if op == '⿴' and outer in '囗口' and len(a) >= 3:
        return a[:-1] + b + a[-1:]        # vào nhà trước, đóng cửa sau
    return a + b


def tail_wrap(a, b):
    """⿺ kiểu 巴/九/竜: nét móc cuối của phần ngoài kéo dài, ôm phía dưới phần trong."""
    W, H = RIGHT - LEFT, BOT - TOP
    a = fit(a, [LEFT + .02 * W, TOP, LEFT + .52 * W, BOT], aniso=None)
    last = a[-1]
    bottom = max(last['m'], key=lambda p: p[1])
    x_from = bottom[0] - 10
    maxx = max(x for _, pts in last['o'] for x, _ in pts)
    a[-1] = stretch_tail(last, x_from, (RIGHT - 10) - maxx)
    tail_top = min(y for _, pts in a[-1]['o'] for x, y in pts if x > x_from + 80) if any(
        x > x_from + 80 for _, pts in a[-1]['o'] for x, _ in pts) else BOT - 120
    b = fit(b, [LEFT + .57 * W, TOP + .14 * H, RIGHT - .03 * W, tail_top - .05 * H], aniso=1.5)
    a = [dict(s, k=0) for s in a]
    b = [dict(s, k=1) for s in b]
    return a[:-1] + b + a[-1:]


def arrange(parts, axis):
    """Xếp các phần theo chiều ngang (axis=0) hoặc dọc (axis=1)."""
    n = len(parts)
    lo, hi = (LEFT, RIGHT) if axis == 0 else (TOP, BOT)
    olo, ohi = (TOP, BOT) if axis == 0 else (LEFT, RIGHT)
    gap = 24
    cnt = [len(st) for st, _ in parts]
    total = hi - lo - gap * (n - 1)
    # phần theo số nét (bộ phận nhiều nét rộng hơn), trộn với kích thước tự nhiên của chữ cho mượn
    w = sum(c ** .7 for c in cnt)
    share = [total * c ** .7 / w for c in cnt]
    sizes = []
    for (st, nat), sh in zip(parts, share):
        b = bbox(st)
        sizes.append(.5 * (b[2 + axis] - b[axis]) + .5 * sh if nat else sh)
    sizes = [max(sz, total * (.28 if nat else .34)) for sz, (_, nat) in zip(sizes, parts)]
    scale = total / sum(sizes)
    sizes = [sz * scale for sz in sizes]
    out, cur = [], lo
    for i, (st, nat) in enumerate(parts):
        a, b = cur, cur + sizes[i]
        bb = bbox(st)
        if nat:
            o0, o1 = bb[1 - axis], bb[3 - axis]
            # không để bộ phận quá thấp/hẹp so với chiều kia
            m = (.1 if cnt[i] >= 4 else .22) * (ohi - olo)
            o0, o1 = min(o0, olo + m), max(o1, ohi - m)
        else:
            o0, o1 = olo, ohi
        box = [a, o0, b, o1] if axis == 0 else [o0, a, o1, b]
        st2 = fit(st, box, aniso=1.8 if nat else 2.6)
        out += [dict(s, k=i) for s in st2]
        cur = b + gap
    return out


# ---------- chỉnh tay ----------
def stretch_tail(st, x_from, shift):
    return xform([st], lambda x, y: (x if x < x_from else x + shift, y))[0]


def manual(spec):
    allst = []
    for i, part in enumerate(spec['parts']):
        src = part['src']
        if src in G:
            st = raw_strokes(src, part.get('pick'))
        else:
            st = compose_node(tree_of(IDS[src]))
        st = fit(st, [v * 1024 for v in part['box']], keep=part.get('keep', False), aniso=None)
        if 'stretch' in part:
            j, xf, sh = part['stretch']
            st[j] = stretch_tail(st[j], xf * 1024, sh * 1024)
        allst += [dict(s, k=part.get('k', i)) for s in st]
    if 'order' in spec:
        allst = [allst[i] for i in spec['order']]
    return allst


SPECS = {}
SPEC_FILE = os.path.join(HERE, 'specs.json')
if os.path.exists(SPEC_FILE):
    SPECS.update(json.load(open(SPEC_FILE, encoding='utf-8')))


def char_strokes(ch):
    st = _char_strokes(ch)
    b = bbox(st)
    if b[2] - b[0] < .6 * (RIGHT - LEFT) and b[3] - b[1] < .6 * (BOT - TOP):
        st = fit(st, [LEFT + 60, TOP + 60, RIGHT - 60, BOT - 60], keep=True)  # bộ thủ đứng riêng: phóng to
    return st


def _char_strokes(ch):
    load_data()
    if ch in SPECS:
        return manual(SPECS[ch])
    if ch in G:
        st = raw_strokes(ch)
        d = D.get(ch)
        if d and d.get('matches') and len(d['matches']) == len(st):
            for s, m in zip(st, d['matches']):
                s['k'] = m[0] if m else -1
        return st
    if ch in IDS and IDS[ch] != ch:
        t = tree_of(IDS[ch])
        if t is not None and t != ch:
            return compose_node(t)
    raise Missing(ch)


def fmt(v):
    return str(int(round(v)))


def export(st):
    out = {'s': [' '.join(c + ''.join(' ' + fmt(x) + ' ' + fmt(y) for x, y in pts) for c, pts in s['o']) for s in st],
           'm': [[[int(round(x)), int(round(y))] for x, y in s['m']] for s in st]}
    ks = [s.get('k', -1) for s in st]
    if any(k is not None and k >= 0 for k in ks):
        out['k'] = ''.join(str(k) if k is not None and 0 <= k <= 9 else '-' for k in ks)
    return out


def build(chars):
    load_data()
    out, missing = {}, []
    for ch in chars:
        if ch in out:
            continue
        try:
            out[ch] = export(char_strokes(ch))
        except Missing as e:
            missing.append((ch, str(e)))
    return out, missing


def contact(chars, path, cols=7):
    data, missing = build(chars)
    keys = []
    for c in chars:
        if c in data and c not in keys:
            keys.append(c)
    cell = 1100
    body = ''
    for i, c in enumerate(keys):
        x, y = (i % cols) * cell, (i // cols) * (cell + 160)
        body += (f'<g transform="translate({x} {y})"><rect width="1024" height="1024" fill="#fff" stroke="#ccc" stroke-width="8"/>'
                 + ''.join(f'<path d="{p}" fill="#222"/>' for p in data[c]['s'])
                 + f'<text x="512" y="1135" font-size="110" text-anchor="middle" fill="#c00">{i}</text></g>')
    rows = (len(keys) + cols - 1) // cols
    W, H = cols * cell, rows * (cell + 160)
    open(path, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W // 8}" height="{H // 8}"><rect width="{W}" height="{H}" fill="#eee"/>{body}</svg>')
    return keys, missing


if __name__ == '__main__':
    keys, missing = contact(list(sys.argv[2]), sys.argv[1])
    print(''.join(keys)); print('missing', missing)
