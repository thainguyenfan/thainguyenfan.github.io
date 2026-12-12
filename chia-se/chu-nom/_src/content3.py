# Nội dung Bài 21–30: đọc văn bản Nôm
import json, os

P5, P6 = 'Phần V · Đọc văn bản Nôm', 'Phần VI · Truyện Kiều'
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'texts.json'), encoding='utf-8'))

VNPF = lambda what, url: f'{what}, theo <a href="{url}" rel="noopener">Quỹ Bảo tồn di sản chữ Nôm (VNPF)</a>.'
KIEU_URL = 'https://nomfoundation.org/nom-project/tale-of-kieu/tale-of-kieu-version-1871'
K = lambda: VNPF('Truyện Kiều, bản Liễu Văn Đường 1871', KIEU_URL)
SELF = 'Phiên chữ Nôm minh hoạ, dùng các chữ trong bảng chữ Nôm chuẩn của ChuNom.org. Ca dao, tục ngữ vốn truyền miệng nên không có một bản chữ Nôm duy nhất.'
NOTE_LA = '<div class="note"><strong>Về chữ “là”:</strong> văn bản gốc viết <span class="ng" data-c="𱺵"></span>, dạng viết tắt của 羅 (la). Trang này vẽ chữ ấy bằng dạng đầy đủ 羅.</div>'


def kieu_rows(key):
    return [[r[0], r[1].rstrip(',.;:!?'), r[2]] for r in T[key]]


LESSONS = [
# ------------------------------------------------------------------ 21
{
 'n': 21, 'slug': 'ca-dao-cong-cha', 'part': P5, 'hero': '吒',
 'title': 'Ca dao: Công cha như núi Thái Sơn',
 'blurb': 'Đọc trọn một bài ca dao',
 'lead': 'Bài ca dao về công ơn cha mẹ mà ai cũng thuộc. Bạn đã biết khá nhiều chữ trong bài; sáu chữ mới được học kỹ bên dưới.',
 'text': {'label': 'Ca dao Công cha', 'rows': [
     ['功吒如𡶀泰山', 'Công cha như núi Thái Sơn'],
     ['義媄如渃𥪞源沚𦋦', 'Nghĩa mẹ như nước trong nguồn chảy ra'],
     ['𠬠𢚸𥚤媄敬吒', 'Một lòng thờ mẹ kính cha'],
     ['朱𧷺𡨸孝㵋羅道𡥵', 'Cho tròn chữ hiếu mới là đạo con']],
     'mean': 'Công ơn cha lớn như núi Thái Sơn, nghĩa mẹ dồi dào như nước nguồn chảy mãi. Hết lòng kính thờ cha mẹ mới tròn đạo làm con.', 'source': SELF},
 'sections': [{'small': 'Đọc trước', 'h2': 'Những chữ đã quen', 'html': '''
    <p>Trong bài có nhiều chữ đã học: <span class="ng" data-c="吒"></span> cha, <span class="ng" data-c="媄"></span> mẹ (Bài 8), <span class="ng" data-c="𡶀"></span> núi (Bài 7), <span class="ng" data-c="渃"></span> nước (Bài 4), <span class="ng" data-c="𥪞"></span> trong (Bài 1), <span class="ng" data-c="𠬠"></span> một (Bài 6), <span class="ng" data-c="𢚸"></span> lòng, <span class="ng" data-c="𧷺"></span> tròn (Bài 5), <span class="ng" data-c="𡨸"></span> chữ (Bài 2), <span class="ng" data-c="𡥵"></span> con (Bài 8).</p>
    <p>Các từ Hán Việt như 功 công, 泰山 Thái Sơn, 義 nghĩa, 敬 kính, 孝 hiếu, 道 đạo được viết đúng chữ Hán. Thử đọc to cả bài trước khi xem phần phiên âm.</p>'''}],
 'chars': [
  {'c': '如', 'r': 'như', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['如', 'như', 'giống như (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Như: giống như, so sánh (<em>ngựa xe như nước</em>).', 'tip': '女 (nữ) + 口 (khẩu): chỉ 6 nét.'},
  {'c': '源', 'r': 'nguồn', 'kind': 'Mượn chữ Hán', 'parts': [['源', 'nguyên', 'nguồn nước (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc nguyên → nguồn',
   'mean': 'Nguồn: nơi nước bắt đầu chảy ra; cũng là gốc gác (<em>uống nước nhớ nguồn</em>).',
   'tip': 'Ba chấm thuỷ + 原 (nguyên, gốc): gốc của dòng nước.', 'kieu': False},
  {'c': '沚', 'r': 'chảy', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['止', 'chỉ', 'âm đầu ch', 'a']],
   'mean': 'Chảy: nước di chuyển.', 'tip': 'Nước (氵) + 止 (chỉ): chỉ → chảy.', 'kieu': False},
  {'c': '𦋦', 'r': 'ra', 'parts': [['羅', 'la', 'l → r, vần -a', 'a'], ['出', 'xuất', 'ra', 'y']],
   'about': 'Phần âm là 羅 (la), chính chữ “là”; phần nghĩa là 出 (xuất, đi ra). Sách cổ thường viết phần 羅 ở dạng tắt như trong chữ 𱺵.',
   'mean': 'Ra: từ trong đi ra ngoài (<em>chảy ra, sợ lần khân quá ra sàm sỡ</em>).',
   'tip': '出 (xuất) là ra; 羅 (la) đọc thành ra.'},
  {'c': '𥚤', 'r': 'thờ', 'parts': [['礼', 'lễ', 'cúng lễ', 'y'], ['余', 'dư', 'gợi vần -ư/-ơ', 'a']],
   'about': 'Nét móc của 礼 kéo dài ôm chữ 余 từ phía dưới, giống cách viết 𠀧 (ba) ở Bài 6.',
   'mean': 'Thờ: kính thờ, phụng dưỡng (<em>thờ cha kính mẹ</em>).',
   'tip': '礼 (lễ) ôm 余: lễ để thờ.', 'kieu': False},
  {'c': '㵋', 'r': 'mới', 'kind': 'Mượn âm', 'parts': [['㵋', '', 'chữ Hán ít dùng, phần âm 買 (mãi)', 'w']], 'nomnote': 'đọc theo phần âm 買 → mới',
   'about': 'Theo bảng chữ Nôm chuẩn, đây là chữ “mới” hay dùng nhất. Phần âm 買 (mãi) gợi âm đầu “m”.',
   'mean': 'Mới: vừa có, chưa cũ; cũng là “mới” trong <em>có làm mới có ăn</em>.',
   'tip': 'Ba chấm thuỷ + 買 (mãi): mãi → mới.', 'kieu': False},
 ],
 'order': {'chars': '功吒如𡶀泰山', 'qn': 'Công cha như núi Thái Sơn'},
},
# ------------------------------------------------------------------ 22
{
 'n': 22, 'slug': 'tuc-ngu', 'part': P5, 'hero': '𣘃',
 'title': 'Tục ngữ',
 'blurb': 'Lao động và đạo lý',
 'lead': 'Bốn câu tục ngữ quen thuộc. Mỗi câu đều có chữ đã học; sáu chữ mới là quả, kẻ, trồng, mài, sắt, kim.',
 'text': {'label': 'Bốn câu tục ngữ', 'rows': [
     ['㕵渃𢖵源', 'Uống nước nhớ nguồn'],
     ['咹果𢖵仉𣑺𣘃', 'Ăn quả nhớ kẻ trồng cây'],
     ['𠬠𣘃爫庄𢧚𡽫', 'Một cây làm chẳng nên non'],
     ['固功磨𨫊固𣈜𢧚金', 'Có công mài sắt có ngày nên kim']],
     'mean': 'Biết ơn người đi trước; đoàn kết mới làm nên việc lớn; kiên trì thì việc khó mấy cũng thành.', 'source': SELF},
 'chars': [
  {'c': '果', 'r': 'quả', 'kind': 'Mượn chữ Hán', 'parts': [['果', 'quả', 'trái cây (Hán Việt)', 'w']], 'nomnote': 'giữ cả âm và nghĩa',
   'mean': 'Quả, trái cây.', 'tip': 'Quả (田) treo trên cây (木).', 'kieu': False},
  {'c': '仉', 'r': 'kẻ', 'parts': [['亻', 'nhân', 'người', 'y'], ['几', 'kỷ', 'âm đầu k', 'a']],
   'mean': 'Kẻ: người (<em>kẻ trồng cây, tay kẻ nặn</em>).', 'tip': 'Người (亻) + 几 (kỷ): kỷ → kẻ.', 'kieu': False},
  {'c': '𣑺', 'r': 'trồng', 'parts': [['木', 'mộc', 'cây', 'y'], ['虫', 'trùng', 'vần -ung gần -ông', 'a']],
   'mean': 'Trồng cây.', 'tip': 'Cây (木) + 虫 (trùng): trùng → trồng.', 'kieu': False},
  {'c': '磨', 'r': 'mài', 'kind': 'Mượn chữ Hán', 'parts': [['磨', 'ma', 'mài, cọ xát (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc ma → mài',
   'mean': 'Mài: cọ xát cho sắc, cho mòn.', 'tip': '麻 (ma) trên 石 (đá): mài trên đá.', 'kieu': False},
  {'c': '𨫊', 'r': 'sắt', 'parts': [['金', 'kim', 'kim loại', 'y'], ['栗', 'lật', 'vần -ât gần -ăt', 'a']],
   'mean': 'Sắt.', 'tip': 'Kim loại (金) + 栗 (lật): lật → sắt.', 'kieu': False},
  {'c': '金', 'r': 'kim', 'kind': 'Mượn nguyên chữ Hán', 'parts': [['金', 'kim', 'kim loại, vàng (Hán Việt)', 'w']], 'nomnote': 'đọc kim → cái kim',
   'about': 'Chữ Hán 金 nghĩa là kim loại. Trong câu tục ngữ, “kim” là cái kim khâu, ra đời từ thanh sắt mài mãi. Chữ này cũng là họ Kim của chàng Kim Trọng.',
   'mean': 'Kim: cái kim; cũng là kim loại, vàng.', 'tip': 'Chữ 金 cũng là bộ Kim (Bài 3).'},
 ],
 'order': {'chars': '㕵渃𢖵源', 'qn': 'Uống nước nhớ nguồn'},
},
# ------------------------------------------------------------------ 23
{
 'n': 23, 'slug': 'ho-xuan-huong-banh-troi-nuoc', 'part': P5, 'hero': '𩛄',
 'title': 'Hồ Xuân Hương: Bánh trôi nước',
 'blurb': 'Thơ Nôm Đường luật',
 'lead': 'Bài thơ tứ tuyệt nổi tiếng nhất của “Bà chúa thơ Nôm”. Mượn hình chiếc bánh trôi, Hồ Xuân Hương nói về thân phận người phụ nữ và tấm lòng son sắt.',
 'text': {'label': 'Bánh trôi nước', 'rows': [[r[0], r[1].rstrip(',.')] for r in T['hxh']],
          'mean': 'Thân em trắng, phận em tròn; trôi nổi chìm nổi bao phen. Dù bị nặn rắn hay nát, em vẫn giữ tấm lòng son.',
          'source': VNPF('Văn bản Nôm', 'https://nomfoundation.org/nom-project/Ho-Xuan-Huong/Ho-Xuan-Huong-of-poems')},
 'sections': [{'small': 'Đọc trước', 'h2': 'Bài thơ có gì?', 'html': '''
    <p>Thơ tứ tuyệt, bốn câu bảy chữ. Bản chữ Nôm ở đây viết câu đầu là “Thân em <strong>thì</strong> trắng, phận em tròn”; nhiều sách quốc ngữ chép “Thân em <strong>vừa</strong> trắng <strong>lại vừa</strong> tròn”.</p>
    <p>Chữ đã quen: <span class="ng" data-c="㛪"></span> em, <span class="ng" data-c="𤽸"></span> trắng, <span class="ng" data-c="𧷺"></span> tròn, <span class="ng" data-c="𠀧"></span> ba, <span class="ng" data-c="渃"></span><span class="ng" data-c="𡽫"></span> nước non, <span class="ng" data-c="𢬣"></span> tay, <span class="ng" data-c="𦓡"></span> mà, <span class="ng" data-c="𢚸"></span> lòng. Riêng “bảy” ở đây viết <span class="ng" data-c="𠤩"></span>, khác chữ <span class="ng" data-c="𬙞"></span> ở Bài 6.</p>'''}],
 'chars': [
  {'c': '浽', 'r': 'nổi', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['妥', 'thoả', 'gợi âm', 'a']],
   'mean': 'Nổi: lên trên mặt nước (<em>bảy nổi ba chìm</em>).', 'tip': 'Có ba chấm thuỷ: nổi trên nước.'},
  {'c': '沉', 'r': 'chìm', 'kind': 'Mượn chữ Hán', 'parts': [['沉', 'trầm', 'chìm (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc trầm → chìm',
   'mean': 'Chìm: chìm xuống dưới nước. “Bảy nổi ba chìm” là cuộc đời lênh đênh, lúc lên lúc xuống.',
   'tip': 'Trầm (沉) và chìm là một từ: tr → ch, -âm → -im.'},
  {'c': '硍', 'r': 'rắn', 'parts': [['石', 'thạch', 'đá, cứng', 'y'], ['艮', 'cấn', 'vần -ân gần -ăn', 'a']],
   'mean': 'Rắn: cứng (<em>rắn nát mặc dầu</em>: cứng hay nhão cũng mặc).', 'tip': 'Cứng như đá (石).'},
  {'c': '揑', 'r': 'nặn', 'parts': [['扌', 'thủ', 'tay', 'y'], ['𬛸', 'niết', 'âm đầu n', 'a']],
   'mean': 'Nặn: dùng tay vo, bóp thành hình (<em>tay kẻ nặn</em>).', 'tip': 'Việc của tay (扌).'},
  {'c': '𡨹', 'r': 'giữ', 'parts': [['守', 'thủ', 'giữ gìn', 'y'], ['宁', 'trữ', 'vần -ư', 'a']],
   'mean': 'Giữ: gìn giữ, không để mất (<em>vẫn giữ tấm lòng son</em>).', 'tip': '守 (thủ) là giữ, 宁 (trữ) gợi âm.'},
  {'c': '𣘈', 'r': 'son', 'parts': [['朱', 'chu', 'màu đỏ son', 'y'], ['侖', 'luân', 'vần -uân gần -on', 'a']],
   'about': 'Chữ 朱 (chu) ở Bài 17 được mượn âm làm “cho”; ở đây nó trở lại nghĩa gốc là màu đỏ son.',
   'mean': 'Son: màu đỏ thắm. “Lòng son” là tấm lòng thuỷ chung, không đổi.', 'tip': '朱 (đỏ son) + 侖 (luân): luân → son.'},
 ],
},
# ------------------------------------------------------------------ 24
{
 'n': 24, 'slug': 'luc-van-tien', 'part': P5, 'hero': '畑',
 'title': 'Nguyễn Đình Chiểu: Lục Vân Tiên',
 'blurb': 'Mười câu mở đầu, thơ lục bát Nam Bộ',
 'lead': 'Truyện thơ Nôm nổi tiếng nhất Nam Bộ, do cụ Đồ Chiểu sáng tác giữa thế kỷ 19. Mười câu mở đầu nêu ý chính của truyện: trai thì trung hiếu, gái thì tiết hạnh.',
 'text': {'label': 'Lục Vân Tiên, câu 1–10', 'rows': [[r[0], r[1]] for r in T['lvt']],
          'mean': 'Trước đèn đọc truyện xưa, ngẫm cười chuyện tình đời éo le. Người nghe hãy lấy việc trước làm gương: trai giữ trung hiếu, gái giữ tiết hạnh. Ở quận Đông Thành có nhà sinh được Lục Vân Tiên, mười sáu tuổi đã chuyên học hành.',
          'source': VNPF('Văn bản Nôm', 'https://nomfoundation.org/nom-project/Luc-Van-Tien')},
 'sections': [{'small': 'Đọc trước', 'h2': 'Vài điều cần biết', 'html': NOTE_LA + '''
    <p>Chữ <span class="ng" data-c="匕"></span> ở câu 3 là <strong>dấu lặp</strong>: viết sau một chữ để đọc chữ ấy hai lần. “埃匕” đọc là “ai ai”, “𠳺匕” đọc là “lẳng lặng”.</p>
    <p>“Tuổi vừa hai tám” là mười sáu tuổi (hai lần tám). Chữ đã quen: <span class="ng" data-c="𦖑"></span> nghe, <span class="ng" data-c="𤳆"></span> trai, <span class="ng" data-c="𡛔"></span> gái, <span class="ng" data-c="𠊛"></span> người, <span class="ng" data-c="𠄩"></span> hai.</p>'''}],
 'chars': [
  {'c': '畧', 'r': 'trước', 'kind': 'Mượn âm', 'parts': [['畧', 'lược', 'chữ Hán: sơ lược, mưu lược', 'w']], 'nomnote': 'đọc lược → trước (l → tr)',
   'mean': 'Trước: phía trước, lúc trước (<em>trước đèn</em>).', 'tip': 'Lược → trước: lại là quy luật l → tr.'},
  {'c': '畑', 'r': 'đèn', 'parts': [['火', 'hoả', 'lửa', 'y'], ['田', 'điền', 'âm đầu đ, vần -iên gần -en', 'a']],
   'mean': 'Đèn (<em>cảo thơm lần giở trước đèn</em>).', 'tip': 'Có lửa (火) mới có đèn.'},
  {'c': '䀡', 'r': 'xem', 'parts': [['目', 'mục', 'mắt', 'y'], ['占', 'chiêm', 'vần -iêm gần -em', 'a']],
   'mean': 'Xem: nhìn, đọc (<em>xem chuyện</em>).', 'tip': 'Mắt (目) để xem.'},
  {'c': '𡄎', 'r': 'ngẫm', 'parts': [['口', 'khẩu', 'dấu báo âm Nôm', 'w'], ['錦', 'cẩm', 'vần -âm, đổi thanh', 'a']],
   'mean': 'Ngẫm: suy ngẫm, nghĩ kỹ.', 'tip': '錦 (cẩm, gấm) gợi âm.', 'kieu': False},
  {'c': '𠳺', 'r': 'lẳng', 'parts': [['口', 'khẩu', 'dấu báo âm Nôm', 'w'], ['吝', 'lận', 'âm đầu l', 'a']],
   'mean': '“Lẳng lặng”: im lặng, không nói gì.', 'tip': '吝 (lận) gợi âm đầu l.', 'kieu': False},
  {'c': '噒', 'r': 'răn', 'parts': [['口', 'khẩu', 'lời nói', 'y'], ['鄰', 'lân', 'l → r, vần -ân gần -ăn', 'a']],
   'mean': 'Răn: khuyên bảo, cảnh tỉnh (<em>dữ răn việc trước</em>).', 'tip': 'Lời (口) răn dạy; 鄰 (lân) gợi âm.', 'kieu': False},
 ],
},
# ------------------------------------------------------------------ 25
{
 'n': 25, 'slug': 'chinh-phu-ngam', 'part': P5, 'hero': '𡗶',
 'title': 'Chinh phụ ngâm',
 'blurb': 'Đoạn mở đầu, thể song thất lục bát',
 'lead': 'Khúc ngâm của người vợ có chồng ra trận, nguyên tác chữ Hán của Đặng Trần Côn, được dịch ra chữ Nôm theo thể song thất lục bát (bản dịch thường cho là của Đoàn Thị Điểm).',
 'text': {'label': 'Chinh phụ ngâm, câu 1–6', 'rows': [[r[0], r[1].rstrip(',.?')] for r in T['cpn'][:6]],
          'mean': 'Trời đất nổi gió bụi, người má hồng gặp lắm gian truân. Trời xanh thăm thẳm, ai gây nên cảnh này? Tiếng trống ở thành Trường An làm rung bóng trăng, khói lửa báo động ở Cam Tuyền mờ cả mây.',
          'source': VNPF('Văn bản Nôm', 'https://nomfoundation.org/nom-project/Chinh-Phu-Ngam-Khuc')},
 'sections': [{'small': 'Đọc trước', 'h2': 'Thể song thất lục bát', 'html': '''
    <p>Mỗi khổ bốn câu: hai câu bảy chữ (song thất), một câu sáu và một câu tám (lục bát). Bốn câu đầu ở trên là trọn một khổ: 7 – 7 – 6 – 8.</p>
    <p>Chữ đã quen: <span class="ng" data-c="𡗶"></span> trời, <span class="ng" data-c="坦"></span> đất, <span class="ng" data-c="𦟐"></span> má, <span class="ng" data-c="撑"></span> xanh, <span class="ng" data-c="埃"></span> ai, <span class="ng" data-c="朱"></span> cho, <span class="ng" data-c="𩄲"></span> mây. Chữ “gió” ở đây lại viết một kiểu nữa: <span class="ng" data-c="𫗄"></span>.</p>'''}],
 'chars': [
  {'c': '𨤧', 'r': 'nhẽ', 'parts': [['里', 'lí', 'gợi âm', 'a'], ['尔', 'nhĩ', 'âm đầu nh', 'a']],
   'about': 'Một chữ <strong>âm + âm</strong>: cả hai phần đều gợi âm. 里 (lí) gợi vần, 尔 (nhĩ) gợi âm đầu “nh”, ghép lại thành “nhẽ” (lẽ).',
   'mean': 'Nhẽ: lẽ, lẽ nào (<em>nhẽ trời đất thường khi gió bụi</em>: lẽ thường trời đất có lúc nổi gió bụi).', 'tip': 'Hai phần âm: lí + nhĩ → nhẽ.', 'kieu': False},
  {'c': '𡏧', 'r': 'bụi', 'parts': [['土', 'thổ', 'đất', 'y'], ['倍', 'bội', 'đổi vần -ôi → -ui', 'a']],
   'mean': 'Bụi: bụi đất. “Gió bụi” là cảnh loạn lạc, chiến tranh.', 'tip': 'Đất (土) bay lên thành bụi.'},
  {'c': '𠽉', 'r': 'thăm', 'parts': [['口', 'khẩu', 'dấu báo âm Nôm', 'w'], ['深', 'thâm', 'sâu; vần -âm gần -ăm', 'a']],
   'about': '深 (thâm) vừa gợi âm vừa có nghĩa “sâu”, rất hợp với từ “thăm thẳm”.',
   'mean': '“Thăm thẳm”: sâu xa, cao vời vợi.', 'tip': 'Thâm (sâu) → thăm thẳm.', 'kieu': False},
  {'c': '餒', 'r': 'nỗi', 'kind': 'Mượn âm', 'parts': [['餒', 'nỗi', 'chữ Hán: đói', 'w']], 'nomnote': 'giữ âm, bỏ nghĩa → nỗi (nỗi niềm)',
   'mean': 'Nỗi: điều, sự việc (thường là buồn): <em>nhiều nỗi truân chuyên, nỗi này</em>.', 'tip': 'Đói (餒) là một nỗi khổ.', 'kieu': False},
  {'c': '𩃳', 'r': 'bóng', 'parts': [['雨', 'vũ', 'chuyện trời', 'y'], ['奉', 'phụng', 'vần -ung gần -ong', 'a']],
   'mean': 'Bóng: hình in xuống, ánh (<em>bóng nguyệt</em>: bóng trăng).', 'tip': '奉 (phụng) gợi âm “bóng”.', 'kieu': False},
  {'c': '𢧚', 'r': 'nên', 'parts': [['年', 'niên', 'vần -iên gần -ên', 'a'], ['成', 'thành', 'nên, thành', 'y']],
   'mean': 'Nên: thành ra, làm thành (<em>cho nên, một cây làm chẳng nên non</em>).', 'tip': '成 (thành) là nên; 年 (niên) gợi âm.'},
 ],
},
# ------------------------------------------------------------------ 26
{
 'n': 26, 'slug': 'chi-em-thuy-kieu', 'part': P6, 'hero': '妸',
 'title': 'Chị em Thuý Kiều',
 'blurb': 'Chân dung Thuý Vân, Thuý Kiều',
 'lead': 'Mười câu tả hai chị em Thuý Kiều và Thuý Vân (câu 15–24). Đoạn thơ quen thuộc trong sách giáo khoa, giờ đọc bằng chữ Nôm.',
 'text': {'label': 'Truyện Kiều, câu 15–24', 'numbers': True, 'rows': kieu_rows('k26'),
          'mean': 'Hai cô con gái đầu lòng đẹp như tiên: Thuý Kiều là chị, Thuý Vân là em. Mỗi người một vẻ, đều hoàn hảo. Vân đoan trang phúc hậu, đẹp đến mây tuyết phải nhường; Kiều còn sắc sảo hơn, tài sắc đều vượt trội.',
          'source': K()},
 'sections': [{'small': 'Đọc trước', 'h2': 'Ghi chú văn bản', 'html': NOTE_LA + '''
    <div class="note"><strong>Hai chữ thay thế:</strong> ở câu 19 và 20, bản 1871 dùng hai ký tự riêng của bộ phông VNPF, chưa có trong Unicode. Trang này thay “xem” bằng <span class="ng" data-c="䀡"></span> (theo bản 1902) và “nét” bằng <span class="ng" data-c="湿"></span> (theo bản 1872).</div>
    <p>Nhiều chữ Hán Việt: 素娥 tố nga (người đẹp như Hằng Nga), 骨格 cốt cách, 精神 tinh thần, 莊重 trang trọng, 端莊 đoan trang, 才色 tài sắc.</p>'''}],
 'chars': [
  {'c': '妸', 'r': 'ả', 'parts': [['女', 'nữ', 'phụ nữ', 'y'], ['可', 'khả', 'vần -a', 'a']],
   'mean': 'Ả: cô gái (<em>hai ả tố nga</em>: hai cô gái đẹp).', 'tip': 'Người con gái (女) + 可 (khả): khả → ả.'},
  {'c': '𨤔', 'r': 'vẻ', 'parts': [['尾', 'vĩ', 'âm đầu v', 'a'], ['采', 'thái', 'vẻ, màu sắc', 'y']],
   'about': 'Nét móc của 尾 kéo dài ôm chữ 采 (thái, sắc màu, vẻ đẹp).',
   'mean': 'Vẻ: dáng vẻ, nét đẹp (<em>một người một vẻ</em>).', 'tip': '尾 (vĩ) ôm 采 (vẻ đẹp).'},
  {'c': '院', 'r': 'vẹn', 'kind': 'Mượn âm', 'parts': [['院', 'viện', 'chữ Hán: viện, sân có tường', 'w']], 'nomnote': 'đọc chệch viện → vẹn',
   'mean': 'Vẹn: trọn vẹn, đầy đủ (<em>mười phân vẹn mười</em>).', 'tip': 'Viện → vẹn.'},
  {'c': '囷', 'r': 'khuôn', 'kind': 'Mượn âm', 'parts': [['囷', 'khuân', 'chữ Hán: vựa thóc tròn', 'w']], 'nomnote': 'đọc chệch khuân → khuôn',
   'mean': 'Khuôn: khuôn mặt (<em>khuôn trăng đầy đặn</em>: mặt tròn như trăng rằm).', 'tip': 'Khung 囗 bao 禾 (lúa): vựa thóc tròn như khuôn trăng.'},
  {'c': '輸', 'r': 'thua', 'kind': 'Mượn chữ Hán', 'parts': [['輸', 'thâu', 'chữ Hán: chở, thua', 'w']], 'nomnote': 'giữ nghĩa, đọc thâu → thua',
   'mean': 'Thua: kém hơn (<em>mây thua nước tóc</em>).', 'tip': 'Thâu → thua.'},
  {'c': '讓', 'r': 'nhường', 'kind': 'Mượn chữ Hán', 'parts': [['讓', 'nhượng', 'chữ Hán: nhường', 'w']], 'nomnote': 'giữ nghĩa, đọc nhượng → nhường',
   'mean': 'Nhường: chịu kém, để cho người khác hơn (<em>tuyết nhường màu da</em>).', 'tip': 'Nhượng bộ là nhường.'},
 ],
},
# ------------------------------------------------------------------ 27
{
 'n': 27, 'slug': 'canh-ngay-xuan', 'part': P6, 'hero': '春',
 'title': 'Cảnh ngày xuân',
 'blurb': 'Cỏ non xanh tận chân trời',
 'lead': 'Mười hai câu tả cảnh mùa xuân và lễ hội Thanh minh (câu 39–50), với câu thơ nổi tiếng “Cỏ non xanh tận chân trời, Cành lê trắng điểm một vài bông hoa”.',
 'text': {'label': 'Truyện Kiều, câu 39–50', 'numbers': True, 'rows': kieu_rows('k27'),
          'mean': 'Ngày xuân trôi nhanh như con én đưa thoi. Cỏ non xanh tới chân trời, cành lê điểm hoa trắng. Tiết Thanh minh tháng ba, người người nô nức đi tảo mộ, đạp thanh; ngựa xe như nước, áo quần như nêm.',
          'source': K()},
 'sections': [{'small': 'Đọc trước', 'h2': 'Ghi chú văn bản', 'html': NOTE_LA + '''
    <p>Chữ đã quen: <span class="ng" data-c="𡥵"></span> con, <span class="ng" data-c="𠃩"></span> chín, <span class="ng" data-c="𦒹"></span> sáu, <span class="ng" data-c="𨑮"></span> mười, <span class="ng" data-c="𦹵"></span> cỏ, <span class="ng" data-c="𡽫"></span> non, <span class="ng" data-c="撑"></span> xanh, <span class="ng" data-c="蹎"></span> chân, <span class="ng" data-c="𡗶"></span> trời, <span class="ng" data-c="𤽸"></span> trắng, <span class="ng" data-c="𥪞"></span> trong, <span class="ng" data-c="𣎃"></span> tháng, <span class="ng" data-c="𠀧"></span> ba, <span class="ng" data-c="姉"></span><span class="ng" data-c="㛪"></span> chị em, <span class="ng" data-c="如"></span> như, <span class="ng" data-c="渃"></span> nước.</p>'''}],
 'chars': [
  {'c': '迻', 'r': 'đưa', 'parts': [['辶', 'sước', 'đi', 'y'], ['多', 'đa', 'âm đầu đ', 'a']],
   'mean': 'Đưa: đưa đi, chuyển qua lại (<em>con én đưa thoi</em>).', 'tip': 'Bộ 辶 (đi) + 多 (đa): đa → đưa.'},
  {'c': '梭', 'r': 'thoi', 'kind': 'Mượn chữ Hán', 'parts': [['梭', 'thoa', 'cái thoi dệt vải (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc thoa → thoi',
   'about': 'Câu 50 lại dùng chữ này cho “thoi vàng” (vàng mã hình con thoi).',
   'mean': 'Thoi: con thoi dệt vải, đưa qua đưa lại rất nhanh; “đưa thoi” là thời gian trôi nhanh.', 'tip': 'Bộ Mộc (木): con thoi làm bằng gỗ.'},
  {'c': '𨔿', 'r': 'chục', 'parts': [['逐', 'trục', 'tr → ch', 'a'], ['十', 'thập', 'mười', 'y']],
   'about': '逐 (trục) gồm bộ 辶 bao lấy 豕. Chữ 十 (mười) được thêm vào bên trong.',
   'mean': 'Chục: mười (<em>chín chục</em> = chín mươi ngày của mùa xuân).', 'tip': '十 (mười) là chục; 逐 (trục) gợi âm.', 'kieu': False},
  {'c': '𨔈', 'r': 'chơi', 'parts': [['辶', 'sước', 'đi', 'y'], ['制', 'chế', 'âm đầu ch', 'a']],
   'mean': 'Chơi: đi chơi, vui chơi (<em>bộ hành chơi xuân</em>).', 'tip': 'Đi (辶) chơi; 制 (chế) gợi âm.'},
  {'c': '𢹣', 'r': 'kéo', 'parts': [['扌', 'thủ', 'tay', 'y'], ['矯', 'kiểu', 'vần -iêu gần -eo', 'a']],
   'mean': 'Kéo: lôi đi; “kéo lên” là kéo nhau lên (<em>ngổn ngang gò đống kéo lên</em>).', 'tip': 'Dùng tay (扌) kéo.'},
  {'c': '𨖲', 'r': 'lên', 'parts': [['升', 'thăng', 'lên cao', 'y'], ['連', 'liên', 'âm đầu l, vần -iên gần -ên', 'a']],
   'mean': 'Lên: đi lên, ở trên (<em>ngồi lên cho chị lạy</em>).', 'tip': '升 (thăng) là lên; 連 (liên) gợi âm.'},
 ],
},
# ------------------------------------------------------------------ 28
{
 'n': 28, 'slug': 'kieu-o-lau-ngung-bich', 'part': P6, 'hero': '𢞂',
 'title': 'Kiều ở lầu Ngưng Bích',
 'blurb': 'Tám câu “buồn trông”',
 'lead': 'Kiều bị giam lỏng ở lầu Ngưng Bích, nhìn ra bốn bề mênh mông. Đoạn trích gồm tám câu đầu (1033–1040) và tám câu “buồn trông” nổi tiếng (1047–1054).',
 'text': {'label': 'Truyện Kiều, câu 1033–1040 và 1047–1054', 'numbers': True, 'rows': kieu_rows('k28'),
          'mean': 'Lầu Ngưng Bích khoá kín tuổi xuân, chỉ có non xa trăng gần làm bạn. Bốn bề bát ngát cát vàng bụi hồng. Tám câu “buồn trông” vẽ lên cửa bể, cánh buồm, hoa trôi, nội cỏ, gió cuốn, tiếng sóng: mỗi cảnh một nỗi buồn của Kiều.',
          'source': K()},
 'sections': [{'small': 'Đọc trước', 'h2': 'Ghi chú văn bản', 'html': NOTE_LA + '''
    <div class="note"><strong>Chữ thay thế:</strong> ở câu 1052 và 1053, chữ “mặt” trong bản 1871 là ký tự riêng của phông VNPF. Trang này dùng chữ “mặt” chuẩn <span class="ng" data-c="𩈘"></span> (Bài 9).</div>
    <p>Chữ “buồn trông” <span class="ng" data-c="𢞂"></span><span class="ng" data-c="𬂙"></span> lặp lại bốn lần, mở đầu bốn cặp câu cuối. Đó là điệp ngữ nổi tiếng nhất Truyện Kiều.</p>'''}],
 'chars': [
  {'c': '𢞂', 'r': 'buồn', 'parts': [['忄', 'tâm', 'lòng, tình cảm', 'y'], ['盆', 'bồn', 'đổi vần -ôn → -uôn', 'a']],
   'mean': 'Buồn.', 'tip': 'Chuyện trong lòng (忄); 盆 (bồn) gợi âm.'},
  {'c': '𬂙', 'r': 'trông', 'parts': [['竜', 'long', 'l → tr, vần -ong gần -ông', 'a'], ['望', 'vọng', 'trông, nhìn xa', 'y']],
   'about': 'Phần âm 竜 (long) lại xuất hiện, như trong <span class="ng" data-c="𥪞"></span> trong và 滝 sông. Ở câu 4, bản 1871 viết “trông” bằng một chữ gần giống: <span class="ng" data-c="𬖉"></span> (dùng 篭 thay 竜).',
   'mean': 'Trông: nhìn ra xa; cũng là trông đợi (<em>buồn trông cửa bể</em>).', 'tip': '望 (vọng) là trông ngóng.'},
  {'c': '帆', 'r': 'buồm', 'kind': 'Mượn chữ Hán', 'parts': [['帆', 'phàm', 'cánh buồm (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc phàm → buồm',
   'mean': 'Buồm: cánh buồm (<em>thuyền ai thấp thoáng cánh buồm xa xa</em>).', 'tip': 'Bộ 巾 (tấm vải): buồm làm bằng vải.'},
  {'c': '𦑃', 'r': 'cánh', 'parts': [['更', 'canh', 'đổi thanh: canh → cánh', 'a'], ['羽', 'vũ', 'lông chim, cánh', 'y']],
   'mean': 'Cánh: cánh chim, cánh buồm.', 'tip': '羽 (vũ) là lông cánh; 更 (canh) gợi âm.'},
  {'c': '𦰟', 'r': 'ngọn', 'parts': [['艹', 'thảo', 'cỏ cây', 'y'], ['阮', 'nguyễn', 'âm đầu ng', 'a']],
   'mean': 'Ngọn: phần trên cùng (<em>ngọn đèn, ngọn nước</em>).', 'tip': 'Ngọn cỏ (艹); 阮 (Nguyễn) gợi âm.'},
  {'c': '㳥', 'r': 'sóng', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['弄', 'lộng', 'vần -ông gần -óng', 'a']],
   'mean': 'Sóng (<em>tiếng sóng kêu quanh ghế ngồi</em>; <em>sóng gió</em>: gian nan).', 'tip': 'Nước (氵) nổi sóng; 弄 (lộng) gợi âm.'},
 ],
},
# ------------------------------------------------------------------ 29
{
 'n': 29, 'slug': 'the-nguyen-va-trao-duyen', 'part': P6, 'hero': '誓',
 'title': 'Thề nguyền và trao duyên',
 'blurb': 'Kim – Kiều thề nguyền; Kiều nhờ Vân',
 'lead': 'Hai đoạn: đêm Kim Trọng và Thuý Kiều thề nguyền dưới trăng (câu 447–452), và lúc Kiều nhờ em gái Thuý Vân thay mình kết duyên với Kim Trọng (câu 723–730).',
 'text': {'label': 'Truyện Kiều, câu 447–452 và 723–730', 'numbers': True, 'rows': kieu_rows('k29a') + kieu_rows('k29b'),
          'mean': 'Dưới vầng trăng, hai người thảo tờ thề, cắt tóc làm tin, hẹn trăm năm. Về sau gia đình gặp nạn, Kiều phải bán mình chuộc cha; nàng lạy em, xin em thay mình nối duyên với chàng Kim.',
          'source': K()},
 'sections': [{'small': 'Đọc trước', 'h2': 'Hai đoạn, hai tâm trạng', 'html': '''
    <p>Sáu câu đầu là đêm hẹn ước: <span class="ng" data-c="暈"></span><span class="ng" data-c="𦝄"></span> vầng trăng, <span class="ng" data-c="𠄩"></span><span class="ng" data-c="𠰘"></span> hai miệng, <span class="ng" data-c="𤾓"></span><span class="ng" data-c="𢆥"></span> trăm năm. Tám câu sau là lời Kiều trao duyên cho em, mở đầu bằng “Cậy em, em có chịu lời”.</p>
    <p>Chú ý chữ <span class="ng" data-c="𫳘"></span> (chữ, câu 452): một dạng khác của <span class="ng" data-c="𡨸"></span>, viết 字 bên trái, 宁 bên phải.</p>'''}],
 'chars': [
  {'c': '誓', 'r': 'thề', 'kind': 'Mượn chữ Hán', 'parts': [['誓', 'thệ', 'lời thề (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc thệ → thề',
   'mean': 'Thề: hứa chắc chắn (<em>tiên thề, chén thề</em>).', 'tip': '折 trên 言 (lời): lời thề.'},
  {'c': '暈', 'r': 'vầng', 'kind': 'Mượn âm', 'parts': [['暈', 'vựng', 'chữ Hán: quầng sáng quanh mặt trời, mặt trăng', 'w']], 'nomnote': 'đọc vựng → vầng',
   'about': 'Nghĩa gốc của 暈 (quầng sáng) lại rất gần với “vầng trăng”: vừa gần âm vừa gần nghĩa.',
   'mean': 'Vầng: (vầng trăng, vầng dương) khối tròn sáng.', 'tip': 'Mặt trời (日) trên, 軍 dưới: quầng sáng.'},
  {'c': '𢺺', 'r': 'chia', 'parts': [['支', 'chi', 'âm đầu ch', 'a'], ['分', 'phân', 'chia', 'y']],
   'mean': 'Chia: tách ra (<em>dao vàng chia hai</em>; <em>như chia tấm lòng</em>).', 'tip': '分 (phân) là chia; 支 (chi) gợi âm.'},
  {'c': '𢚁', 'r': 'cậy', 'parts': [['忄', 'tâm', 'lòng', 'y'], ['忌', 'kỵ', 'âm đầu k/c', 'a']],
   'mean': 'Cậy: nhờ cậy, tin cậy (<em>cậy em, em có chịu lời</em>).', 'tip': 'Lòng (忄) tin cậy.'},
  {'c': '𠹾', 'r': 'chịu', 'parts': [['受', 'thụ', 'nhận, chịu', 'y'], ['召', 'triệu', 'tr → ch, vần -iêu gần -iu', 'a']],
   'mean': 'Chịu: nhận lấy (<em>chịu lời</em>: nhận lời).', 'tip': '受 (thụ) là nhận; 召 (triệu) gợi âm.'},
  {'c': '絲', 'r': 'tơ', 'kind': 'Mượn chữ Hán', 'parts': [['絲', 'ti', 'sợi tơ (Hán Việt)', 'w']], 'nomnote': 'giữ nghĩa, đọc ti → tơ',
   'mean': 'Tơ: sợi tơ; “tơ thừa” là mối duyên còn dang dở, “tóc tơ” là tình nghĩa vợ chồng.', 'tip': 'Hai bộ 糸 (sợi) đứng cạnh nhau.'},
 ],
},
# ------------------------------------------------------------------ 30
{
 'n': 30, 'slug': 'doc-mot-trang-kieu', 'part': P6, 'hero': '𤾓',
 'title': 'Đọc một trang Kiều bản Nôm',
 'blurb': 'Ôn tập toàn khoá: câu 1–14',
 'lead': 'Bài cuối: đọc trọn trang đầu của Truyện Kiều, từ câu 1 tới câu 14. Phần lớn chữ bạn đã học qua 29 bài. Sáu chữ còn lại được học ở đây.',
 'text': {'label': 'Truyện Kiều, câu 1–14', 'numbers': True, 'rows': kieu_rows('k30'),
          'mean': 'Trăm năm đời người, tài và mệnh hay ghét nhau. Trải qua cuộc bể dâu, những điều trông thấy mà đau lòng. Lật sách cũ trước đèn, kể chuyện năm Gia Tĩnh triều Minh: có nhà viên ngoại họ Vương, gia tư bậc trung, có một con trai út là Vương Quan.',
          'source': K()},
 'sections': [{'small': 'Ôn tập', 'h2': 'Bạn đã đi được bao xa?', 'html': NOTE_LA + '''
    <p>Thử đọc to cả trang mà không nhìn phiên âm. Những chữ đã học trong khoá: <span class="ng" data-c="𤾓𢆥𥪞𡎝𠊛些"></span> (Bài 1), <span class="ng" data-c="𡨸才命窖恄饒"></span> (Bài 2), <span class="ng" data-c="没"></span> một, <span class="ng" data-c="仍"></span> những, <span class="ng" data-c="𧡊"></span> thấy, <span class="ng" data-c="𢚸"></span> lòng, <span class="ng" data-c="之"></span> gì, <span class="ng" data-c="𡗶"></span> trời, <span class="ng" data-c="撑"></span> xanh, <span class="ng" data-c="唄"></span> với, <span class="ng" data-c="𦟐"></span> má, <span class="ng" data-c="畑"></span> đèn, <span class="ng" data-c="固"></span> có, <span class="ng" data-c="浪"></span> rằng, <span class="ng" data-c="𦊚"></span> bốn, <span class="ng" data-c="𠄩"></span> hai, <span class="ng" data-c="鐄"></span> vàng, <span class="ng" data-c="茹"></span> nhà, <span class="ng" data-c="拱"></span> cũng, <span class="ng" data-c="𤳆"></span> trai, <span class="ng" data-c="𡥵"></span> con.</p>
    <p>Chữ 朝 ở câu 9 đọc là “triều” (triều Minh), không phải “chiều” như ở Bài 14: cùng một chữ, tuỳ câu mà đọc.</p>'''}],
 'chars': [
  {'c': '𱱇', 'r': 'trải', 'parts': [['𤴔', '', 'bộ phận viết gọn', 'w'], ['吏', 'lại', 'l → tr, vần -ai', 'a']],
   'mean': 'Trải: đi qua, kinh qua (<em>trải qua một cuộc bể dâu</em>).', 'tip': '吏 (lại) đọc thành “trải”: lại thêm một chữ l → tr.'},
  {'c': '戈', 'r': 'qua', 'kind': 'Mượn âm', 'parts': [['戈', 'qua', 'chữ Hán: cây giáo', 'w']], 'nomnote': 'giữ âm, bỏ nghĩa → qua',
   'mean': 'Qua: đi qua, vượt qua.', 'tip': 'Cây giáo (戈) đâm qua.'},
  {'c': '𣷭', 'r': 'bể', 'parts': [['氵', 'thuỷ', 'nước', 'y'], ['彼', 'bỉ', 'âm đầu b', 'a']],
   'mean': 'Bể: biển. “Bể dâu” (từ “thương hải tang điền”: biển xanh hoá ruộng dâu) chỉ việc đời đổi thay lớn lao.', 'tip': 'Nước (氵) + 彼 (bỉ): bỉ → bể.'},
  {'c': '橷', 'r': 'dâu', 'parts': [['木', 'mộc', 'cây', 'y'], ['兠', 'đâu', 'vần -âu', 'a']],
   'mean': 'Dâu: cây dâu tằm.', 'tip': 'Cây (木) + 兠 (đâu): đâu → dâu.'},
  {'c': '𬖉', 'r': 'trông', 'parts': [['篭', 'lung', 'l → tr', 'a'], ['望', 'vọng', 'trông', 'y']],
   'about': 'Gần giống chữ <span class="ng" data-c="𬂙"></span> ở Bài 28, chỉ khác phần âm có thêm bộ trúc (篭 = 竹 + 竜).',
   'mean': 'Trông: nhìn (<em>những điều trông thấy</em>).', 'tip': 'Lại là 望 (vọng) cho nghĩa “trông”.'},
  {'c': '𤴬', 'r': 'đau', 'parts': [['疒', 'nạch', 'bệnh tật', 'y'], ['刀', 'đao', 'vần -ao gần -au', 'a']],
   'about': 'Bộ 疒 (nạch) chỉ bệnh tật, đau ốm. Bên trong là 刀 (đao, con dao): đau như dao cắt.',
   'mean': 'Đau (<em>đau đớn lòng</em>).', 'tip': 'Bệnh (疒) + dao (刀): đau.'},
 ],
 'order': {'chars': '𱱇戈没局𣷭橷', 'qn': 'Trải qua một cuộc bể dâu'},
},
]
