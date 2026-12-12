# Nội dung Bài 1–10. Mỗi chữ: c (chữ), r (âm Nôm), parts [chữ, âm HV, ghi chú, vai trò y/a/w],
# mean (giải nghĩa), ex [chữ Nôm, quốc ngữ, ghi chú], tip, about, note, kind.
P1, P2 = 'Phần I · Nhập môn', 'Phần II · Từ vựng nền tảng'

KIEU_SRC = 'Truyện Kiều, bản Liễu Văn Đường 1871, theo <a href="https://nomfoundation.org/nom-project/Tale-of-Kieu" rel="noopener">VNPF</a>.'
NOTE_LA = '<div class="note"><strong>Về chữ “là”:</strong> bản 1871 viết <span class="ng" data-c="𱺵"></span> (U+31EB5), là dạng viết tắt của chữ 羅 (la). Trang này vẽ chữ ấy bằng dạng đầy đủ 羅 cho dễ nhận.</div>'

STROKES_HTML = '''
    <p>Chữ Nôm dùng đúng các nét của chữ Hán. Mọi chữ, dù phức tạp tới đâu, đều ghép từ tám loại nét dưới đây. Nét tô đỏ là nét đang nói tới.</p>
    <div class="strokes">
      <div class="stroke"><span class="ng" data-c="二" data-hi="0"></span><div><b>Ngang</b><small>kéo từ trái sang phải, hơi lên</small></div></div>
      <div class="stroke"><span class="ng" data-c="中" data-hi="3"></span><div><b>Sổ</b><small>kéo thẳng từ trên xuống</small></div></div>
      <div class="stroke"><span class="ng" data-c="人" data-hi="0"></span><div><b>Phẩy</b><small>từ trên phải xuống dưới trái</small></div></div>
      <div class="stroke"><span class="ng" data-c="人" data-hi="1"></span><div><b>Mác</b><small>từ trên trái xuống dưới phải, đuôi loe</small></div></div>
      <div class="stroke"><span class="ng" data-c="立" data-hi="0"></span><div><b>Chấm</b><small>một nét ngắn như giọt mực</small></div></div>
      <div class="stroke"><span class="ng" data-c="坦" data-hi="2"></span><div><b>Hất</b><small>từ dưới trái hất lên trên phải</small></div></div>
      <div class="stroke"><span class="ng" data-c="中" data-hi="1"></span><div><b>Gập</b><small>đang đi ngang thì bẻ xuống</small></div></div>
      <div class="stroke"><span class="ng" data-c="才" data-hi="1"></span><div><b>Móc</b><small>cuối nét bật ngược lên</small></div></div>
    </div>
    <h3>Bảy quy tắc thứ tự nét</h3>
    <ol class="rules">
      <li><span class="ng" data-c="十"></span><span><b>Ngang trước, sổ sau</b>: chữ 十 viết nét ngang rồi mới sổ.</span></li>
      <li><span class="ng" data-c="人"></span><span><b>Phẩy trước, mác sau</b>: chữ 人.</span></li>
      <li><span class="ng" data-c="二"></span><span><b>Trên trước, dưới sau</b>: chữ 二, và cả chữ <span class="ng" data-c="𤾓"></span> (百 trên, 林 dưới).</span></li>
      <li><span class="ng" data-c="林"></span><span><b>Trái trước, phải sau</b>: chữ 林, và chữ <span class="ng" data-c="𠊛"></span> (㝵 trái, 人 phải).</span></li>
      <li><span class="ng" data-c="口"></span><span><b>Ngoài trước, trong sau</b>: dựng khung bên ngoài rồi mới viết bên trong.</span></li>
      <li><span class="ng" data-c="日"></span><span><b>Vào nhà trước, đóng cửa sau</b>: chữ 日 viết nét giữa rồi mới viết nét đáy.</span></li>
      <li><span class="ng" data-c="小"></span><span><b>Giữa trước, hai bên sau</b>: chữ 小 viết nét móc ở giữa trước.</span></li>
    </ol>'''

RADICALS = [('人', 'Nhân', 'người · 亻'), ('口', 'Khẩu', 'miệng, lời nói'), ('土', 'Thổ', 'đất'), ('水', 'Thuỷ', 'nước · 氵'),
            ('木', 'Mộc', 'cây, gỗ'), ('心', 'Tâm', 'lòng · 忄'), ('日', 'Nhật', 'mặt trời, ngày'), ('月', 'Nguyệt', 'trăng, tháng'),
            ('女', 'Nữ', 'phụ nữ'), ('子', 'Tử', 'con'), ('手', 'Thủ', 'tay · 扌'), ('火', 'Hoả', 'lửa'),
            ('金', 'Kim', 'kim loại'), ('石', 'Thạch', 'đá'), ('目', 'Mục', 'mắt'), ('耳', 'Nhĩ', 'tai'),
            ('言', 'Ngôn', 'lời'), ('糸', 'Mịch', 'sợi tơ'), ('艸', 'Thảo', 'cỏ · 艹'), ('竹', 'Trúc', 'tre'),
            ('雨', 'Vũ', 'mưa'), ('米', 'Mễ', 'gạo'), ('衣', 'Y', 'áo'), ('足', 'Túc', 'chân'),
            ('辵', 'Sước', 'đi · 辶'), ('食', 'Thực', 'ăn · 飠'), ('宀', 'Miên', 'mái nhà'), ('山', 'Sơn', 'núi'),
            ('田', 'Điền', 'ruộng'), ('貝', 'Bối', 'của cải')]
RAD_HTML = ('<p>Bộ thủ là phần chữ Hán cho biết chữ thuộc nhóm nghĩa nào. Trong chữ Nôm, bộ thủ thường đóng vai <strong>phần chỉ nghĩa</strong>: thấy bộ 雨 là đoán chữ nói về mưa gió, mây trời; thấy bộ 口 là đoán chữ liên quan tới lời nói, hoặc chỉ là dấu báo “đọc theo âm Nôm”.</p>'
            '<p>Dưới đây là 30 bộ thủ hay gặp nhất trong chữ Nôm. Một số bộ có dạng rút gọn khi đứng bên trái chữ (ghi sau dấu ·).</p>'
            '<div class="radicals">' + ''.join(f'<div><span class="ng" data-c="{c}"></span><span><b>{c} {n}</b><small>{m}</small></span></div>' for c, n, m in RADICALS) + '</div>')

LESSONS = [
# ------------------------------------------------------------------ 1
{
 'n': 1, 'slug': 'tram-nam-trong-coi-nguoi-ta', 'part': P1, 'hero': '𤾓',
 'title': 'Trăm năm trong cõi người ta',
 'blurb': 'Sáu chữ đầu Truyện Kiều, công thức nghĩa + âm',
 'lead': 'Sáu chữ Nôm mở đầu Truyện Kiều của Nguyễn Du. Năm trong sáu chữ được ghép theo cùng một cách: một phần chỉ nghĩa, một phần gợi âm. Nắm được cách ghép này là bạn đã cầm được chìa khoá để đọc chữ Nôm.',
 'text': {'label': 'Hai câu thơ mở đầu Truyện Kiều', 'rows': [
     ['𤾓𢆥𥪞𡎝𠊛些', 'Trăm năm trong cõi người ta'],
     ['𡨸才𡨸命窖𱺵恄饒', 'Chữ tài chữ mệnh khéo là ghét nhau']],
     'mean': 'Trong khoảng trăm năm của một kiếp người, tài năng và số mệnh thường hay ghét nhau.', 'source': KIEU_SRC},
 'sections': [
  {'small': 'Đọc trước', 'h2': 'Hai câu thơ này nói gì?', 'html': '''
    <p>Truyện Kiều có 3.254 câu thơ lục bát, mở đầu bằng câu sáu chữ “Trăm năm trong cõi người ta” và câu tám chữ “Chữ tài chữ mệnh khéo là ghét nhau”. Nguyễn Du nói về một ý rất cũ trong văn chương phương Đông: <strong>tài mệnh tương đố</strong>, người càng có tài thì số phận càng hay trắc trở. Đó cũng là cuộc đời của Thuý Kiều.</p>
    <p>Bài này học kỹ <strong>sáu chữ của câu đầu</strong>. Câu thứ hai sẽ học ở Bài 2.</p>
    <div class="note"><strong>Cách đọc truyền thống:</strong> sách Nôm xưa viết theo cột dọc, đọc từ trên xuống dưới, cột bên phải đọc trước. Ở đây chữ được xếp ngang từ trái sang phải cho dễ học. Bấm vào một chữ ở trên để nhảy tới phần học chữ đó.</div>''' + NOTE_LA},
  {'small': 'Trước khi viết', 'h2': 'Tám nét cơ bản', 'html': STROKES_HTML},
 ],
 'chars': [
  {'c': '𤾓', 'r': 'trăm', 'parts': [['百', 'bách', 'nghĩa là “trăm”', 'y'], ['林', 'lâm', 'vần -âm gần -ăm', 'a']],
   'mean': 'Số 100. Trong văn thơ còn mang nghĩa “rất nhiều”, như <em>trăm nghe không bằng một thấy</em>, <em>trăm công nghìn việc</em>.',
   'ex': [['𤾓𢆥', 'trăm năm', 'một đời người (đời người hiếm khi quá trăm tuổi)'], ['𤾓花', 'trăm hoa', 'muôn loài hoa; 花 là chữ Hán “hoa”, Nôm mượn nguyên']],
   'tip': 'Chữ 百 (trăm) đội trên đầu chữ 林 (rừng): trăm cây gộp lại thành rừng.', 'kieu': False},
  {'c': '𢆥', 'r': 'năm', 'parts': [['南', 'nam', 'đọc gần “năm”', 'a'], ['年', 'niên', 'nghĩa là “năm”', 'y']],
   'about': 'Ở chữ này phần âm đứng bên trái, phần nghĩa đứng bên phải. Vị trí không cố định, phải nhìn xem phần nào gợi nghĩa, phần nào gợi âm.',
   'mean': 'Năm, khoảng thời gian mười hai tháng.',
   'ex': [['𤾓𢆥', 'trăm năm', 'cả một đời người']],
   'note': '<strong>Đừng nhầm:</strong> số đếm “năm” (số 5) là một chữ khác, <span class="ng" data-c="𠄼"></span>: cũng mượn 南 làm phần âm, nhưng phần nghĩa là 五 (ngũ, số năm). Cùng âm mà khác nghĩa thì chữ Nôm đổi phần nghĩa.',
   'tip': 'Người phương Nam (南) tính tuổi theo niên (年), tức theo năm.'},
  {'c': '𥪞', 'r': 'trong', 'parts': [['竜', 'long', '“rồng”, vần -ong', 'a'], ['内', 'nội', 'bên trong', 'y']],
   'about': ['竜 là cách viết khác của chữ 龍 (long, con rồng), gồm 立 ở trên và một thân có nét móc dài 乚. Trong chữ <span class="ng" data-c="𥪞"></span>, nét móc ấy kéo dài ra, ôm lấy chữ 内 từ phía dưới.',
             '<strong>Thứ tự viết:</strong> 立 → phần thân của 竜 → chữ 内 → nét móc dài viết sau cùng, vì nét bao phía dưới luôn để lại cuối. Bấm nút ▶ từng nét để thấy rõ.'],
   'mean': 'Bên trong, ở giữa (đối lập với “ngoài”). Cũng chỉ một khoảng thời gian: <em>trong ba ngày</em>.',
   'ex': [['𥪞𡎝', 'trong cõi', 'ở trong cõi đời']],
   'note': '<strong>Dị thể:</strong> nhiều sách khác viết “trong” là <span class="ng" data-c="𥪝"></span>, thay 内 (nội) bằng 中 (trung, ở giữa). Hai chữ cùng ý, chỉ khác phần nghĩa. Bài 20 sẽ nói thêm về dị thể.',
   'tip': 'Con rồng (竜) cuộn đuôi ôm chữ nội (内): cái gì nằm trong vòng ôm thì ở “trong”.'},
  {'c': '𡎝', 'r': 'cõi', 'parts': [['土', 'thổ', 'đất', 'y'], ['癸', 'quý', 'âm đầu “qu” gần “c”', 'a']],
   'about': 'Khi đứng bên trái làm bộ, chữ 土 viết hẹp lại và nét ngang cuối đổi thành nét <strong>hất</strong>. Đây là bộ <strong>Thổ</strong>, hay gặp ở các chữ về đất đai, vùng miền.',
   'mean': 'Một vùng đất rộng, một thế giới: <em>cõi trần</em>, <em>cõi tiên</em>, <em>cõi lòng</em>. “Cõi người ta” là thế giới loài người, cõi đời.',
   'ex': [['𡎝塵', 'cõi trần', 'cõi đời; 塵 trần nghĩa gốc là “bụi”']],
   'tip': 'Cõi là một vùng đất, nên có bộ Thổ (土) đứng bên.'},
  {'c': '𠊛', 'r': 'người', 'parts': [['㝵', 'ngại', 'âm đầu “ng”', 'a'], ['人', 'nhân', 'người', 'y']],
   'about': 'Chữ 㝵 chính là nửa bên phải của chữ 得 (đắc). Nhìn hình người đứng (人) ở bên phải là đoán được chữ này liên quan tới con người.',
   'mean': 'Con người; cũng dùng chỉ người khác (<em>của người phúc ta</em>).',
   'ex': [['𠊛些羅花坦', 'Người ta là hoa đất', 'tục ngữ: con người là tinh hoa của đất trời']],
   'tip': '“Người” có âm “ng” của “ngại” (㝵), và có hình người (人) đứng bên.'},
  {'c': '些', 'r': 'ta', 'kind': 'Mượn chữ Hán', 'parts': [['些', 'ta', 'chữ Hán, nghĩa gốc: chút ít, một vài', 'w']],
   'nomnote': 'giữ âm, bỏ nghĩa → “ta, chúng ta”',
   'about': ['Chữ duy nhất trong câu không phải ghép. Người xưa <strong>mượn nguyên chữ Hán 些</strong>, vốn đọc Hán Việt là “ta”, rồi dùng để ghi chữ “ta” của tiếng Việt. Âm giữ nguyên, nghĩa gốc “chút ít” bị bỏ đi. Đây là cách <strong>mượn âm</strong> (giả tá), rất hay gặp trong chữ Nôm.',
             'Về mặt hình, 些 gồm 此 (thử) ở trên và 二 ở dưới, viết trên trước dưới sau.'],
   'mean': 'Ta, mình, chúng ta. “Người ta” là người đời nói chung.',
   'ex': [['𠊛些', 'người ta', 'con người, người đời']],
   'tip': 'Chữ “ta” chỉ có 8 nét: chút ít (些) thôi mà vẫn là “ta”.'},
 ],
 'summary': {'small': 'Tổng kết', 'h2': 'Một công thức, năm chữ', 'html': '''
    <div class="legend"><span><i style="background:var(--p600)"></i>Phần chỉ nghĩa</span><span><i style="background:var(--o500)"></i>Phần gợi âm</span></div>
    <div class="scroll" style="margin-top:12px"><div class="scroll__row">
      <div class="syl"><span class="ng" data-c="𤾓" data-roles="ya"></span><span>trăm</span></div>
      <div class="syl"><span class="ng" data-c="𢆥" data-roles="ay"></span><span>năm</span></div>
      <div class="syl"><span class="ng" data-c="𥪞" data-roles="ay"></span><span>trong</span></div>
      <div class="syl"><span class="ng" data-c="𡎝" data-roles="ya"></span><span>cõi</span></div>
      <div class="syl"><span class="ng" data-c="𠊛" data-roles="ay"></span><span>người</span></div>
      <div class="syl"><span class="ng" data-c="些"></span><span>ta</span></div>
    </div></div>
    <p>Năm chữ đầu đều theo công thức <strong>chữ Hán chỉ nghĩa + chữ Hán gợi âm</strong>. Phần nghĩa cho biết chữ nói về cái gì (số trăm, năm tháng, bên trong, đất đai, con người). Phần âm cho biết chữ đọc gần giống âm nào. Chữ thứ sáu thì mượn nguyên một chữ Hán có âm giống.</p>
    <p>Khi gặp một chữ Nôm lạ, hãy tự hỏi: <strong>phần nào gợi nghĩa? phần nào gợi âm?</strong> Thường bạn sẽ đoán ra được cách đọc.</p>'''},
 'order': {'chars': '𤾓𢆥𥪞𡎝𠊛些', 'qn': 'Trăm năm trong cõi người ta'},
},
# ------------------------------------------------------------------ 2
{
 'n': 2, 'slug': 'chu-tai-chu-menh', 'part': P1, 'hero': '𡨸',
 'title': 'Chữ tài chữ mệnh khéo là ghét nhau',
 'blurb': 'Câu thứ hai Truyện Kiều: mượn âm, mượn nguyên chữ',
 'lead': 'Câu tám chữ thứ hai của Truyện Kiều. Câu này dùng đủ ba cách tạo chữ: mượn nguyên chữ Hán (tài, mệnh), mượn âm của chữ Hán (khéo, là, nhau), và ghép nghĩa + âm (chữ, ghét).',
 'text': {'label': 'Câu 1–2 Truyện Kiều', 'rows': [
     ['𤾓𢆥𥪞𡎝𠊛些', 'Trăm năm trong cõi người ta'],
     ['𡨸才𡨸命窖𱺵恄饒', 'Chữ tài chữ mệnh khéo là ghét nhau']],
     'mean': 'Trong khoảng trăm năm của một kiếp người, tài năng và số mệnh thường hay ghét nhau.', 'source': KIEU_SRC},
 'sections': [{'small': 'Đọc trước', 'h2': 'Ba cách mượn chữ trong một câu', 'html': '''
    <p>Câu này cho thấy người xưa dùng chữ Hán rất linh hoạt:</p>
    <ul class="dots">
      <li><strong>Mượn nguyên cả âm lẫn nghĩa</strong>: 才 tài, 命 mệnh là từ Hán Việt, viết đúng chữ Hán.</li>
      <li><strong>Mượn âm, bỏ nghĩa</strong>: 窖 (cái hầm) đọc thành “khéo”, 羅 (cái lưới) đọc thành “là”, 饒 (nhiều, dư dả) đọc thành “nhau”. Chỉ lấy âm thanh, không lấy nghĩa.</li>
      <li><strong>Ghép nghĩa + âm</strong>: <span class="ng" data-c="𡨸"></span> chữ, <span class="ng" data-c="恄"></span> ghét.</li>
    </ul>''' + NOTE_LA}],
 'chars': [
  {'c': '𡨸', 'r': 'chữ', 'parts': [['宁', 'trữ', 'âm “tr” gần “ch”, vần -ư', 'a'], ['字', 'tự', 'chữ viết', 'y']],
   'mean': 'Chữ viết; trong thơ còn chỉ một khái niệm, một “điều”: <em>chữ tài, chữ mệnh, chữ hiếu</em>.',
   'ex': [['𡨸才', 'chữ tài', 'cái tài'], ['𡨸命', 'chữ mệnh', 'số mệnh']],
   'tip': '宁 (trữ) gợi âm, 字 (tự, chữ) gợi nghĩa: chữ Nôm của chữ “chữ” cũng theo đúng công thức Bài 1.'},
  {'c': '才', 'r': 'tài', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['才', 'tài', 'tài năng (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Tài năng, khả năng hơn người. Thuý Kiều “sắc đành đòi một, tài đành hoạ hai”.',
   'ex': [['才命', 'tài mệnh', 'tài năng và số mệnh']],
   'tip': 'Chỉ 3 nét: một ngang, một sổ móc, một phẩy. Viết ngang trước, sổ móc, rồi phẩy cuối.'},
  {'c': '命', 'r': 'mệnh', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['命', 'mệnh', 'mệnh lệnh, số mệnh', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Số mệnh, số phận do trời định; cũng là mạng sống.',
   'ex': [['才命', 'tài mệnh', 'tài và mệnh']],
   'tip': 'Trên có mái 人 như chiếc ô che, dưới là 口 (miệng) và 卩: lời truyền xuống từ trên cao, tức là “mệnh”.'},
  {'c': '窖', 'r': 'khéo', 'kind': 'Mượn âm', 'parts': [['窖', '', 'chữ Hán, nghĩa gốc: hầm chứa, kho', 'w']], 'nomnote': 'mượn âm, bỏ nghĩa → “khéo”',
   'about': 'Chữ Hán 窖 (bộ Huyệt 穴 “cái hang” + 告) có nghĩa gốc là cái hầm. Người viết Nôm chỉ lấy âm của nó để ghi tiếng “khéo”. Nghĩa “cái hầm” không liên quan gì.',
   'mean': 'Khéo: giỏi, tinh tế (<em>khéo tay</em>). Trong câu Kiều, “khéo là” mang ý mỉa: “thật là, khéo thay”, như nói trời khéo trêu người.',
   'tip': 'Mái 穴 (cái hang) trên đầu chữ 告: nhớ “khéo” là chữ có mái hang.'},
  {'c': '羅', 'r': 'là', 'kind': 'Mượn âm', 'parts': [['羅', 'la', 'chữ Hán, nghĩa gốc: cái lưới, the lụa', 'w']], 'nomnote': 'đọc chệch la → là',
   'about': '羅 đọc Hán Việt là “la”. Chữ Nôm mượn âm này, đổi thanh thành “là”. Đổi thanh như vậy rất thường gặp: âm Nôm không cần trùng khít với âm Hán Việt.',
   'mean': 'Là: từ nối dùng để giải thích, định nghĩa (<em>Thuý Kiều là chị</em>).',
   'ex': [['𠊛些羅花坦', 'Người ta là hoa đất', 'tục ngữ']],
   'note': 'Trong bản Kiều 1871, chữ này hầu như luôn được viết tắt thành <span class="ng" data-c="𱺵"></span> (bộ 罒 ở trên, phần dưới viết thảo). Trang này vẽ bằng dạng đầy đủ.',
   'tip': 'Trên 罒 (cái lưới), dưới 維: nhớ “là” là chữ có cái lưới.', 'kieu': False},
  {'c': '恄', 'r': 'ghét', 'parts': [['忄', 'tâm', 'lòng, tình cảm', 'y'], ['吉', 'cát', 'vần -at gần -et', 'a']],
   'about': '忄 là dạng đứng bên trái của chữ 心 (tâm, trái tim). Chữ nào có bộ Tâm đứng thường nói về tình cảm, suy nghĩ: yêu, ghét, nhớ, buồn.',
   'mean': 'Ghét: không ưa, không thích. “Ghét nhau”: chống đối nhau, không chịu nhau.',
   'tip': 'Ghét là chuyện trong lòng (忄), nhưng âm thì “cát” (吉, tốt lành). Lòng ghét mà tên lại tốt lành, dễ nhớ vì trái ngược.'},
  {'c': '饒', 'r': 'nhau', 'kind': 'Mượn âm', 'parts': [['饒', 'nhiêu', 'chữ Hán, nghĩa gốc: nhiều, dư dả', 'w']], 'nomnote': 'đọc chệch nhiêu → nhau',
   'about': '饒 (bộ Thực 飠 + 堯 nghiêu) đọc Hán Việt là “nhiêu”, như trong “phì nhiêu”. Chữ Nôm mượn âm “nh-” để ghi tiếng “nhau”.',
   'mean': 'Nhau: chỉ quan hệ qua lại giữa hai bên (<em>thương nhau, ghét nhau</em>).',
   'tip': 'Phì nhiêu (饒) thì người ta mới chia cho nhau: nhiêu → nhau.'},
 ],
 'order': {'chars': '𡨸才𡨸命窖羅恄饒', 'qn': 'Chữ tài chữ mệnh khéo là ghét nhau'},
 'extra_readings': ['trăm', 'năm', 'trong', 'người'],
},
# ------------------------------------------------------------------ 3
{
 'n': 3, 'slug': 'net-but-va-bo-thu', 'part': P1, 'hero': '木',
 'title': 'Nét bút và 30 bộ thủ hay gặp',
 'blurb': 'Nhân, khẩu, thổ, thuỷ, mộc, tâm, nhật, nữ…',
 'lead': 'Bộ thủ là “phần chỉ nghĩa” quen mặt nhất trong chữ Nôm. Bài này ôn lại nét bút và học tám bộ thủ quan trọng nhất, mỗi bộ kèm những chữ Nôm hay dùng.',
 'sections': [
  {'small': 'Ôn lại', 'h2': 'Tám nét cơ bản', 'html': STROKES_HTML},
  {'small': 'Bảng tra', 'h2': '30 bộ thủ hay gặp', 'html': RAD_HTML},
 ],
 'chars': [
  {'c': '人', 'r': 'nhân · người', 'kind': 'Bộ thủ', 'parts': [['人', 'nhân', 'người; khi đứng bên trái viết thành 亻', 'w']], 'nomnote': 'bộ Nhân: chữ nói về con người',
   'mean': 'Bộ Nhân. Đứng riêng là chữ 人 (người). Đứng bên trái thì thành 亻 (nhân đứng), như trong 伮 (nó), 仍 (những), 仉 (kẻ).',
   'ex': [['𠊛', 'người', '㝵 ngại + 人 nhân'], ['伮', 'nó', '亻 + 奴 nô']],
   'tip': 'Hai nét: phẩy rồi mác, như một người đang dang chân bước.', 'kieu': False},
  {'c': '口', 'r': 'khẩu · miệng', 'kind': 'Bộ thủ', 'parts': [['口', 'khẩu', 'cái miệng', 'w']], 'nomnote': 'bộ Khẩu: lời nói, hoặc dấu báo âm Nôm',
   'mean': 'Bộ Khẩu, cái miệng. Trong chữ Nôm, 口 có hai vai: chỉ nghĩa “nói, ăn” (呐 nói, 咹 ăn), và làm <strong>dấu báo</strong> rằng chữ bên cạnh chỉ dùng để ghi âm (吧 và, 唄 với). Bài 19 sẽ học kỹ.',
   'ex': [['呐', 'nói', '口 + 内 nội'], ['咹', 'ăn', '口 + 安 an']],
   'tip': 'Ba nét: sổ trái, ngang gập, ngang đáy. Nét đáy viết sau cùng để “đóng miệng”.', 'kieu': False},
  {'c': '土', 'r': 'thổ · đất', 'kind': 'Bộ thủ', 'parts': [['土', 'thổ', 'đất; bên trái nét cuối thành nét hất', 'w']], 'nomnote': 'bộ Thổ: đất đai, nơi chốn',
   'mean': 'Bộ Thổ. Chữ có bộ này thường nói về đất đai, nơi chốn: <span class="ng" data-c="𡎝"></span> cõi, 塘 đường, 垌 đồng.',
   'ex': [['坦', 'đất', '土 + 旦 đán'], ['𡎝', 'cõi', '土 + 癸 quý']],
   'tip': 'Ngang ngắn trên, sổ, ngang dài dưới: mặt đất phẳng có một mầm cây nhô lên.', 'kieu': False},
  {'c': '水', 'r': 'thuỷ · nước', 'kind': 'Bộ thủ', 'parts': [['水', 'thuỷ', 'nước; bên trái viết thành 氵 (ba chấm thuỷ)', 'w']], 'nomnote': 'bộ Thuỷ: sông nước, chất lỏng',
   'mean': 'Bộ Thuỷ. Đứng bên trái thì thành <strong>ba chấm thuỷ 氵</strong>, gặp rất nhiều: 渃 nước, 滝 sông, 㳥 sóng, <span class="ng" data-c="𣷭"></span> bể.',
   'ex': [['渃', 'nước', '氵 + 若 nhược'], ['滝', 'sông', '氵 + 竜 long']],
   'tip': 'Ba chấm thuỷ như ba giọt nước nhỏ xuống bên trái chữ.', 'kieu': False},
  {'c': '木', 'r': 'mộc · cây', 'kind': 'Bộ thủ', 'parts': [['木', 'mộc', 'cây, gỗ', 'w']], 'nomnote': 'bộ Mộc: cây cối, đồ gỗ',
   'mean': 'Bộ Mộc, cái cây. Chữ có bộ này nói về cây cối hoặc đồ làm bằng gỗ: <span class="ng" data-c="𣘃"></span> cây, 梭 thoi, 橷 dâu.',
   'ex': [['𣘃', 'cây', '木 + 荄 cai']],
   'tip': 'Nét ngang là cành, nét sổ là thân, phẩy và mác là rễ toả xuống đất.', 'kieu': False},
  {'c': '心', 'r': 'tâm · lòng', 'kind': 'Bộ thủ', 'parts': [['心', 'tâm', 'tim, lòng; bên trái viết thành 忄', 'w']], 'nomnote': 'bộ Tâm: tình cảm, suy nghĩ',
   'mean': 'Bộ Tâm. Đứng dưới giữ hình 心 (như <span class="ng" data-c="𢚸"></span> lòng), đứng bên trái thành 忄 (như 恄 ghét, <span class="ng" data-c="𢖵"></span> nhớ, <span class="ng" data-c="𢞂"></span> buồn).',
   'ex': [['𢚸', 'lòng', '弄 lộng + 心 tâm'], ['恄', 'ghét', '忄 + 吉 cát']],
   'tip': 'Bốn nét: chấm, móc nằm, chấm, chấm. Như trái tim với ba giọt cảm xúc.', 'kieu': False},
  {'c': '日', 'r': 'nhật · ngày', 'kind': 'Bộ thủ', 'parts': [['日', 'nhật', 'mặt trời, ngày', 'w']], 'nomnote': 'bộ Nhật: thời gian, ánh sáng',
   'mean': 'Bộ Nhật, mặt trời. Chữ có bộ này thường nói về thời gian, nắng: <span class="ng" data-c="𣈜"></span> ngày, <span class="ng" data-c="𣌝"></span> nắng, <span class="ng" data-c="𣋁"></span> tối.',
   'ex': [['𣈜', 'ngày', '日 + 㝵 ngại']],
   'tip': 'Vào nhà trước, đóng cửa sau: nét ngang giữa viết trước nét đáy.', 'kieu': False},
  {'c': '女', 'r': 'nữ · phụ nữ', 'kind': 'Bộ thủ', 'parts': [['女', 'nữ', 'người con gái', 'w']], 'nomnote': 'bộ Nữ: phụ nữ, người thân',
   'mean': 'Bộ Nữ. Rất nhiều chữ Nôm chỉ người thân là phụ nữ có bộ này: 媄 mẹ, 㛪 em, 姉 chị, <span class="ng" data-c="𡞕"></span> vợ, 娘 nàng.',
   'ex': [['媄', 'mẹ', '女 + 美 mỹ'], ['㛪', 'em', '女 + 奄 yểm']],
   'tip': 'Ba nét: phẩy gập, phẩy, ngang. Hình người phụ nữ ngồi khoanh tay.', 'kieu': False},
 ],
 'extra_readings': ['nguyệt · trăng', 'thủ · tay', 'sơn · núi'],
},
# ------------------------------------------------------------------ 4
{
 'n': 4, 'slug': 'bon-cach-tao-chu-nom', 'part': P1, 'hero': '花',
 'title': 'Bốn cách tạo chữ Nôm',
 'blurb': 'Mượn nguyên, mượn âm, nghĩa + âm, nghĩa + nghĩa',
 'lead': 'Gần như mọi chữ Nôm đều làm từ chữ Hán theo bốn cách. Bài này lấy sáu chữ quen thuộc để minh hoạ từng cách.',
 'sections': [{'small': 'Tổng quan', 'h2': 'Bốn cách, một bảng', 'html': '''
    <table class="tbl"><thead><tr><th>Cách</th><th>Ví dụ</th><th>Giải thích</th></tr></thead><tbody>
    <tr><td><b>1. Mượn nguyên chữ Hán</b></td><td><span class="ng" data-c="花"></span> hoa</td><td>Giữ cả âm lẫn nghĩa. Đây là từ Hán Việt.</td></tr>
    <tr><td><b>2. Mượn âm, bỏ nghĩa</b></td><td><span class="ng" data-c="固"></span> có</td><td>Chữ Hán 固 (cố, “vững”) chỉ được mượn để ghi âm “có”.</td></tr>
    <tr><td><b>3. Ghép nghĩa + âm</b></td><td><span class="ng" data-c="渃" data-roles="ya"></span> nước</td><td>氵 (nước) chỉ nghĩa, 若 (nhược) gợi âm. Cách phổ biến nhất.</td></tr>
    <tr><td><b>4. Ghép nghĩa + nghĩa</b></td><td><span class="ng" data-c="𡗶" data-roles="yy"></span> trời</td><td>天 (trời) + 上 (trên): trời là cái ở trên.</td></tr>
    </tbody></table>
    <p>Ngoài ra còn có chữ <strong>viết tắt</strong> (như <span class="ng" data-c="𠬠"></span> một, <span class="ng" data-c="𧗱"></span> về) và chữ thêm <strong>dấu nháy</strong> hoặc bộ 口 để báo đọc chệch âm. Các bài sau sẽ gặp dần.</p>'''}],
 'chars': [
  {'c': '花', 'r': 'hoa', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['花', 'hoa', 'bông hoa (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Bông hoa. Từ Hán Việt đã quen trong tiếng Việt nên chữ Nôm dùng luôn chữ Hán.',
   'ex': [['𠊛些羅花坦', 'Người ta là hoa đất', 'tục ngữ']],
   'tip': 'Bộ Thảo 艹 (cỏ) trên đầu, chữ 化 (hoá, biến đổi) bên dưới: cỏ biến thành hoa.'},
  {'c': '固', 'r': 'có', 'kind': 'Mượn âm', 'parts': [['固', 'cố', 'chữ Hán, nghĩa gốc: vững chắc', 'w']], 'nomnote': 'đọc chệch cố → có',
   'about': 'Một trong những chữ Nôm dùng nhiều nhất. Người xưa lấy âm “cố” để ghi “có”, không quan tâm nghĩa “vững chắc”.',
   'mean': 'Có: tồn tại, sở hữu (<em>có nhà, có người</em>).',
   'ex': [['固茹', 'có nhà', 'Truyện Kiều câu 11: “Có nhà viên ngoại họ Vương”']],
   'tip': 'Khung 囗 bao lấy chữ 古 (cổ): đồ cổ cất trong hộp, tức là “có”.'},
  {'c': '没', 'r': 'một', 'kind': 'Mượn âm', 'parts': [['没', 'một', 'chữ Hán, nghĩa gốc: chìm, mất', 'w']], 'nomnote': 'giữ âm, bỏ nghĩa → số một',
   'about': 'Chữ Hán 没 đọc Hán Việt cũng là “một” nhưng nghĩa là “chìm, mất” (như <em>mai một</em>). Chữ Nôm lấy đúng âm ấy để ghi số một. Nhiều sách còn dùng dạng viết tắt <span class="ng" data-c="𠬠"></span>.',
   'mean': 'Số một; cũng là “một” trong <em>một mình, một lòng</em>.',
   'tip': 'Ba chấm thuỷ bên trái: vật chìm (没) xuống nước chỉ còn lại một mình.'},
  {'c': '渃', 'r': 'nước', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['若', 'nhược', 'vần -ược gần -ước', 'a']],
   'mean': 'Nước; cũng là đất nước, quốc gia (<em>nước non</em>).',
   'ex': [['渃𡽫', 'nước non', 'non sông, đất nước']],
   'tip': 'Ba chấm thuỷ (氵) cho nghĩa, chữ 若 (nhược) cho âm.'},
  {'c': '𡗶', 'r': 'trời', 'parts': [['天', 'thiên', 'trời', 'y'], ['上', 'thượng', 'trên', 'y']],
   'about': 'Cả hai phần đều chỉ nghĩa, không phần nào gợi âm. Đây là cách <strong>hội ý</strong> (ghép ý): trời là cái ở trên cao.',
   'mean': 'Bầu trời; cũng là ông trời, tạo hoá (<em>trời xanh quen với má hồng đánh ghen</em>).',
   'tip': '天 (trời) đặt trên 上 (trên): trời ở trên đầu ta.'},
  {'c': '𡛔', 'r': 'gái', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['丐', 'cái', 'vần -ai, âm đầu đổi c → g', 'a']],
   'mean': 'Con gái, người phụ nữ (<em>trai tài gái sắc</em>).',
   'ex': [['𡛔辰節行', 'gái thời tiết hạnh', 'Lục Vân Tiên: con gái thì giữ tiết hạnh']],
   'tip': 'Bộ Nữ (女) cho nghĩa, chữ 丐 (cái) cho âm: “cái” đọc thành “gái”.'},
 ],
 'extra_readings': ['nhà', 'đi', 'mẹ'],
},
# ------------------------------------------------------------------ 5
{
 'n': 5, 'slug': 'am-han-viet-va-am-nom', 'part': P1, 'hero': '𣈜',
 'title': 'Âm Hán Việt và âm Nôm',
 'blurb': 'Vì sao lâm gợi “trăm”, nam gợi “năm”',
 'lead': 'Phần gợi âm hiếm khi đọc y hệt âm Nôm. Bài này chỉ ra vài quy luật đổi âm hay gặp, để bạn đoán được cách đọc khi gặp chữ lạ.',
 'sections': [{'small': 'Quy luật', 'h2': 'Âm gợi ý đổi thế nào?', 'html': '''
    <p>Phần âm chỉ cần <strong>gần giống</strong> âm Nôm. Có bốn kiểu đổi hay gặp:</p>
    <table class="tbl"><thead><tr><th>Kiểu</th><th>Ví dụ</th><th>Ghi chú</th></tr></thead><tbody>
    <tr><td><b>Giữ nguyên, đổi thanh</b></td><td>西 tây → <span class="ng" data-c="𢬣"></span> tay</td><td>Chỉ đổi dấu thanh.</td></tr>
    <tr><td><b>Đổi vần</b></td><td>南 nam → <span class="ng" data-c="𢆥"></span> năm</td><td>Âm đầu giữ, vần đổi nhẹ.</td></tr>
    <tr><td><b>Giữ âm đầu</b></td><td>㝵 ngại → <span class="ng" data-c="𣈜"></span> ngày, <span class="ng" data-c="𠊛"></span> người</td><td>Chỉ cần cùng âm đầu “ng”.</td></tr>
    <tr><td><b>l → tr</b></td><td>林 lâm → <span class="ng" data-c="𤾓"></span> trăm, 來 lai → <span class="ng" data-c="𤳆"></span> trai</td><td>Dấu vết tiếng Việt cổ, khi “tr” còn đọc như “bl/tl”.</td></tr>
    </tbody></table>
    <div class="note"><strong>Vì sao l → tr?</strong> Các nhà nghiên cứu cho rằng tiếng Việt xưa có những phụ âm kép như <em>bl, tl</em> (từ điển của Alexandre de Rhodes năm 1651 vẫn còn ghi “blời” cho “trời”). Phụ âm kép ấy về sau thành “tr”, nhưng chữ Nôm làm từ trước đó vẫn giữ phần âm có “l”.</div>'''}],
 'chars': [
  {'c': '𣈜', 'r': 'ngày', 'parts': [['日', 'nhật', 'mặt trời, ngày', 'y'], ['㝵', 'ngại', 'giữ âm đầu “ng”', 'a']],
   'about': 'Phần âm 㝵 (ngại) cũng có trong chữ <span class="ng" data-c="𠊛"></span> người. Cùng phần âm, khác phần nghĩa: thêm 人 thành “người”, thêm 日 thành “ngày”.',
   'mean': 'Ngày, khoảng thời gian có mặt trời; cũng là “ngày” trong <em>ngày xưa, ngày mai</em>.',
   'tip': 'Mặt trời (日) đi qua là hết một ngày.'},
  {'c': '𢬣', 'r': 'tay', 'parts': [['扌', 'thủ', 'tay (dạng bên trái của 手)', 'y'], ['西', 'tây', 'chỉ đổi thanh: tây → tay', 'a']],
   'mean': 'Bàn tay, cánh tay; cũng chỉ người làm việc (<em>tay kẻ nặn</em>).',
   'ex': [['𢬣几揑', 'tay kẻ nặn', 'Hồ Xuân Hương, Bánh trôi nước']],
   'tip': 'Bộ Thủ 扌 (tay) cho nghĩa, chữ 西 (tây) cho âm: tây đổi thanh thành tay.'},
  {'c': '𤳆', 'r': 'trai', 'parts': [['男', 'nam', 'con trai', 'y'], ['來', 'lai', 'l → tr', 'a']],
   'mean': 'Con trai, đàn ông (<em>một trai con thứ</em>).',
   'about': 'Truyện Kiều câu 13 viết “Một trai con thứ rốt lòng” với đúng chữ này. Phần âm 來 (lai) cho thấy quy luật l → tr.',
   'tip': '男 (nam) là con trai, 來 (lai) đọc thành “trai”.'},
  {'c': '𢖵', 'r': 'nhớ', 'parts': [['忄', 'tâm', 'lòng, tình cảm', 'y'], ['女', 'nữ', 'gợi phần vần -ư/-ơ', 'a']],
   'mean': 'Nhớ: giữ trong trí, hoặc mong nhớ một người (<em>uống nước nhớ nguồn</em>).',
   'tip': 'Nhớ là chuyện trong lòng (忄).'},
  {'c': '𧷺', 'r': 'tròn', 'parts': [['員', 'viên', 'tròn, viên tròn', 'y'], ['侖', 'luân', 'l → tr, vần -uân gần -on', 'a']],
   'about': '員 vốn có nghĩa liên quan tới hình tròn (cùng gốc với 圓 viên). Phần âm 侖 (luân) lại cho thêm một ví dụ của quy luật l → tr.',
   'mean': 'Tròn: có hình như vòng tròn; cũng là trọn vẹn (<em>tròn chữ hiếu</em>).',
   'ex': [['分㛪𧷺', 'phận em tròn', 'Hồ Xuân Hương, Bánh trôi nước']],
   'tip': 'Chữ 員 (viên, tròn) cho nghĩa, chữ 侖 (luân) cho âm: luân → tròn.'},
 ],
 'extra_readings': ['trăm', 'năm', 'người', 'trời'],
},
# ------------------------------------------------------------------ 6
{
 'n': 6, 'slug': 'so-dem-mot-den-muoi', 'part': P2, 'hero': '𨑮',
 'title': 'Số đếm từ một đến mười',
 'blurb': 'một, hai, ba… mười',
 'lead': 'Mười chữ số đếm là ví dụ đẹp nhất của công thức nghĩa + âm: phần nghĩa thường là chính chữ số Hán (二, 三, 五, 六…), phần âm là một chữ Hán đọc gần giống.',
 'sections': [{'small': 'Nhìn chung', 'h2': 'Mười chữ, một khuôn', 'html': '''
    <div class="scroll"><div class="scroll__row">
      <div class="syl"><span class="ng" data-c="𠬠"></span><span>một</span></div>
      <div class="syl"><span class="ng" data-c="𠄩" data-roles="ay"></span><span>hai</span></div>
      <div class="syl"><span class="ng" data-c="𠀧" data-roles="ay"></span><span>ba</span></div>
      <div class="syl"><span class="ng" data-c="𦊚" data-roles="ya"></span><span>bốn</span></div>
      <div class="syl"><span class="ng" data-c="𠄼" data-roles="ay"></span><span>năm</span></div>
    </div><div class="scroll__row">
      <div class="syl"><span class="ng" data-c="𦒹" data-roles="ay"></span><span>sáu</span></div>
      <div class="syl"><span class="ng" data-c="𬙞" data-roles="ay"></span><span>bảy</span></div>
      <div class="syl"><span class="ng" data-c="𠔭" data-roles="ya"></span><span>tám</span></div>
      <div class="syl"><span class="ng" data-c="𠃩" data-roles="ya"></span><span>chín</span></div>
      <div class="syl"><span class="ng" data-c="𨑮"></span><span>mười</span></div>
    </div></div>
    <p>Màu <span style="color:var(--p600);font-weight:700">tím</span> là chữ số Hán chỉ nghĩa (二 nhị, 三 tam, 五 ngũ…), màu <span style="color:var(--o700);font-weight:700">cam</span> là phần gợi âm. Riêng “một” dùng dạng viết tắt.</p>'''}],
 'chars': [
  {'c': '𠬠', 'r': 'một', 'kind': 'Viết tắt',
   'about': ['Chữ “một” có hai cách viết hay gặp: chữ Hán mượn âm 没 (Bài 4), và dạng viết tắt <span class="ng" data-c="𠬠"></span> này. Dạng tắt chỉ có 4 nét nên rất được ưa dùng.',
             'Trong bản Kiều 1871, “một” thường viết 没, còn sách in sau này hay dùng <span class="ng" data-c="𠬠"></span>.'],
   'mean': 'Số một.', 'ex': [['𠬠𢚸', 'một lòng', 'hết lòng, chung thuỷ']],
   'tip': 'Hai chấm trên đầu chữ 又: chỉ bốn nét, nhanh như đếm “một”.'},
  {'c': '𠄩', 'r': 'hai', 'parts': [['台', 'thai', 'âm đầu th → h, vần -ai', 'a'], ['二', 'nhị', 'số hai', 'y']],
   'mean': 'Số hai.', 'ex': [['𠄩京', 'hai kinh', 'Truyện Kiều câu 10: “Bốn phương phẳng lặng, hai kinh vững vàng”']],
   'tip': '台 (thai) gợi âm, 二 (hai nét ngang) là số hai.'},
  {'c': '𠀧', 'r': 'ba', 'parts': [['巴', 'ba', 'đọc đúng “ba”', 'a'], ['三', 'tam', 'số ba', 'y']],
   'about': 'Nét móc cuối của 巴 kéo dài, ôm chữ 三 từ phía dưới. Theo quy tắc nét bao dưới viết sau cùng, ta viết 巴 (trừ nét móc), rồi 三, rồi mới viết nét móc dài.',
   'mean': 'Số ba.', 'ex': [['𠤩浽𠀧沉', 'bảy nổi ba chìm', 'Hồ Xuân Hương, Bánh trôi nước']],
   'tip': '巴 (ba) ôm lấy ba nét ngang 三.'},
  {'c': '𦊚', 'r': 'bốn', 'parts': [['罒', 'võng', 'ở đây là dạng gọn của 四 (tứ, số bốn)', 'y'], ['本', 'bản', 'âm đầu b, vần -an gần -ôn', 'a']],
   'about': 'Phần trên trông như bộ 罒 (cái lưới), thực ra là chữ 四 (tứ, bốn) viết dẹt lại cho vừa chỗ.',
   'mean': 'Số bốn.', 'ex': [['𦊚方', 'bốn phương', 'Truyện Kiều câu 10']],
   'tip': '四 (bốn) viết dẹt đội lên chữ 本 (bản): bốn → bản → bốn.'},
  {'c': '𠄼', 'r': 'năm', 'parts': [['南', 'nam', 'đọc gần “năm”', 'a'], ['五', 'ngũ', 'số năm', 'y']],
   'about': 'So với chữ <span class="ng" data-c="𢆥"></span> (năm, năm tháng) ở Bài 1: cùng phần âm 南, nhưng phần nghĩa đổi từ 年 (niên) sang 五 (ngũ).',
   'mean': 'Số năm (5).',
   'tip': 'Năm tháng có 年, số năm có 五. Phần âm chung là 南.'},
  {'c': '𦒹', 'r': 'sáu', 'parts': [['老', 'lão', 'vần -ao gần -au', 'a'], ['六', 'lục', 'số sáu', 'y']],
   'about': 'Lại một chữ “bao dưới”: nét móc cuối của 老 kéo dài ôm chữ 六.',
   'mean': 'Số sáu.', 'ex': [['𦒹𨑮', 'sáu mươi', 'Truyện Kiều câu 40: “Thiều quang chín chục đã ngoài sáu mươi”']],
   'tip': 'Ông lão (老) ôm sáu (六) đứa cháu.'},
  {'c': '𬙞', 'r': 'bảy', 'parts': [['罢', 'bãi', 'đổi vần -ai → -ay', 'a'], ['𠤎', 'thất', 'dạng cổ của 七, số bảy', 'y']],
   'about': 'Phần nghĩa là 𠤎, một dạng viết của 七 (thất, bảy). Bài Bánh trôi nước của Hồ Xuân Hương dùng một chữ “bảy” khác: <span class="ng" data-c="𠤩"></span>.',
   'mean': 'Số bảy.',
   'tip': '罢 (bãi) đổi thành “bảy”, cộng với số bảy 七.'},
  {'c': '𠔭', 'r': 'tám', 'parts': [['八', 'bát', 'số tám', 'y'], ['參', 'tham', 'vần -am, âm đầu th → t', 'a']],
   'mean': 'Số tám.', 'ex': [['𠄩𠔭', 'hai tám', 'tức 16 tuổi (“tuổi vừa hai tám” trong Lục Vân Tiên)']],
   'tip': '八 (tám) đứng trước, 參 (tham) gợi âm: tham → tám.', 'kieu': False},
  {'c': '𠃩', 'r': 'chín', 'parts': [['九', 'cửu', 'số chín', 'y'], ['㐱', 'chẩn', 'đổi vần -ân → -in', 'a']],
   'about': 'Nét móc của 九 kéo dài ôm chữ 㐱. Viết 九 (phẩy trước), rồi 㐱, nét móc dài viết cuối.',
   'mean': 'Số chín; cũng là “chín” (quả chín) khi mượn âm.', 'ex': [['𠃩𨔿', 'chín chục', 'chín mươi (Truyện Kiều câu 40)']],
   'tip': '九 (chín) ôm 㐱 (chẩn): chẩn → chín.'},
  {'c': '𨑮', 'r': 'mười', 'parts': [['辶', 'sước', 'bộ “đi”, bao bên dưới', 'w'], ['什', 'thập', 'mười (nhóm mười người)', 'y']],
   'about': 'Bộ 辶 bao quanh phía dưới–trái. Theo quy tắc, phần bên trong (什) viết trước, bộ 辶 viết sau cùng.',
   'mean': 'Số mười.', 'ex': [['𨑮分院𨑮', 'mười phân vẹn mười', 'Truyện Kiều câu 18: hoàn hảo, không chê vào đâu được']],
   'tip': '什 (thập) là mười; bộ 辶 viết sau cùng như đường đi bọc lấy con số.'},
 ],
},
# ------------------------------------------------------------------ 7
{
 'n': 7, 'slug': 'troi-dat-nuoc-non', 'part': P2, 'hero': '𡽫',
 'title': 'Đất, nước, non, sông, mây, mưa',
 'blurb': 'Thiên nhiên quanh ta',
 'lead': 'Tám chữ về thiên nhiên. Để ý các bộ thủ: 土 đất, 山 núi, 氵 nước, 雨 mưa, 風 gió, 月 trăng. Thấy bộ là đoán được nghĩa.',
 'chars': [
  {'c': '坦', 'r': 'đất', 'parts': [['土', 'thổ', 'đất', 'y'], ['旦', 'đán', 'âm đầu đ, vần -an gần -ât', 'a']],
   'about': '坦 vốn là chữ Hán (thản, bằng phẳng). Chữ Nôm mượn lại nhưng đọc theo phần âm 旦 thành “đất”, đúng với nghĩa của bộ 土.',
   'mean': 'Đất, mặt đất; cũng là đất nước (<em>trời đất</em>).',
   'ex': [['𠊛些羅花坦', 'Người ta là hoa đất', 'tục ngữ']],
   'tip': 'Bộ Thổ (土) là đất, chữ 旦 (đán) gợi âm.'},
  {'c': '𡽫', 'r': 'non', 'parts': [['山', 'sơn', 'núi', 'y'], ['嫩', 'nộn', 'âm đầu n, vần -ôn gần -on', 'a']],
   'mean': 'Núi (<em>non cao</em>); “nước non” là đất nước. Chữ “non” (non trẻ) thì viết khác.',
   'ex': [['渃𡽫', 'nước non', 'non sông, đất nước']],
   'tip': 'Núi (山) trên, 嫩 (nộn) dưới: nộn → non.'},
  {'c': '𡶀', 'r': 'núi', 'parts': [['山', 'sơn', 'núi', 'y'], ['内', 'nội', 'âm đầu n, vần -ôi gần -ui', 'a']],
   'mean': 'Núi (<em>Công cha như núi Thái Sơn</em>).',
   'ex': [['𡶀泰山', 'núi Thái Sơn', 'ca dao']],
   'tip': '内 (nội) nằm dưới chân núi 山: nội → núi.'},
  {'c': '滝', 'r': 'sông', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['竜', 'long', 'vần -ong', 'a']],
   'about': 'Phần âm 竜 (long) cũng có trong chữ <span class="ng" data-c="𥪞"></span> (trong). Ở đây không bao quanh mà đứng bên phải.',
   'mean': 'Sông, dòng nước lớn.',
   'tip': 'Ba chấm thuỷ cạnh con rồng (竜): rồng sống dưới sông.'},
  {'c': '𩄲', 'r': 'mây', 'parts': [['雨', 'vũ', 'mưa, chuyện trời', 'y'], ['迷', 'mê', 'âm đầu m, vần -ê gần -ây', 'a']],
   'about': 'Bộ 雨 (vũ, mưa) đội trên đầu, viết dẹt lại. Chữ có bộ này nói về hiện tượng trên trời: mây, mưa, sương, sấm.',
   'mean': 'Mây (<em>chân mây mặt đất</em>).',
   'tip': 'Bộ Vũ trên đầu là trời mưa, 迷 (mê) dưới: mê → mây.'},
  {'c': '𩅹', 'r': 'mưa', 'parts': [['雨', 'vũ', 'mưa', 'y'], ['湄', 'mi', 'âm đầu m', 'a']],
   'mean': 'Mưa.',
   'tip': 'Hai lần nước: bộ 雨 trên, và chữ 湄 (mi, bờ nước) có ba chấm thuỷ ở dưới.', 'kieu': False},
  {'c': '𩙍', 'r': 'gió', 'parts': [['風', 'phong', 'gió', 'y'], ['愈', 'dũ', 'đọc gần “gió”', 'a']],
   'about': 'Truyện Kiều bản 1871 viết “gió” bằng một chữ khác: <span class="ng" data-c="𩙌"></span> (風 viết tắt ở trên, 逾 du ở dưới). Cả hai đều lấy âm “du/dũ” để gợi “gió”.',
   'mean': 'Gió (<em>sóng gió</em>: gian nan).',
   'tip': '風 (phong) là gió, 愈 (dũ) đọc gần “gió”.'},
  {'c': '𦝄', 'r': 'trăng', 'parts': [['月', 'nguyệt', 'mặt trăng', 'y'], ['夌', 'lăng', 'l → tr, vần -ăng', 'a']],
   'about': 'Thêm một ví dụ của quy luật l → tr (Bài 5): 夌 (lăng) gợi âm “trăng”.',
   'mean': 'Mặt trăng (<em>vầng trăng</em>).',
   'tip': '月 (trăng) cho nghĩa, 夌 (lăng) cho âm: lăng → trăng.'},
 ],
 'extra_readings': ['trời', 'biển', 'nắng'],
},
# ------------------------------------------------------------------ 8
{
 'n': 8, 'slug': 'gia-dinh', 'part': P2, 'hero': '媄',
 'title': 'Gia đình',
 'blurb': 'cha, mẹ, con, anh, em, ông, bà',
 'lead': 'Mười chữ chỉ người trong nhà. Bộ 女 (nữ) xuất hiện dày đặc ở các chữ chỉ phụ nữ: mẹ, em, chị, vợ.',
 'chars': [
  {'c': '吒', 'r': 'cha', 'kind': 'Mượn âm', 'parts': [['吒', 'trá', 'chữ Hán (tiếng quát mắng)', 'w']], 'nomnote': 'đọc chệch trá → cha',
   'about': 'Chữ Hán 吒 có bộ 口; chữ Nôm chỉ mượn âm “tr-a” để ghi “cha”. Bộ 口 ở đây cũng là dấu báo “đọc theo âm Nôm” (Bài 19).',
   'mean': 'Cha, bố.', 'ex': [['功吒', 'công cha', 'ca dao: “Công cha như núi Thái Sơn”']],
   'tip': 'Miệng (口) gọi “cha”.'},
  {'c': '媄', 'r': 'mẹ', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['美', 'mỹ', 'âm đầu m', 'a']],
   'mean': 'Mẹ.', 'ex': [['義媄', 'nghĩa mẹ', 'ca dao']],
   'tip': 'Người phụ nữ (女) đẹp nhất (美) là mẹ.'},
  {'c': '𡥵', 'r': 'con', 'parts': [['子', 'tử', 'con', 'y'], ['昆', 'côn', 'vần -ôn gần -on', 'a']],
   'mean': 'Con (người con); cũng là loại từ: <em>con én, con đường</em>.',
   'tip': '子 (tử) là con, 昆 (côn) đọc gần “con”.'},
  {'c': '英', 'r': 'anh', 'kind': 'Mượn âm', 'parts': [['英', 'anh', 'chữ Hán: tinh hoa, tài giỏi', 'w']], 'nomnote': 'giữ âm, bỏ nghĩa → anh (anh trai)',
   'mean': 'Anh: người con trai sinh trước; cũng dùng gọi người con trai ngang hàng.',
   'about': 'Chữ Hán 英 (anh hùng) đọc đúng “anh”, nên được mượn để ghi “anh” trong gia đình. Có sách viết thêm bộ nhân thành 偀.',
   'tip': 'Anh hùng (英) là anh.', 'kieu': False},
  {'c': '㛪', 'r': 'em', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['奄', 'yểm', 'vần -em', 'a']],
   'mean': 'Em: người sinh sau; trong thơ là lời người con gái tự xưng (<em>Thân em vừa trắng lại vừa tròn</em>).',
   'ex': [['身㛪', 'thân em', 'Hồ Xuân Hương']],
   'tip': 'Bộ Nữ (女) cạnh 奄 (yểm): yểm → em.'},
  {'c': '翁', 'r': 'ông', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['翁', 'ông', 'ông lão (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Ông: cha của cha mẹ; người đàn ông lớn tuổi.',
   'tip': 'Trên 公 (công), dưới 羽 (vũ, lông chim): ông già râu tóc bạc như lông.'},
  {'c': '婆', 'r': 'bà', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['婆', 'bà', 'bà già (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Bà: mẹ của cha mẹ; người phụ nữ lớn tuổi.',
   'tip': '波 (ba, sóng) trên, 女 dưới: “ba” + nữ → bà.'},
  {'c': '姉', 'r': 'chị', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['市', 'thị', 'vần -i, th → ch', 'a']],
   'about': '姉 là chữ Hán (tỉ, chị gái). Chữ Nôm mượn lại và đọc theo phần âm 市 (thị) thành “chị”.',
   'mean': 'Chị: người con gái sinh trước (<em>Thuý Kiều là chị, em là Thuý Vân</em>).',
   'tip': '女 (nữ) + 市 (thị): thị → chị.'},
  {'c': '𡞕', 'r': 'vợ', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['备', 'bị', 'b → v', 'a']],
   'mean': 'Vợ.', 'ex': [['𡞕𫯳', 'vợ chồng', '']],
   'tip': 'Người phụ nữ (女) chuẩn bị (备) cơm nước: “bị” đọc thành “vợ”.'},
  {'c': '𫯳', 'r': 'chồng', 'parts': [['重', 'trùng', 'tr → ch, vần -ung gần -ông', 'a'], ['夫', 'phu', 'chồng', 'y']],
   'mean': 'Chồng.', 'ex': [['油㛪𢧚𡞕𢧚𫯳', 'dầu em nên vợ nên chồng', 'Truyện Kiều câu 737']],
   'tip': '夫 (phu) là chồng, 重 (trùng) đọc gần “chồng”.'},
 ],
 'extra_readings': ['cháu', 'cô', 'dì'],
},
# ------------------------------------------------------------------ 9
{
 'n': 9, 'slug': 'than-the', 'part': P2, 'hero': '𩈘',
 'title': 'Thân thể',
 'blurb': 'đầu, mặt, mắt, tai, miệng, tóc, chân, má',
 'lead': 'Tám chữ chỉ bộ phận cơ thể. Bộ thủ là manh mối lớn nhất: 目 mắt, 耳 tai, 口 miệng, 髟 tóc, 𧾷 chân, 月 (thịt) má.',
 'chars': [
  {'c': '頭', 'r': 'đầu', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['頭', 'đầu', 'cái đầu (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Cái đầu; cũng là phần đầu tiên (<em>đầu lòng</em>: con đầu).',
   'tip': '豆 (đậu) bên trái gợi âm, 頁 (hiệt, cái đầu) bên phải chỉ nghĩa: ngay trong chữ Hán đã là kiểu nghĩa + âm.'},
  {'c': '𩈘', 'r': 'mặt', 'parts': [['末', 'mạt', 'âm đầu m, vần -at gần -ăt', 'a'], ['面', 'diện', 'mặt', 'y']],
   'mean': 'Mặt; cũng là bề mặt (<em>mặt đất, mặt nước</em>).',
   'ex': [['蹎𩄲𩈘坦', 'chân mây mặt đất', 'Truyện Kiều câu 1052']],
   'tip': '面 (diện, mặt) cho nghĩa, 末 (mạt) cho âm.'},
  {'c': '眜', 'r': 'mắt', 'parts': [['目', 'mục', 'mắt', 'y'], ['末', 'mạt', 'âm đầu m', 'a']],
   'about': 'Cùng phần âm 末 với chữ <span class="ng" data-c="𩈘"></span> (mặt): đổi phần nghĩa 面 (mặt) thành 目 (mắt).',
   'mean': 'Con mắt.',
   'tip': 'Mặt có 面, mắt có 目, chung phần âm 末.'},
  {'c': '𦖻', 'r': 'tai', 'parts': [['耳', 'nhĩ', 'tai', 'y'], ['思', 'tư', 'âm đầu t', 'a']],
   'mean': 'Cái tai.',
   'tip': 'Tai (耳) dùng để nghe rồi suy tư (思).', 'kieu': False},
  {'c': '𠰘', 'r': 'miệng', 'parts': [['口', 'khẩu', 'miệng', 'y'], ['皿', 'mãnh', 'âm đầu m', 'a']],
   'mean': 'Cái miệng (<em>đinh ninh hai miệng một lời</em>).',
   'tip': '口 là miệng, 皿 (mãnh, cái bát) gợi âm.'},
  {'c': '𩯀', 'r': 'tóc', 'parts': [['髟', 'tiêu', 'tóc dài', 'y'], ['速', 'tốc', 'đổi thanh: tốc → tóc', 'a']],
   'mean': 'Tóc (<em>mây thua nước tóc</em>).',
   'ex': [['𩯀𩄲', 'tóc mây', 'tóc đẹp như mây (Truyện Kiều câu 448)']],
   'tip': 'Bộ 髟 (tóc dài) trên đầu, 速 (tốc) dưới: tốc → tóc.'},
  {'c': '蹎', 'r': 'chân', 'parts': [['𧾷', 'túc', 'chân (dạng bên trái của 足)', 'y'], ['真', 'chân', 'đọc đúng “chân”', 'a']],
   'mean': 'Bàn chân; cũng là phần dưới cùng (<em>chân trời, chân mây</em>).',
   'ex': [['蹎𡗶', 'chân trời', 'Truyện Kiều câu 41: “Cỏ non xanh tận chân trời”']],
   'tip': 'Bộ Túc (𧾷) là chân, 真 (chân) là âm: “chân” viết bằng chân.'},
  {'c': '𦟐', 'r': 'má', 'parts': [['月', 'nhục', 'thịt (bộ 月 ở đây là 肉 viết gọn)', 'y'], ['馬', 'mã', 'đổi thanh: mã → má', 'a']],
   'about': 'Bộ 月 bên trái chữ thường không phải “trăng” mà là 肉 (nhục, thịt) viết gọn, chỉ bộ phận cơ thể: gan, ruột, má.',
   'mean': 'Má, gò má; “má hồng” chỉ người con gái đẹp.',
   'tip': 'Thịt (月) cạnh con ngựa (馬 mã): mã → má.'},
 ],
 'extra_readings': ['tay', 'mũi', 'lưng'],
},
# ------------------------------------------------------------------ 10
{
 'n': 10, 'slug': 'co-cay-hoa-la-mau-sac', 'part': P2, 'hero': '𣘃',
 'title': 'Cỏ cây, hoa lá, màu sắc',
 'blurb': 'cây, lá, cỏ, xanh, đỏ, trắng, vàng, đen',
 'lead': 'Ba chữ về cây cỏ và năm chữ chỉ màu. Chữ màu thường lấy chính chữ màu Hán làm phần nghĩa: 赤 đỏ, 白 trắng, 黑 đen, 金 vàng.',
 'chars': [
  {'c': '𣘃', 'r': 'cây', 'parts': [['木', 'mộc', 'cây', 'y'], ['荄', 'cai', 'âm đầu c, vần -ai gần -ây', 'a']],
   'mean': 'Cây (<em>ăn quả nhớ kẻ trồng cây</em>).',
   'tip': '木 (cây) cho nghĩa, 荄 (cai, rễ cỏ) cho âm.'},
  {'c': '蘿', 'r': 'lá', 'kind': 'Mượn âm', 'parts': [['蘿', 'la', 'chữ Hán: dây leo', 'w']], 'nomnote': 'đổi thanh la → lá',
   'about': 'Chữ Hán 蘿 (la, cây leo) có bộ 艹 (cỏ cây), nên vừa gần âm vừa gần nghĩa với “lá”. Bên dưới là 羅 (la), chữ “là” của Bài 2.',
   'mean': 'Lá cây.',
   'tip': 'Chữ 羅 (là) đội thêm bộ cỏ 艹 thành “lá”.', 'kieu': False},
  {'c': '𦹵', 'r': 'cỏ', 'parts': [['草', 'thảo', 'cỏ', 'y'], ['古', 'cổ', 'đổi thanh: cổ → cỏ', 'a']],
   'mean': 'Cỏ (<em>cỏ non xanh tận chân trời</em>).',
   'tip': '草 (thảo, cỏ) cho nghĩa, 古 (cổ) cho âm.'},
  {'c': '撑', 'r': 'xanh', 'kind': 'Mượn âm', 'parts': [['撑', 'xanh', 'chữ Hán: chống, đẩy', 'w']], 'nomnote': 'giữ âm, bỏ nghĩa → màu xanh',
   'mean': 'Màu xanh (lá cây, trời). “Trời xanh” cũng chỉ ông trời.',
   'ex': [['𡗶撑', 'trời xanh', 'Truyện Kiều câu 6']],
   'tip': 'Tay (扌) chống (撑) lên trời xanh.'},
  {'c': '𧹼', 'r': 'đỏ', 'parts': [['赤', 'xích', 'màu đỏ', 'y'], ['都', 'đô', 'âm đầu đ, vần -ô gần -o', 'a']],
   'mean': 'Màu đỏ.',
   'tip': '赤 (xích, đỏ) trên, 都 (đô) dưới: đô → đỏ.', 'kieu': False},
  {'c': '𤽸', 'r': 'trắng', 'parts': [['白', 'bạch', 'màu trắng', 'y'], ['壯', 'tráng', 'đổi thanh: tráng → trắng', 'a']],
   'mean': 'Màu trắng (<em>thân em thì trắng</em>).',
   'tip': '白 (bạch) là trắng, 壯 (tráng) gợi âm.'},
  {'c': '鐄', 'r': 'vàng', 'parts': [['金', 'kim', 'kim loại, vàng', 'y'], ['黃', 'hoàng', 'màu vàng; vần -oàng gần -àng', 'a']],
   'about': '黃 (hoàng) vừa gợi âm vừa mang nghĩa “màu vàng”. 金 (kim) chỉ kim loại quý. Ghép lại thành “vàng” (cả màu vàng lẫn kim loại vàng).',
   'mean': 'Vàng: màu vàng, hoặc kim loại vàng (<em>dao vàng, cát vàng</em>).',
   'tip': 'Kim loại (金) màu vàng (黃) chính là vàng.'},
  {'c': '黰', 'r': 'đen', 'parts': [['黑', 'hắc', 'màu đen', 'y'], ['真', 'chân', 'gợi âm', 'a']],
   'mean': 'Màu đen.',
   'tip': '黑 (hắc, đen) bên trái là manh mối chính.', 'kieu': False},
 ],
 'extra_readings': ['hoa', 'tím', 'hồng'],
},
]
