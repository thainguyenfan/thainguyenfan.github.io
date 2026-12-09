#!/usr/bin/env python3
"""Dựng các trang "Văn hoá chêm" — truyện chêm tiếng Anh về văn hoá Việt Nam
(tuồng, cải lương, hát xoan, chèo, rối nước, quan họ, ca trù, nhã nhạc, đờn ca tài tử, hát then, cồng chiêng).

Chạy:  python3 chia-se/van-hoa-chem/_src/build.py

Dữ liệu: _src/data/*.json — mỗi file là MỘT loại hình:
  {"form": {...thông tin loại hình...}, "lessons": [...bài...]}
  _src/data/_sap-co.json — danh sách loại hình sắp có (chỉ hiện ở trang mục lục).

Cú pháp gọn trong lời truyện (giống Cổ tích chêm):
  [text|n]        từ chêm, n = số thứ tự thẻ từ (IPA lấy từ thẻ)
  [text|n|ipa]    như trên nhưng tự ghi IPA (khi từ đã đổi dạng)
  *...*           (trong ipa của thẻ) âm tiết nhấn, hiện màu cam
  **word**        chữ in đậm
  {ipa}           IPA trong mẹo: <span class="ipa">/ipa/</span>

Tranh: mỗi cảnh {"bg": "stage" | "dinh" | "backstage" | "forest" | "land" | "night" | "lake" | "citadel" | "hall" | "banlang" | "rong" | …, "items": [[tên, x, y, rộng, cao, tuỳ chọn], ...]}
  trong khung 240×150. tên = id hình (bỏ tiền tố "a-") trong _src/art*.svg (mỗi loại hình một file) hoặc co-tich/_src/art.svg.
  tuỳ chọn: "flip", "rot:-15", "flip rot:10".

Nhìn kỹ (chân dung lớn có chú thích): "look": {"intro": "...", "figures": [{"art": "h-red", "label": "...",
  "notes": [{"x": 100, "y": 90, "en": "helmet", "ipa": "ˈhel.mət", "vi": "Mão tướng", "note": "..."}]}]}
  x, y tính theo khung của hình (đầu: 200×220, toàn thân: 120×200).
"""
import html, json, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
TPL = (SRC / 'template.html').read_text(encoding='utf-8')
# Hình của Cổ tích chêm dùng chung; hình của mục này ghi đè nếu trùng tên
ART_SRC = (OUT.parent / 'co-tich' / '_src' / 'art.svg').read_text(encoding='utf-8') + \
          ''.join(f.read_text(encoding='utf-8') for f in sorted(SRC.glob('art*.svg')))
ART = {}
for m in re.finditer(r'<(symbol|mask) id="(a-[\w-]+)".*?</\1>', ART_SRC, re.S):
    ART[m.group(2)] = m.group(0)
VIEWBOX = {k: re.search(r'viewBox="([^"]+)"', v).group(1) for k, v in ART.items() if 'viewBox="' in v[:120]}
ART_IDS = {k[2:] for k in ART}
SAY = '<svg aria-hidden="true"><use href="#i-say"/></svg>'
POS = {'n': 'danh từ', 'v': 'động từ', 'adj': 'tính từ', 'adv': 'trạng từ', 'prep': 'giới từ', 'phr': 'cụm từ'}

def art_defs(html_text):
    need, todo = set(), re.findall(r'#(a-[\w-]+)', html_text)
    while todo:
        k = todo.pop()
        if k in need or k not in ART:
            continue
        need.add(k)
        todo += re.findall(r'#(a-[\w-]+)', ART[k])
    return '\n'.join('  ' + ART[k] for k in ART if k in need)

def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def esc(s):
    return html.escape(s, quote=True)

def inline(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b lang="en">\1</b>', s)
    s = re.sub(r'\{(.+?)\}', r'<span class="ipa">/\1/</span>', s)
    return s

def plain(s):
    return re.sub(r'\*\*(.+?)\*\*', r'\1', s)

def ipa_card(ipa):
    return '/' + re.sub(r'\*(.+?)\*', r'<em>\1</em>', esc(ipa)) + '/'

def ipa_plain(ipa):
    return ipa.replace('*', '').replace('.', '')

def say_btn(text, label):
    return f'<button class="say tts" type="button" data-say="{esc(text)}" aria-label="{esc(label)}">{SAY}</button>'

# ---------- Phông nền cảnh (240×150): (phía sau, phía trước) ----------
SKY = ('<rect width="240" height="150" fill="#E0F2FE"/>'
       '<circle cx="212" cy="26" r="13" fill="#FDE68A"/>'
       '<g fill="#fff" opacity=".9"><ellipse cx="44" cy="24" rx="16" ry="6"/><ellipse cx="56" cy="20" rx="10" ry="6"/>'
       '<ellipse cx="150" cy="16" rx="13" ry="5"/></g>')
STARS = ('<g fill="#FDE68A"><circle cx="24" cy="20" r="1.6"/><circle cx="70" cy="34" r="1.2"/><circle cx="120" cy="12" r="1.6"/>'
         '<circle cx="168" cy="30" r="1.2"/><circle cx="226" cy="18" r="1.4"/><circle cx="196" cy="48" r="1"/><circle cx="12" cy="58" r="1.2"/></g>')
LANTERNS = ('<path d="M0 10 Q60 26 120 12 Q180 26 240 10" stroke="#78350F" stroke-width="1.2" fill="none"/>'
            + ''.join(f'<use href="#a-lantern" x="{x}" y="{y}" width="16" height="16"/>' for x, y in ((22, 14), (62, 18), (104, 14), (146, 15), (188, 18), (222, 12))))
CURTAIN_BACK = ('<rect width="240" height="150" fill="#5B0F0F"/>'
                '<rect width="240" height="116" fill="#7F1D1D"/>'
                + ''.join(f'<path d="M{x} 10 V116" stroke="#991B1B" stroke-width="7" opacity=".7"/>' for x in range(14, 240, 22))
                + '<rect y="112" width="240" height="38" fill="#B45309"/>'
                '<path d="M0 124 H240 M0 137 H240" stroke="#92400E" stroke-width="1.4"/>'
                '<path d="M40 112 L30 150 M100 112 L96 150 M160 112 L164 150 M220 112 L230 150" stroke="#92400E" stroke-width="1"/>')
CURTAIN_FRONT = ('<path d="M0 0 H240 V12 Q230 20 220 12 Q210 20 200 12 Q190 20 180 12 Q170 20 160 12 Q150 20 140 12 Q130 20 120 12 '
                 'Q110 20 100 12 Q90 20 80 12 Q70 20 60 12 Q50 20 40 12 Q30 20 20 12 Q10 20 0 12 Z" fill="#E0A526"/>'
                 '<path d="M0 12 C14 40 12 90 20 120 L0 120 Z M240 12 C226 40 228 90 220 120 L240 120 Z" fill="#B91C1C"/>')
BG = {
    'land': (SKY + '<ellipse cx="120" cy="158" rx="175" ry="38" fill="#BBF7D0"/>'
             '<ellipse cx="40" cy="140" rx="60" ry="14" fill="#A7F3D0"/>', ''),
    'night': ('<rect width="240" height="150" fill="#1E1B4B"/>' + STARS +
              '<ellipse cx="120" cy="164" rx="175" ry="34" fill="#312E81"/>', ''),
    'stage': (CURTAIN_BACK, CURTAIN_FRONT),
    'dinh': ('<rect width="240" height="150" fill="#1E1B4B"/>' + STARS +
             '<use href="#a-dinh" x="64" y="6" width="112" height="112"/>'
             '<rect y="112" width="240" height="38" fill="#57351F"/><ellipse cx="120" cy="118" rx="130" ry="8" fill="#6B4226"/>',
             LANTERNS),
    'backstage': ('<rect width="240" height="150" fill="#FBE3C4"/>'
                  '<rect y="96" width="240" height="54" fill="#C08552"/><path d="M0 96 H240" stroke="#92400E" stroke-width="3"/>'
                  '<path d="M0 110 H240 M0 126 H240" stroke="#A86F3F" stroke-width="1.2"/>'
                  '<path d="M150 14 H236" stroke="#92400E" stroke-width="3" stroke-linecap="round"/>'
                  '<use href="#a-costume" x="160" y="10" width="34" height="40"/><use href="#a-costume" x="196" y="10" width="34" height="40"/>', ''),
    'warm': ('<rect width="240" height="150" fill="#FBE3C4"/><rect y="104" width="240" height="46" fill="#D9A066"/>'
             '<path d="M0 104 H240" stroke="#92400E" stroke-width="3"/><path d="M0 120 H240 M0 136 H240" stroke="#B9824F" stroke-width="1.2"/>', ''),
    'hill': (SKY + '<path d="M-10 150 C30 90 70 70 110 76 C150 82 190 96 250 150 Z" fill="#84CC16"/>'
             '<path d="M-10 150 C40 112 90 104 130 112 C170 120 210 130 250 150 Z" fill="#65A30D"/>'
             '<use href="#a-temple-hill" x="150" y="12" width="84" height="84"/>'
             '<use href="#a-peach" x="-6" y="0" width="64" height="64"/>', ''),
    'chieu': (SKY + '<path d="M6 58 C40 56 56 42 64 30 H176 C184 42 200 56 234 58 L226 66 H14 Z" fill="#7C2D12"/>'
              '<path d="M58 30 C52 22 44 20 38 22 M182 30 C188 22 196 20 202 22" stroke="#7C2D12" stroke-width="5" fill="none" stroke-linecap="round"/>'
              '<rect x="14" y="66" width="212" height="30" fill="#FDE7C3"/>'
              '<g fill="#B91C1C"><rect x="34" y="66" width="8" height="30"/><rect x="92" y="66" width="8" height="30"/><rect x="140" y="66" width="8" height="30"/><rect x="198" y="66" width="8" height="30"/></g>'
              '<rect y="96" width="240" height="54" fill="#D6C2A0"/>'
              '<path d="M50 104 H190 L206 146 H34 Z" fill="#DC2626"/><path d="M56 108 H184 L198 142 H42 Z" fill="none" stroke="#FACC15" stroke-width="2"/>', ''),
    'pond': (SKY + '<path d="M40 38 C52 36 60 28 64 20 H176 C180 28 188 36 200 38 L194 44 H46 Z" fill="#B91C1C"/>'
             '<path d="M58 20 C54 12 48 10 44 12 M182 20 C186 12 192 10 196 12" stroke="#B91C1C" stroke-width="4" fill="none" stroke-linecap="round"/>'
             '<path d="M26 58 C42 56 50 48 54 42 H186 C190 48 198 56 214 58 L208 64 H32 Z" fill="#991B1B"/>'
             '<rect x="40" y="64" width="160" height="32" fill="#CA8A04"/>'
             '<path d="M40 70 H200 M40 76 H200 M40 82 H200 M40 88 H200" stroke="#A16207" stroke-width="1.2"/>'
             '<g fill="#B45309"><rect x="36" y="64" width="6" height="32"/><rect x="198" y="64" width="6" height="32"/></g>'
             '<path d="M0 94 H240 V150 H0 Z" fill="#38BDF8"/>'
             '<path d="M0 114 Q20 108 40 114 T80 114 T120 114 T160 114 T200 114 T240 114" stroke="#E0F2FE" stroke-width="2" fill="none"/>', ''),
    'clstage': ('<rect width="240" height="150" fill="#5B0F0F"/>'
                '<rect x="10" y="10" width="220" height="104" fill="#BAE6FD"/>'
                '<circle cx="196" cy="34" r="11" fill="#FDE68A"/>'
                '<path d="M10 78 Q120 66 230 80 V114 H10 Z" fill="#7DD3FC"/>'
                '<path d="M10 74 Q60 64 110 74" stroke="#65A30D" stroke-width="9" fill="none"/>'
                '<use href="#a-palm" x="24" y="10" width="60" height="64"/><use href="#a-palm" x="60" y="22" width="44" height="52"/>'
                '<path d="M130 86 L150 66 L186 66 L204 86 M136 80 V96 M198 80 V96 M150 66 L142 96 M186 66 L192 96" stroke="#78350F" stroke-width="2.2" fill="none"/>'
                '<rect y="112" width="240" height="38" fill="#7C4A2A"/><path d="M0 124 H240 M0 137 H240" stroke="#5C341C" stroke-width="1.4"/>',
                CURTAIN_FRONT),
    'river': (SKY + '<use href="#a-palm" x="-6" y="30" width="70" height="78"/><use href="#a-palm" x="170" y="26" width="76" height="84"/>'
              '<path d="M0 100 Q60 92 120 98 T240 96 V150 H0 Z" fill="#60A5FA"/>'
              '<path d="M0 104 Q60 96 120 102 T240 100" stroke="#65A30D" stroke-width="8" fill="none"/>'
              '<path d="M30 126 q6 -3 12 0 M120 132 q6 -3 12 0 M200 124 q6 -3 12 0" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>', ''),
    'lake': (SKY + '<path d="M-10 92 C30 70 70 66 110 78 C150 64 200 66 250 90 V150 H-10 Z" fill="#84CC16"/>'
             '<use href="#a-village-gate" x="150" y="40" width="70" height="70"/>'
             '<path d="M0 100 Q60 92 120 98 T240 96 V150 H0 Z" fill="#7DD3FC"/>'
             '<path d="M20 120 q8 -4 16 0 M110 130 q8 -4 16 0 M190 118 q8 -4 16 0" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>', ''),
    'citadel': (SKY + '<rect y="96" width="240" height="54" fill="#D6D3D1"/><path d="M0 96 H240" stroke="#A8A29E" stroke-width="3"/>'
                '<use href="#a-ngomon" x="60" y="6" width="120" height="96"/>'
                '<path d="M0 124 H240 M0 138 H240" stroke="#E7E5E4" stroke-width="1.4"/>', ''),
    'hall': ('<rect width="240" height="150" fill="#7F1D1D"/>'
             + ''.join(f'<rect x="{x}" y="0" width="12" height="112" fill="#991B1B"/><path d="M{x} 0 V112 M{x + 12} 0 V112" stroke="#CA8A04" stroke-width="1.4"/>' for x in (16, 112, 212))
             + '<path d="M0 22 H240" stroke="#CA8A04" stroke-width="5"/>'
             '<rect y="112" width="240" height="38" fill="#57351F"/><path d="M40 118 H200 L214 146 H26 Z" fill="#DC2626"/>'
             '<path d="M46 122 H194 L204 142 H36 Z" fill="none" stroke="#FACC15" stroke-width="1.6"/>', LANTERNS),
    'banlang': (SKY + '<path d="M-10 110 L40 40 L80 90 L130 30 L190 96 L220 60 L250 110 Z" fill="#4D7C0F"/>'
                '<path d="M-10 120 C40 100 100 98 250 116 V150 H-10 Z" fill="#65A30D"/>'
                '<path d="M0 132 C60 122 140 124 240 134" stroke="#A3E635" stroke-width="3" fill="none"/>'
                '<use href="#a-nhasan" x="164" y="58" width="70" height="70"/>', ''),
    'rong': ('<rect width="240" height="150" fill="#1E1B4B"/>' + STARS +
             '<path d="M-10 110 C30 90 60 88 100 98 C140 84 190 86 250 104 V150 H-10 Z" fill="#14532D"/>'
             '<use href="#a-nharong" x="150" y="12" width="84" height="100"/>'
             '<rect y="118" width="240" height="32" fill="#78350F"/>', ''),
    'forest': ('<rect width="240" height="150" fill="#0F172A"/>' + STARS +
               '<circle cx="196" cy="30" r="14" fill="#FEF3C7"/><circle cx="190" cy="26" r="14" fill="#0F172A"/>'
               '<g fill="#14532D"><path d="M0 120 L20 50 L40 120 Z"/><path d="M28 120 L54 30 L80 120 Z"/><path d="M170 120 L196 40 L222 120 Z"/><path d="M206 120 L226 60 L246 120 Z"/></g>'
               '<rect y="114" width="240" height="36" fill="#1E3A2B"/>', ''),
}

def use(item, errs, where):
    name, x, y, w, h = item[:5]
    opt = item[5] if len(item) > 5 else ''
    if name not in ART_IDS:
        errs.append(f'{where}: chưa có hình “{name}”')
    tf = []
    m = re.search(r'rot:(-?\d+(?:\.\d+)?)', opt)
    if m:
        tf.append(f'rotate({m.group(1)} {x + w / 2:g} {y + h / 2:g})')
    if 'flip' in opt:
        tf.append(f'translate({2 * x + w:g} 0) scale(-1 1)')
    u = f'<use href="#a-{name}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    return f'<g transform="{" ".join(tf)}">{u}</g>' if tf else u

def scene_svg(sc, errs, where, label):
    back, front = BG.get(sc.get('bg', 'stage'), BG['stage'])
    items = ''.join(use(it, errs, where) for it in sc['items'])
    return (f'<svg viewBox="0 0 240 150" role="img" aria-label="{esc(label)}">'
            f'{back}{items}{front}</svg>')

COVER_BG = {
    'stage': '<rect width="120" height="120" fill="#7F1D1D"/><path d="M0 0 H120 V10 Q110 18 100 10 Q90 18 80 10 Q70 18 60 10 Q50 18 40 10 Q30 18 20 10 Q10 18 0 10 Z" fill="#E0A526"/><rect y="96" width="120" height="24" fill="#B45309"/>',
    'night': '<rect width="120" height="120" fill="#1E1B4B"/><g fill="#FDE68A"><circle cx="20" cy="22" r="1.4"/><circle cx="96" cy="16" r="1.4"/><circle cx="104" cy="60" r="1.2"/></g><ellipse cx="60" cy="130" rx="80" ry="24" fill="#312E81"/>',
    'warm': '<rect width="120" height="120" fill="#FBE3C4"/><rect y="90" width="120" height="30" fill="#C08552"/>',
    'forest': '<rect width="120" height="120" fill="#0F172A"/><circle cx="96" cy="24" r="10" fill="#FEF3C7"/><g fill="#14532D"><path d="M0 110 L16 50 L32 110 Z"/><path d="M90 110 L106 44 L122 110 Z"/></g>',
    'land': '<rect width="120" height="120" fill="#E0F2FE"/><ellipse cx="60" cy="128" rx="80" ry="26" fill="#BBF7D0"/>',
    'hill': '<rect width="120" height="120" fill="#E0F2FE"/><path d="M-10 120 C20 80 60 70 130 120 Z" fill="#84CC16"/>',
    'chieu': '<rect width="120" height="120" fill="#FEF3C7"/><path d="M10 120 L24 84 H96 L110 120 Z" fill="#DC2626"/>',
    'pond': '<rect width="120" height="120" fill="#E0F2FE"/><rect y="20" width="120" height="16" fill="#B91C1C"/><path d="M0 84 Q60 76 120 84 V120 H0 Z" fill="#38BDF8"/>',
    'clstage': '<rect width="120" height="120" fill="#BAE6FD"/><path d="M0 80 Q60 70 120 82 V120 H0 Z" fill="#7DD3FC"/><path d="M0 0 H120 V10 Q110 18 100 10 Q90 18 80 10 Q70 18 60 10 Q50 18 40 10 Q30 18 20 10 Q10 18 0 10 Z" fill="#E0A526"/>',
    'river': '<rect width="120" height="120" fill="#E0F2FE"/><path d="M0 84 Q60 76 120 84 V120 H0 Z" fill="#60A5FA"/>',
    'lake': '<rect width="120" height="120" fill="#E0F2FE"/><path d="M0 70 C30 56 80 56 120 68 V120 H0 Z" fill="#84CC16"/><path d="M0 88 Q60 80 120 88 V120 H0 Z" fill="#7DD3FC"/>',
    'citadel': '<rect width="120" height="120" fill="#E0F2FE"/><rect y="88" width="120" height="32" fill="#D6D3D1"/>',
    'hall': '<rect width="120" height="120" fill="#7F1D1D"/><path d="M0 14 H120" stroke="#CA8A04" stroke-width="4"/><rect y="92" width="120" height="28" fill="#57351F"/>',
    'banlang': '<rect width="120" height="120" fill="#E0F2FE"/><path d="M-10 100 L30 50 L60 84 L90 40 L130 100 Z" fill="#4D7C0F"/><rect y="96" width="120" height="24" fill="#65A30D"/>',
    'rong': '<rect width="120" height="120" fill="#1E1B4B"/><g fill="#FDE68A"><circle cx="20" cy="22" r="1.4"/><circle cx="96" cy="16" r="1.4"/></g><rect y="96" width="120" height="24" fill="#78350F"/>',
}

def cover_svg(items, errs, where, label, bg='stage'):
    inner = ''.join(use(it, errs, where) for it in items)
    return (f'<svg viewBox="0 0 120 120" role="img" aria-label="{esc(label)}">'
            f'{COVER_BG.get(bg, COVER_BG["stage"])}{inner}</svg>')

def icon(name, errs, where, cls='ic'):
    if name not in ART_IDS:
        errs.append(f'{where}: chưa có hình “{name}”')
    return f'<svg class="{cls}" viewBox="0 0 120 120" aria-hidden="true"><use href="#a-{name}" width="120" height="120"/></svg>'

# ---------- Nội dung ----------
def story_text(p, vocab, errs, no, used):
    def kw(m):
        text, n, ipa = m.group(1), int(m.group(2)), m.group(3)
        if not 1 <= n <= len(vocab):
            errs.append(f'bài {no}: [{text}|{n}] vượt số từ'); return esc(text)
        used.add(n)
        ipa = ipa if ipa else ipa_plain(vocab[n - 1]['ipa'])
        return (f'<ruby><span class="kw" lang="en" data-i="{n}">{esc(text)}<sup>{n}</sup></span>'
                f'<rt class="ipa">{esc(ipa)}</rt></ruby>')
    out = ''
    for part in re.split(r'(\[[^\]|]+\|\d+(?:\|[^\]]+)?\])', p):
        m = re.fullmatch(r'\[([^\]|]+)\|(\d+)(?:\|([^\]]+))?\]', part)
        out += kw(m) if m else esc(part)
    return out

def scenes_html(L, errs, no):
    used, out = set(), []
    for k, s in enumerate(L['story'], 1):
        pic = scene_svg(s['scene'], errs, f'bài {no} cảnh {k}', s.get('alt', f'Tranh cảnh {k}'))
        out.append(f'''        <div class="scene">
          <figure class="pic">{pic}</figure>
          <p>{story_text(s['text'], L['vocab'], errs, no, used)}</p>
        </div>''')
    missing = set(range(1, len(L['vocab']) + 1)) - used
    if missing:
        errs.append(f'bài {no}: từ {sorted(missing)} không có trong truyện')
    return '\n'.join(out)

def look_html(L, errs, no):
    look = L.get('look')
    if not look:
        return ''
    figs = []
    k = 0
    for f in look['figures']:
        name = f['art']
        if 'a-' + name not in VIEWBOX:
            errs.append(f'bài {no}: chưa có hình “{name}” cho phần Nhìn kỹ'); continue
        vx, vy, vw, vh = (float(v) for v in VIEWBOX['a-' + name].split())
        r = vw * 0.04
        pins, items = [], []
        for n in f['notes']:
            k += 1
            pins.append(f'<g class="pin" data-k="{k}" tabindex="0" role="button" aria-label="{k}. {esc(n["vi"])}">'
                        f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{r * 1.9:g}" class="halo"/>'
                        f'<circle cx="{n["x"]}" cy="{n["y"]}" r="{r:g}" class="dot"/>'
                        f'<text x="{n["x"]}" y="{n["y"]}" font-size="{r * 1.25:g}" dy=".36em">{k}</text></g>')
            ipa = f' <span class="ipa">/{esc(n["ipa"])}/</span>' if n.get('ipa') else ''
            items.append(f'''            <li data-k="{k}"><span class="pn">{k}</span><div>
              <p class="lk-h"><b class="lk-vi">{esc(n['vi'])}</b> · <span class="lk-en" lang="en">{esc(n['en'])}</span>{ipa}{say_btn(n['en'], 'Nghe: ' + n['en'])}</p>
              <p class="lk-note">{inline(n['note'])}</p>
            </div></li>''')
        label = f.get('label', '')
        figs.append(f'''        <div class="fig">
          <figure class="portrait">
            <svg viewBox="{vx:g} {vy:g} {vw:g} {vh:g}" role="img" aria-label="{esc(label)}"><use href="#a-{name}" x="{vx:g}" y="{vy:g}" width="{vw:g}" height="{vh:g}"/>{''.join(pins)}</svg>
            {f'<figcaption>{inline(label)}</figcaption>' if label else ''}
          </figure>
          <ol class="legend">
{chr(10).join(items)}
          </ol>
        </div>''')
    intro = f'<p class="look-intro">{inline(look["intro"])}</p>' if look.get('intro') else ''
    return f'''    <section class="look">
      <h2 class="sec">Nhìn kỹ <small>{esc(look.get('title', 'phân tích từng chi tiết'))}<span class="screen-only"> · bấm số trên hình để xem</span></small></h2>
      {intro}
{chr(10).join(figs)}
    </section>
'''

def cards_html(L, errs, no):
    out = []
    for i, v in enumerate(L['vocab'], 1):
        w = v['w']
        pos = ' · '.join(POS.get(p.strip(), p.strip()) for p in v['pos'].split(','))
        out.append(f'''        <article class="card" id="v{i}">
          <span class="n">{i}</span>
          {icon(v['icon'], errs, f'bài {no} thẻ {w}')}
          <div class="cw"><span class="word" lang="en">{esc(w)}</span>{say_btn(w, 'Nghe: ' + w)}</div>
          <span class="l2"><span class="ipa">{ipa_card(v['ipa'])}</span><span class="pos">{esc(pos)}</span></span>
          <span class="mean">{inline(v['mean'])}</span>
          <p class="ex" lang="en">{inline(v['ex'])}{say_btn(plain(v['ex']), 'Nghe câu ví dụ')}</p>
          <p class="exvi">{inline(v['ex_vi'])}</p>
          <p class="hint">{inline(v['tip'])}</p>
        </article>''')
    return '\n'.join(out)

def facts_html(L):
    out = []
    for f in L['facts']:
        out.append(f'''        <li><p class="f-vi">{inline(f['vi'])}</p><p class="f-en" lang="en">{inline(f['en'])}{say_btn(plain(f['en']), 'Nghe câu này')}</p></li>''')
    return '\n'.join(out)

def retell_html(L):
    out = []
    for r in L['retell']:
        out.append(f'''          <li data-say="{esc(plain(r['en']))}">{say_btn(plain(r['en']), 'Nghe câu này')}<span class="en" lang="en">{inline(r['en'])}</span><span class="vi">{inline(r['vi'])}</span></li>''')
    return '\n'.join(out)

def picks_html(L, errs, no):
    out, words = [], {v['w'] for v in L['vocab']}
    for k, q in enumerate(L['quiz'], 1):
        if q['answer'] not in q['options']:
            errs.append(f'bài {no}: đố vui {k} thiếu đáp án trong lựa chọn')
        for o in q['options']:
            if o not in words:
                errs.append(f'bài {no}: đố vui {k}: “{o}” không phải từ của bài')
        opts = ''.join(f'<button type="button" lang="en"{" data-ok=\"1\"" if o == q["answer"] else ""}>{esc(o)}</button>' for o in q['options'])
        out.append(f'''          <div class="pick">{icon(q['icon'], errs, f'bài {no} đố vui {k}', 'pi')}<div class="opts">{opts}</div></div>''')
    return '\n'.join(out)

def tf_html(L):
    out = []
    for t in L['tf']:
        a = 'true' if t['answer'] else 'false'
        out.append(f'''          <li class="tf" data-a="{a}">
            <p class="tf-q" lang="en">{inline(t['en'])}{say_btn(plain(t['en']), 'Nghe câu này')}</p>
            <p class="tf-vi">{inline(t['vi'])}</p>
            <div class="tf-b"><button type="button" data-v="true">Đúng · True</button><button type="button" data-v="false">Sai · False</button></div>
            <p class="tf-why"><b>{'Đúng' if t['answer'] else 'Sai'}.</b> {inline(t['why'])}</p>
          </li>''')
    return '\n'.join(out)

def article(L, form, errs):
    no = f"{L['no']:02d}"
    vocab = L['vocab']
    if not 3 <= len(vocab) <= 12:
        errs.append(f'bài {no}: cần 3–12 từ, đang có {len(vocab)}')
    answers = ' · '.join(q['answer'] for q in L['quiz']) + ' | ' + ' · '.join('Đ' if t['answer'] else 'S' for t in L['tf'])
    m = L['remember']
    return f'''  <article class="page">

    <header class="hero" data-no="{no}">
      <div class="hero-txt">
        <div>
          <p class="kicker">Văn hoá chêm · {esc(form['name'])} · Bài {no}</p>
          <h1>{esc(L['title_vi'])}</h1>
          <p class="sub" lang="en">{esc(L['title_en'])}</p>
        </div>
        <ul class="meta">
          <li><span>Trình độ</span><b>{esc(L.get('level', 'A2–B1'))}</b></li>
          <li><span>Từ mới</span><b>{len(vocab)} từ</b></li>
          <li><span>Loại hình</span><b>{esc(form['short'])}</b></li>
          <li><span>Chủ đề</span><b>{esc(L['topic'])}</b></li>
        </ul>
      </div>
      <figure class="cover">{cover_svg(L['cover'], errs, f'bài {no} bìa', L['title_vi'], L.get('cover_bg', 'stage'))}</figure>
    </header>

    <ol class="steps" aria-label="Cách học">
      <li><b>Đọc truyện</b><span>Xem tranh, đoán nghĩa</span></li>
      <li><b>Nhìn kỹ</b><span>Phân tích từng chi tiết</span></li>
      <li><b>Thẻ từ</b><span>Nghe, đọc to theo</span></li>
      <li><b>Góc văn hoá</b><span>Hiểu thêm, nói được</span></li>
      <li><b>Tự kiểm tra</b><span>Đố vui, đúng hay sai</span></li>
    </ol>

    <section class="reading">
      <h2 class="sec">Truyện <small>IPA in trên từ chêm<span class="screen-only tts"> · bấm vào từ để nghe</span></small></h2>
      <div class="scenes">
{scenes_html(L, errs, no)}
      </div>
    </section>

{look_html(L, errs, no)}
    <section class="vocab-cards">
      <h2 class="sec">Thẻ từ <small>{len(vocab)} từ · âm màu cam là trọng âm</small></h2>
      <div class="cards">
{cards_html(L, errs, no)}
      </div>
    </section>

    <section class="facts">
      <h2 class="sec">Góc văn hoá <small>đọc tiếng Việt để hiểu, đọc to câu tiếng Anh để nói được</small></h2>
      <ul>
{facts_html(L)}
      </ul>
    </section>

    <section class="retell">
      <h2 class="sec">Kể lại bằng tiếng Anh <small>đọc to theo từng câu</small></h2>
      <ol>
{retell_html(L)}
      </ol>
    </section>

    <div class="duo2">
      <section class="quiz">
        <h2 class="sec">Đố vui <small>nhìn hình, chọn đúng từ</small></h2>
        <div class="picks">
{picks_html(L, errs, no)}
        </div>
        <p class="score" id="score" aria-live="polite"></p>
      </section>
      <section>
        <h2 class="sec">Ghi nhớ</h2>
        <div class="moral">
          <h3>Một câu để nhớ</h3>
          <p>{inline(m['vi'])}</p>
          <p class="en" lang="en">{inline(m['en'])} {say_btn(plain(m['en']), 'Nghe câu này')}</p>
        </div>
      </section>
    </div>

    <section class="tfq">
      <h2 class="sec">Đúng hay sai? <small>đọc câu tiếng Anh, chọn đáp án rồi xem giải thích</small></h2>
      <ol>
{tf_html(L)}
      </ol>
    </section>

    <footer class="foot">
      <div class="review"><b>Ôn lại vào ngày</b>
        <label><input type="checkbox" value="d1" aria-label="Ngày 1"> 1</label>
        <label><input type="checkbox" value="d3" aria-label="Ngày 3"> 3</label>
        <label><input type="checkbox" value="d7" aria-label="Ngày 7"> 7</label>
        <label><input type="checkbox" value="d14" aria-label="Ngày 14"> 14</label>
        <label><input type="checkbox" value="d30" aria-label="Ngày 30"> 30</label>
      </div>
      <div class="key" aria-hidden="true">Đáp án: {esc(answers)}</div>
      <div class="brand">Văn hoá chêm · {esc(form['short'])} {no}</div>
    </footer>

  </article>
'''

ARROW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def nav(L, label, arrow):
    if not L:
        return f'    <span class="theme-btn nav-btn" aria-disabled="true">{arrow}</span>\n'
    t = f"{label}: {L['form']['short']} {L['no']:02d} · {L['title_vi']}"
    return f'    <a class="theme-btn nav-btn" href="{L["file"]}" aria-label="{esc(t)}" title="{esc(t)}">{arrow}</a>\n'

def main():
    forms, errs = [], []
    for f in sorted((SRC / 'data').glob('*.json')):
        if f.name.startswith('_'):
            continue
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except json.JSONDecodeError as e:
            sys.exit(f'{f.name}: JSON lỗi — {e}')
        form = d['form']
        form['lessons'] = sorted(d['lessons'], key=lambda L: L['no'])
        forms.append(form)
    forms.sort(key=lambda F: F['order'])
    lessons = []
    for F in forms:
        for L in F['lessons']:
            L['form'] = F
            L['file'] = f"{F['id']}-{L['no']:02d}-{slugify(L['title_vi'])}.html"
            lessons.append(L)
    for i, L in enumerate(lessons):
        body = article(L, L['form'], errs)
        page = (TPL.replace('{{NO}}', f"{L['no']:02d}")
                   .replace('{{FORM}}', esc(L['form']['short']))
                   .replace('{{LESSON_ID}}', f"vh-{L['form']['id']}-{L['no']:02d}")
                   .replace('{{TITLE}}', esc(L['title_vi']))
                   .replace('{{PREV}}', nav(lessons[i - 1] if i else None, 'Bài trước', ARROW_L))
                   .replace('{{NEXT}}', nav(lessons[i + 1] if i + 1 < len(lessons) else None, 'Bài sau', ARROW_R))
                   .replace('{{ARTICLE}}', body)
                   .replace('{{ART}}', art_defs(body)))
        (OUT / L['file']).write_text(page, encoding='utf-8')
    keep = {L['file'] for L in lessons}
    for f in OUT.glob('*.html'):
        if f.name != 'index.html' and f.name not in keep:
            f.unlink()
    build_index(forms, lessons, errs)
    for e in errs:
        print('CẢNH BÁO:', e)
    print(f'Đã dựng {len(lessons)} bài, {sum(len(L["vocab"]) for L in lessons)} từ.')
    return 1 if errs else 0

def build_index(forms, lessons, errs):
    tpl = (SRC / 'index-template.html').read_text(encoding='utf-8')
    soon = json.loads((SRC / 'data' / '_sap-co.json').read_text(encoding='utf-8'))
    groups = []
    for F in forms:
        cards = []
        for L in F['lessons']:
            no = f"{L['no']:02d}"
            words = ', '.join(v['w'] for v in L['vocab'])
            cov = cover_svg(L['cover'], errs, f'bài {no} bìa', L['title_vi'], L.get('cover_bg', 'stage'))
            cards.append(f'''        <a class="story" href="{L['file']}">
          <span class="cov">{cov}</span>
          <span class="txt"><span class="no">Bài {no} · {esc(L['topic'])}</span><span class="vi-t">{esc(L['title_vi'])}</span><span class="en" lang="en">{esc(L['title_en'])}</span><span class="w" lang="en">{esc(words)}</span></span>
        </a>''')
        groups.append(f'''    <section class="form" id="{F['id']}">
      <header class="form-h">
        <span class="form-ic">{icon(F['icon'], errs, F['id'] + ' biểu tượng', 'fi')}</span>
        <div><h2>{esc(F['name'])} <small lang="en">{esc(F['name_en'])}</small></h2>
        <p>{inline(F['intro'])}</p></div>
      </header>
      <div class="stories">
{chr(10).join(cards)}
      </div>
    </section>''')
    soon_html = '\n'.join(f'''      <div class="soon-c"><b>{esc(s['name'])}</b> <small lang="en">{esc(s['name_en'])}</small><p>{inline(s['desc'])}</p></div>''' for s in soon)
    if soon_html:
        soon_html = f'''  <section class="soon">
    <h2>Sắp có</h2>
    <div class="soon-g">
{soon_html}
    </div>
  </section>
'''
    body = '\n'.join(groups)
    n_words = len({v['w'].lower() for L in lessons for v in L['vocab']})
    out = (tpl.replace('{{COUNT}}', str(len(lessons)))
              .replace('{{WORDS}}', str(n_words))
              .replace('{{GROUPS}}', body)
              .replace('{{SOON}}', soon_html)
              .replace('{{ART}}', art_defs(body)))
    (OUT / 'index.html').write_text(out, encoding='utf-8')

if __name__ == '__main__':
    sys.exit(main())
