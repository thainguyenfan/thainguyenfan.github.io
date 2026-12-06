#!/usr/bin/env python3
"""Dựng các trang "Nối âm & nuốt âm" từ dữ liệu JSON.

Chạy:  python3 chia-se/noi-am/_src/build.py

Dữ liệu: _src/data/*.json, mỗi file là một mảng bài (xem 01.json làm mẫu).

Cú pháp trong cụm/câu tiếng Anh (examples[].en, sentences[].en, formula, lab, và trong <<...>>):
  _      chỗ nối (hiện thành ‿, khi đọc là dấu cách)
  [x]    âm được nhấn mạnh trong quy luật: phụ âm chuyển nhà, âm bị đổi... (tô cam)
  (x)    chữ câm / âm bị nuốt (gạch mờ, vẫn được đọc lên cho máy đọc đúng từ)
  {x}    âm chèn thêm khi nói, ví dụ go_{w}on (hiện chữ nhỏ màu cam, máy không đọc)
  ·      dấu tách âm tiết trong ô "nghe như" của công thức

Cú pháp trong văn bản tiếng Việt (rule, facts, note, why, remember, notes...):
  <<...>>   cụm tiếng Anh viết theo cú pháp trên
  **x**     in đậm
  *x*       chữ tiếng Anh in nghiêng
  {ipa}     phiên âm: <span class="ipa">/ipa/</span>
"""
import html, json, re, sys, unicodedata
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
HEAD = (SRC / 'head.part').read_text(encoding='utf-8')
TAIL = (SRC / 'tail.part').read_text(encoding='utf-8')
ICON = lambda i: f'<svg aria-hidden="true"><use href="#{i}"/></svg>'


def slugify(s):
    s = s.replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def esc(s):
    return html.escape(s, quote=True)


def plain(s):
    """Cú pháp nối -> văn bản để máy đọc."""
    s = re.sub(r'\{[^}]*\}', '', s)
    return re.sub(r'\s+', ' ', re.sub(r'[\[\]()·]', '', s).replace('_', ' ')).strip()


def lnk(s):
    """Cú pháp nối -> HTML. Mỗi nhóm cách nhau bởi dấu cách giữ liền một dòng."""
    def word(w):
        w = esc(w)
        w = re.sub(r'\[([^\]]+)\]', r'<span class="c">\1</span>', w)
        w = re.sub(r'\(([^)]+)\)', r'<span class="m">\1</span>', w)
        w = re.sub(r'\{([^}]+)\}', r'<sup class="ins">\1</sup>', w)
        return w.replace('·', '<span class="dot">·</span>')
    return ' '.join('<span class="w">' + '<span class="arc" aria-hidden="true">‿</span>'.join(word(w) for w in g.split('_')) + '</span>'
                    for g in s.split(' '))


def inline(s):
    out = []
    for i, part in enumerate(re.split(r'<<(.+?)>>', s)):
        if i % 2:
            out.append(f'<span class="lnk" lang="en">{lnk(part)}</span>')
            continue
        t = esc(part)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'\*(.+?)\*', r'<i lang="en">\1</i>', t)
        t = re.sub(r'\{(.+?)\}', r'<span class="ipa">/\1/</span>', t)
        out.append(t)
    return ''.join(out)


def say_btn(text, label, cls='say tts'):
    return f'<button class="{cls}" type="button" data-say="{esc(text)}" aria-label="{esc(label)}">{ICON("i-say")}</button>'


# ---------------------------------------------------------------- các phần của bài

def formula_html(L):
    parts = []
    for c in L['formula']:
        if isinstance(c, str):
            parts.append(f'<span class="op">{esc(c)}</span>')
        else:
            parts.append(f'<span class="chip{" res" if c.get("res") else ""}"><small>{esc(c["l"])}</small><span>{lnk(c["t"])}</span></span>')
    if L.get('formula_say'):
        parts.append(say_btn(L['formula_say'], 'Nghe ' + L['formula_say']))
    return '      <div class="formula" lang="en">\n        ' + '\n        '.join(parts) + '\n      </div>'


def facts_html(L):
    return '      <div class="facts">\n' + '\n'.join(
        f'        <div class="fact"><h3>{inline(f["h"])}</h3><p>{inline(f["p"])}</p></div>' for f in L['facts']) + '\n      </div>'


def lab_html(L):
    lab = L.get('lab')
    if not lab:
        return ''
    rows = []
    for p in lab['pairs']:
        say = p.get('say') or plain(p['t'])
        rows.append(f'        <div class="pair"><div class="pair-txt" lang="en"><span class="lnk">{lnk(p["t"])}</span><i lang="vi">{esc(p["vi"])}</i></div>'
                    f'<div class="pair-btns">{say_btn(say, "Nghe " + say)}</div></div>')
    rows.append(f'        <p class="lab-note">{inline(lab["note"])}</p>')
    return '      <div class="lab">\n' + '\n'.join(rows) + '\n      </div>'


def examples_html(L, errs):
    out, data = [], []
    split_label = L.get('split_label', 'Rời')
    for i, x in enumerate(L['examples']):
        say = plain(x['en'])
        split = x.get('split')
        if split is None:
            split = [re.sub(r'[.,?!]', '', w) for w in say.split()]
            if len(split) < 2:
                split = []
        elif isinstance(split, str):
            split = [s for s in split.split('|') if s]
        data.append({'say': x.get('say', say), 'split': split})
        btns = ''
        if split:
            btns += f'<button class="btn sm" type="button" data-act="split" title="{esc(L.get("split_title", "Đọc từng từ tách nhau"))}">{ICON("i-split")}{esc(split_label)}</button>'
        btns += f'<button class="btn sm" type="button" data-act="link" title="Đọc tự nhiên">{ICON("i-link")}{esc(L.get("link_label", "Nối"))}</button>'
        btns += f'<button class="btn sm ghost" type="button" data-act="slow" title="Đọc tự nhiên, chậm (0.6×)">{ICON("i-slow")}Chậm</button>'
        note = f'<p class="ex-note">{inline(x["note"])}</p>' if x.get('note') else ''
        ipa = f'<span class="ipa">{esc(x["ipa"])}</span>' if x.get('ipa') else ''
        out.append(f'''      <article class="ex" data-i="{i}">
        <div class="ex-top"><span class="ex-no">{i + 1:02d}</span><span class="ex-vi">{esc(x["vi"])}</span></div>
        <p class="ex-en lnk" lang="en" aria-label="{esc(say)}">{lnk(x["en"])}</p>
        <p class="ex-snd">nghe như <b lang="en">“{esc(x["snd"])}”</b>{ipa}</p>
        {note}<div class="ex-btns tts">{btns}</div>
      </article>''')
    return '\n'.join(out), data


def sentences_html(L):
    out = []
    for i, x in enumerate(L['sentences']):
        out.append(f'''      <div class="sent" data-i="{i}">
        <div class="sent-btns tts"><button class="say" type="button" data-act="link" aria-label="Nghe câu {i + 1}">{ICON("i-say")}</button><button class="say" type="button" data-act="slow" aria-label="Nghe chậm câu {i + 1}" title="Chậm (0.6×)">{ICON("i-slow")}</button></div>
        <p class="lnk" lang="en">{lnk(x["en"])}</p>
        <p class="sent-vi">{esc(x["vi"])}</p>
      </div>''')
    return '\n'.join(out), [plain(x['en']) for x in L['sentences']]


def quiz_html(L, errs, no):
    Q = L['quiz']
    typ = Q.get('type', 'gap')
    out, answers = [], []
    for qi, it in enumerate(Q['items']):
        ws = it['s'].split()
        limit = len(ws) - 1 if typ == 'gap' else len(ws)
        bad = [a for a in it['a'] if not 0 <= a < limit]
        if bad or (not it['a'] and typ == 'gap'):
            errs.append(f'bài {no}: câu kiểm tra {qi + 1} có đáp án sai chỉ số {it["a"]}')
        answers.append(sorted(it['a']))
        line = []
        for wi, w in enumerate(ws):
            if typ == 'word':
                line.append(f'<button class="pick" type="button" data-g="{wi}" aria-pressed="false">{esc(w)}</button>')
                if wi < len(ws) - 1:
                    line.append('<span class="q-sp"></span>')
            else:
                line.append(f'<span class="q-w">{esc(w)}</span>')
                if wi < len(ws) - 1:
                    line.append(f'<button class="gap" type="button" data-g="{wi}" aria-pressed="false" aria-label="Khe giữa {esc(w)} và {esc(ws[wi + 1])}"></button>')
        out.append(f'''        <div class="q" data-q="{qi}">
          <div class="q-line" lang="en"><span class="q-no">{qi + 1}</span>{"".join(line)}{say_btn(it.get("say", it["s"]), f"Nghe câu {qi + 1}", "say tts q-play")}</div>
          <div class="q-why" hidden><span class="res"></span>{inline(it["why"])}</div>
        </div>''')
    return '\n'.join(out), {'type': typ, 'items': answers}


def article(L, errs):
    no = f"{L['no']:02d}"
    ex_html, ex_data = examples_html(L, errs)
    se_html, se_data = sentences_html(L)
    qz_html, qz_data = quiz_html(L, errs, no)
    Q = L['quiz']
    nq = len(Q['items'])
    legend = Q.get('legend') or (['đánh đúng', 'bỏ sót', 'không nối ở đây'] if Q.get('type', 'gap') == 'gap' else ['chọn đúng', 'bỏ sót', 'chọn thừa'])
    split_label = L.get('split_label', 'Rời')
    notes = L.get('notes', []) + [
        'Phần “nghe như” chỉ để hình dung, không phải cách viết. Phiên âm IPA theo giọng Mỹ, dấu ‿ đánh dấu chỗ nối.',
        'Giọng đọc lấy từ trình duyệt nên mỗi máy nghe hơi khác. Giọng máy thường đọc rõ hơn người thật, nên ngoài đời bạn sẽ nghe dính và nuốt còn nhiều hơn.',
    ]
    for k in ('examples', 'sentences'):
        for x in L[k]:
            if x['en'].count('[') != x['en'].count(']') or x['en'].count('(') != x['en'].count(')'):
                errs.append(f'bài {no}: ngoặc chưa đóng trong {x["en"]}')
    main = f'''<main class="page">

  <header class="hero" data-no="{no}">
    <div>
      <p class="kicker">Nối âm &amp; nuốt âm · Bài {no}</p>
      <h1>{esc(L["title"])}</h1>
      <p class="sub" lang="en">{esc(L["en"])}</p>
    </div>
    <ul class="meta">
      <li><span>Loại</span><b>{esc(L["kind"])}</b></li>
      <li><span>Trình độ</span><b>{esc(L.get("level", "A2–B1"))}</b></li>
      <li><span>Ví dụ</span><b>{len(L["examples"])} {esc(L.get("ex_unit", "cụm"))}</b></li>
      <li><span>Thời gian</span><b>{esc(L.get("time", "~15 phút"))}</b></li>
    </ul>
  </header>

  <ol class="steps" aria-label="Cách học">
    <li><b>Hiểu quy luật</b><span>Đọc phần dưới, 2 phút</span></li>
    <li><b>Nghe so sánh</b><span>{esc(L.get("step2", f"Bấm {split_label} rồi Nối cho từng ví dụ"))}</span></li>
    <li><b>Nói theo</b><span>Nói theo {len(L["sentences"])} câu, có khoảng lặng</span></li>
    <li><b>Tự kiểm tra</b><span>{esc(Q["label"][:1].upper() + Q["label"][1:])} trong {nq} câu</span></li>
  </ol>

  <section>
    <h2 class="sec">Quy luật</h2>
    <div class="rule">
      <p class="rule-big">{inline(L["rule"])}</p>
{formula_html(L)}
{facts_html(L)}
{lab_html(L)}
    </div>
  </section>

  <section>
    <h2 class="sec">Ví dụ <small>{inline(L.get("ex_hint", "chữ cam là âm cần chú ý · chữ gạch là chữ câm hoặc âm bị nuốt"))}</small></h2>
    <div class="exs" id="exs">
{ex_html}
    </div>
  </section>

  <section>
    <h2 class="sec">Trong câu <small>{inline(L.get("sent_hint", "nhiều chỗ liên tiếp trong một câu"))}</small></h2>
    <div class="sents" id="sents">
{se_html}
    </div>
    <div class="shadow-row">
      <button class="btn big tts" id="shadow" type="button">{ICON("i-play")}<span>Nghe và nói theo cả {len(L["sentences"])} câu</span></button>
      <p class="tts">{inline(L.get("shadow_tip", "Sau mỗi câu có một khoảng lặng để bạn nói lại. Cố nói liền mạch, đừng ngắt ở chỗ có dấu ‿."))}</p>
    </div>
  </section>

  <section>
    <h2 class="sec">Tự kiểm tra <small>{esc(Q["label"])}</small></h2>
    <div class="task">
      <p class="task-intro">{inline(Q["intro"])}</p>
      <div class="qs" id="qs">
{qz_html}
      </div>
      <div class="legend" id="legend" hidden>
        <span><i style="background:var(--g100);border:1px solid var(--g700)"></i>{esc(legend[0])}</span>
        <span><i style="border:1.5px dashed var(--o500)"></i>{esc(legend[1])}</span>
        <span><i style="background:var(--r100);border:1px solid var(--r700)"></i>{esc(legend[2])}</span>
      </div>
      <div class="actions">
        <button class="btn go" id="check" type="button">{ICON("i-check")}Kiểm tra</button>
        <button class="btn ghost" id="reset" type="button">Làm lại</button>
        <span class="total" id="total" hidden></span>
      </div>
    </div>
  </section>

  <section>
    <h2 class="sec">Ghi nhớ</h2>
    <ul class="remember">
{chr(10).join(f"      <li>{inline(r)}</li>" for r in L["remember"])}
    </ul>
    <div class="review"><b>Ôn lại vào ngày</b>
      <label><input type="checkbox" value="d1"> 1</label>
      <label><input type="checkbox" value="d3"> 3</label>
      <label><input type="checkbox" value="d7"> 7</label>
      <label><input type="checkbox" value="d14"> 14</label>
      <label><input type="checkbox" value="d30"> 30</label>
    </div>
  </section>

  <aside class="note">
    <ul>
{chr(10).join(f"      <li>{inline(n)}</li>" for n in notes)}
    </ul>
  </aside>
</main>
'''
    data = {'id': f'nan-{no}', 'splitLabel': split_label, 'examples': ex_data, 'sentences': se_data, 'quiz': qz_data}
    return main, data


ARROW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def fname(L):
    return f"bai-{L['no']:02d}-{slugify(L['title'])}.html"


def nav(L, label, arrow):
    if not L:
        return f'  <span class="theme-btn nav-btn" aria-disabled="true">{arrow}</span>\n'
    t = esc(f"{label}: Bài {L['no']:02d} · {L['title']}")
    return f'  <a class="theme-btn nav-btn" href="{fname(L)}" aria-label="{t}" title="{t}">{arrow}</a>\n'


def tip(L):
    if 'tip' in L:
        return inline(L['tip'])
    s = L.get('split_label', 'Rời')
    return f'Mỗi ví dụ có 2 cách nghe: <b>{esc(s)}</b> và <b>{esc(L.get("link_label", "Nối"))}</b> (nói tự nhiên). Nghe liền nhau để thấy khác biệt'


def page(L, prev, nxt, errs):
    main, data = article(L, errs)
    desc = f"Nối âm & nuốt âm, bài {L['no']:02d}: {L['title']} ({L['en']}). Có ví dụ nghe được, câu nói theo và bài tự kiểm tra."
    head = (HEAD.replace('{{NO}}', f"{L['no']:02d}").replace('{{TITLE}}', esc(L['title']))
            .replace('{{DESC}}', esc(desc)).replace('{{TIP}}', tip(L)))
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    tail = TAIL.replace('{{PREV}}', nav(prev, 'Bài trước', ARROW_L)).replace('{{NEXT}}', nav(nxt, 'Bài sau', ARROW_R)).replace('{{DATA}}', js)
    return head + main + tail


def index_page(lessons):
    tpl = (SRC / 'index-template.html').read_text(encoding='utf-8')
    rows, part = [], None
    for L in lessons:
        if L['part'] != part:
            part = L['part']
            rows.append(f'        <tr class="part"><th colspan="3" scope="colgroup">{esc(part)}</th></tr>')
        ex = ' · '.join(plain(x['en']) for x in L['examples'][:3])
        rows.append(f'''        <tr>
          <td class="c-no">{L['no']:02d}</td>
          <td class="c-name"><a class="ttl" href="{fname(L)}"><span class="vi-t">{esc(L['title'])}</span><span class="en" lang="en">{esc(L['en'])}</span></a></td>
          <td class="c-w" lang="en">{esc(ex)}</td>
        </tr>''')
    return tpl.replace('{{ROWS}}', '\n'.join(rows)).replace('{{COUNT}}', str(len(lessons)))


def main():
    lessons = []
    for f in sorted((SRC / 'data').glob('*.json')):
        lessons += json.loads(f.read_text(encoding='utf-8'))
    lessons.sort(key=lambda L: L['no'])
    errs = []
    nos = [L['no'] for L in lessons]
    if nos != list(range(1, len(lessons) + 1)):
        errs.append(f'số bài không liên tục: {nos}')
    keep = set()
    for i, L in enumerate(lessons):
        html_ = page(L, lessons[i - 1] if i else None, lessons[i + 1] if i + 1 < len(lessons) else None, errs)
        (OUT / fname(L)).write_text(html_, encoding='utf-8')
        keep.add(fname(L))
    for old in OUT.glob('bai-*.html'):
        if old.name not in keep:
            old.unlink()
            print('xoá', old.name)
    if (SRC / 'index-template.html').exists():
        (OUT / 'index.html').write_text(index_page(lessons), encoding='utf-8')
    for e in errs:
        print('LỖI:', e, file=sys.stderr)
    print(f'Đã dựng {len(lessons)} bài.')
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
