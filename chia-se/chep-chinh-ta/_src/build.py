#!/usr/bin/env python3
"""Dựng các trang "Chép chính tả" từ dữ liệu JSON.

Chạy:  python3 chia-se/chep-chinh-ta/_src/build.py

Dữ liệu: _src/data/*.json, mỗi file là một mảng bài, xếp theo tên file:
  {"t": "A Sunday Coffee", "vi": "Cà phê sáng Chủ nhật", "lv": "A1 dễ",
   "s": [["câu tiếng Anh", "nghĩa tiếng Việt", "Nhãn", "vì sao khó nghe"], ...]}

Trong phần "vì sao khó nghe":
  **word**   chữ tiếng Anh in đậm
  {ipa}      phiên âm: <span class="ipa">/ipa/</span>

Câu tiếng Anh: viết đầy đủ (không viết tắt, không dấu nháy), không chữ số,
không gạch nối, để trang chấm theo từ cho đúng.
"""
import html, json, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
TPL = (SRC / 'template.html').read_text(encoding='utf-8')
IDX = (SRC / 'index-template.html').read_text(encoding='utf-8')

TAGS = {'Nối âm', 'Âm yếu', 'Nuốt âm', 'T kiểu Mỹ', 'Âm cuối', 'Âm câm', 'Rút gọn',
        'Dễ nhầm', 'Trọng âm', 'Đuôi -s', 'Đuôi -ed', 'Ngữ điệu'}
LEVELS = {'A1 dễ', 'A1', 'A2'}


def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\{(.+?)\}', r'<span class="ipa">/\1/</span>', s)
    return s


def check(no, L, errs):
    where = f'bài {no:02d} ({L.get("t")})'
    for k in ('t', 'vi', 'lv', 's'):
        if k not in L:
            errs.append(f'{where}: thiếu "{k}"')
            return
    if L['lv'] not in LEVELS:
        errs.append(f'{where}: trình độ lạ "{L["lv"]}"')
    if len(L['s']) != 10:
        errs.append(f'{where}: có {len(L["s"])} câu (cần 10)')
    for i, row in enumerate(L['s'], 1):
        if len(row) != 4:
            errs.append(f'{where} câu {i}: cần 4 trường'); continue
        en, vi, tag, why = row
        if re.search(r"[0-9'’\"“”\-–—;:]", en):
            errs.append(f'{where} câu {i}: câu tiếng Anh có ký tự không chấm được: {en}')
        if not re.match(r'^[A-Z]', en) or not re.search(r'[.?!]$', en):
            errs.append(f'{where} câu {i}: cần viết hoa đầu câu và có dấu kết câu: {en}')
        if tag not in TAGS:
            errs.append(f'{where} câu {i}: nhãn lạ "{tag}"')
        if why.count('**') % 2 or why.count('{') != why.count('}'):
            errs.append(f'{where} câu {i}: ** hoặc {{}} không khớp')


def main():
    lessons = []
    for f in sorted((SRC / 'data').glob('*.json')):
        lessons += json.loads(f.read_text(encoding='utf-8'))
    errs = []
    seen = set()
    for no, L in enumerate(lessons, 1):
        check(no, L, errs)
        slug = slugify(L['t'])
        if slug in seen:
            errs.append(f'bài {no:02d}: trùng tên "{L["t"]}"')
        seen.add(slug)
        L['no'] = f'{no:02d}'
        L['file'] = f'bai-{no:02d}-{slug}.html'
        L['words'] = sum(len(r[0].split()) for r in L['s'])
    if errs:
        print('\n'.join(errs))
        sys.exit(1)

    keep = {L['file'] for L in lessons}
    for old in OUT.glob('bai-*.html'):
        if old.name not in keep:
            old.unlink()

    for i, L in enumerate(lessons):
        prev = lessons[i - 1] if i else None
        nxt = lessons[i + 1] if i + 1 < len(lessons) else None
        data = [{'en': en, 'vi': vi, 'tag': tag, 'why': inline(why)} for en, vi, tag, why in L['s']]
        js = json.dumps(data, ensure_ascii=False, indent=2).replace('</', '<\\/')
        nav = []
        if prev:
            nav.append(f'  <a class="theme-btn nav" href="{prev["file"]}" aria-label="Bài trước: {esc(prev["t"])}" title="Bài trước: {esc(prev["t"])}">‹</a>')
        if nxt:
            nav.append(f'  <a class="theme-btn nav" href="{nxt["file"]}" aria-label="Bài sau: {esc(nxt["t"])}" title="Bài sau: {esc(nxt["t"])}">›</a>')
        nl = ''
        if nxt:
            nl = (f'    <div class="next-lesson"><a class="btn go" href="{nxt["file"]}">'
                  f'Bài {nxt["no"]}: <span lang="en">{esc(nxt["t"])}</span>'
                  f'<svg aria-hidden="true"><use href="#i-next"/></svg></a></div>')
        page = (TPL.replace('{{NO}}', L['no'])
                   .replace('{{TITLE}}', esc(L['t']))
                   .replace('{{VI_TITLE}}', esc(L['vi']))
                   .replace('{{LEVEL}}', esc(L['lv']))
                   .replace('{{COUNT}}', str(len(L['s'])))
                   .replace('{{WORDS}}', str(L['words']))
                   .replace('{{PREV_NEXT}}', '\n'.join(nav))
                   .replace('{{NEXT_LESSON}}', nl)
                   .replace('{{DATA}}', js))
        (OUT / L['file']).write_text(page, encoding='utf-8')

    rows = []
    for L in lessons:
        rows.append(
            f'        <tr data-id="cct-{L["no"]}" data-q="{esc((L["t"] + " " + L["vi"] + " " + slugify(L["vi"])).lower())}">\n'
            f'          <td class="c-no">{L["no"]}</td>\n'
            f'          <td class="c-name"><a class="ttl" href="{L["file"]}"><span class="en" lang="en">{esc(L["t"])}</span><span class="vi-t">{esc(L["vi"])}</span></a></td>\n'
            f'          <td class="c-lv">{esc(L["lv"])}</td>\n'
            f'          <td class="c-res"><span class="res">Chưa làm</span></td>\n'
            f'        </tr>')
    levels = []
    for lv in ('A1 dễ', 'A1', 'A2'):
        n = sum(1 for L in lessons if L['lv'] == lv)
        if n:
            levels.append(f'{lv}: {n} bài')
    idx = (IDX.replace('{{COUNT}}', str(len(lessons)))
              .replace('{{LEVELS}}', ' · '.join(levels))
              .replace('{{ROWS}}', '\n'.join(rows)))
    (OUT / 'index.html').write_text(idx, encoding='utf-8')
    print(f'Đã dựng {len(lessons)} bài + index.html')


if __name__ == '__main__':
    main()
