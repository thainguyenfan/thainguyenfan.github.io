from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 7
{
 'no': 7, 'slug': 'chen-cau-moc-noi', 'bg': '🤝', 'freq': '4 câu / đề',
 'title': 'Chèn câu (1): móc nối hai tay',
 'short': 'Câu chèn phải bắt tay được cả câu trước lẫn câu sau',
 'lead': 'Mỗi đoạn Part 6 có một chỗ trống cần chèn cả câu, tổng cộng 4 câu mỗi đề. Đây là câu khó nhất. Nhưng câu đúng luôn để lại dấu vết: một chữ «this», «also», «the» hay «However» móc vào câu đứng trước nó.',
 'goal': 'tìm “móc nối” trong câu chèn và trong đoạn',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Câu chèn có hai bàn tay', 'b': [
    ('chain', [
      ('s', '«Our store will be closed on Monday, June 2, for **inventory**.»'),
      ('l', 'tay trái: «This» nắm lấy cả việc đóng cửa kiểm kho'),
      ('q', '«**This** allows our staff to count every item in stock.»'),
      ('l', 'tay phải: câu sau tiếp tục được mạch'),
      ('s', '«We will reopen at 9 A.M. on Tuesday.»'),
    ], 'Câu đúng nắm được **cả hai bên**. Câu sai thường chỉ nắm được một bên, hoặc nắm hụt.', 'Hai bàn tay'),
    ('mnemo', 'Tay trái nắm câu trước, tay phải đưa cho câu sau', 'Thử đọc liền ba câu: câu trước → câu chèn → câu sau. Đọc trơn tru, không “gãy” → đúng.'),
  ]},
  {'k': 'Sáu loại “móc”', 'h': 'Những chữ trong câu chèn bám vào câu trước', 'b': [
    ('chips', [
      ('Đại từ', 'r', ['It …', 'They …', 'Their …', 'He / She …', '→ phải có người/vật ở trước']),
      ('this / these / such + N', 'x', ['This change …', 'These items …', 'Such requests …', '→ gói lại ý câu trước']),
      ('Từ nối đầu câu', 'c', ['However, …', 'As a result, …', 'In addition, …', 'For example, …']),
      ('the + N đã nhắc', 'n', ['the event', 'the new system', 'the position', '→ «the» = cái đã biết']),
      ('also / another / other', 'd', ['We also offer …', 'Another option is …', 'Other benefits include …', '→ đã có một cái trước']),
      ('Mốc thời gian / thứ tự', 'v', ['Then …', 'After that …', 'On that day …', 'Until then …']),
    ], 'Thấy móc trong câu chèn: hỏi ngay “**nó bám vào chữ nào** ở câu trước?”. Không tìm thấy chữ đó → câu chèn sai, dù nghe hay đến mấy.'),
  ]},
  {'k': 'Làm mẫu', 'h': 'Một câu chèn câu từ đầu đến cuối', 'b': [
    ('ex', '«Hartley Gym is adding new equipment. ___ Members can try it starting next week.»', [
      'The new machines include rowing machines and treadmills.',
      'Our membership fees have not changed in five years.',
      'Hartley Gym was founded by two former athletes.',
      'Please return your locker key at the front desk.'], 0, [
      'Câu trước: «adding **new equipment**» → chủ đề là thiết bị mới.',
      'Câu sau: «Members can try **it**» → «it» cần một danh từ chỉ thiết bị ngay trước.',
      '(A) «**The new machines**» bám vào «new equipment», và câu sau nối tiếp được.',
      '(B), (C), (D) đều nói chuyện khác: tay phải không đưa được cho «try it».']),
    ('note', 'Câu chèn **có lặp lại từ khoá** của đoạn chưa chắc đúng. Đề rất hay cài một câu dùng đúng từ «gym», «members», «equipment» nhưng nói sai sự thật. Xem Dạng 8.'),
  ]},
 ],
 'tasks': [
  spot('Săn “móc” trong câu chèn', [
      S('*These* *changes* will take effect on July 1.', '«These changes» → câu trước phải nêu ra những thay đổi.'),
      S('*However,* *the* *café* will remain open.', '«However» → câu trước nói chuyện ngược lại (đóng cửa); «the café» đã được nhắc.'),
      S('We *also* offer free delivery on orders over $50.', '«also» → trước đó đã nêu một dịch vụ khác.'),
      S('*On* *that* *day,* the director will give a short speech.', '«On that day» → câu trước phải có một ngày cụ thể.'),
      S('*Such* *requests* must be approved by a manager.', '«Such requests» → câu trước nói về một loại yêu cầu.'),
  ], hint='Bấm vào mọi chữ là “móc” bám vào câu trước.'),
  match('Móc này cần câu trước có gì?', [
      ('This change …', 'một thay đổi (giá, giờ, quy định)'),
      ('In addition, …', 'một lợi ích / ý cùng chiều'),
      ('Instead, …', 'một việc không làm / bị huỷ'),
      ('They …', 'người/vật số nhiều'),
      ('Another option …', 'một lựa chọn thứ nhất'),
      ('Until then, …', 'một mốc thời gian trong tương lai'),
  ]),
  insert('Kéo câu vào khe có “móc” khớp', [
      (['Starting next month, our store will open at 8 A.M. instead of 9 A.M.', 'We hope you enjoy shopping with us earlier in the day.'], 1,
       'This change was made in response to customer requests.', '«This change» = việc mở cửa sớm hơn → đứng ngay sau câu thông báo.'),
      (['Thank you for applying for the receptionist position.', 'We will contact you by Friday to schedule an interview.', 'Please bring two forms of identification.'], 1,
       'Your application has been forwarded to the hiring manager.', 'Trình tự: cảm ơn đã nộp đơn → đơn đã chuyển cho người tuyển → sẽ liên lạc hẹn phỏng vấn.'),
      (['The city library is offering free computer classes this spring.', 'Classes for beginners are held on Monday evenings.', 'Registration is required for all classes.'], 2,
       'More advanced courses are offered on Saturday mornings.', '«More advanced» đối với «beginners» → đặt ngay sau câu lớp cơ bản.'),
      (['Due to heavy snow, the Westbrook office will be closed tomorrow.', 'Employees should work from home if possible.', 'Updates will be posted on the company intranet.'], 2,
       'Those who cannot do so should contact their manager.', '«do so» = làm việc ở nhà → đứng ngay sau câu yêu cầu làm việc ở nhà.'),
  ]),
  flip('Thẻ lật: móc này bám vào đâu?', [
      ('«These items are now 30% off.»', 'Câu trước phải **liệt kê nhiều món hàng**.'),
      ('«As a result, the event was moved indoors.»', 'Câu trước nêu **nguyên nhân** (mưa, bão…).'),
      ('«She will replace Mr. Kim, who is retiring.»', 'Câu trước nhắc tới **một người phụ nữ** cụ thể (tên, chức vụ).'),
      ('«The position requires three years of experience.»', '«The position» → trước đó đã nhắc tới **một vị trí tuyển dụng**.'),
  ]),
 ],
 'ps': [
  {'kind': 'e-mail', 'head': [('To', 'Valued customers'), ('From', 'Pinewood Books'), ('Date', 'October 1'), ('Subject', 'Inventory closure')],
   'text': '''Dear customers,

Pinewood Books will be closed on Monday, October 6, for our annual inventory. [1] We will reopen at our regular time of 9 A.M. on Tuesday, October 7.

Online orders placed during the closure will be [2] as usual, but they will not be shipped until Tuesday. We also want to remind you that our autumn sale begins on October 10. [3] the sale, all hardcover books will be 25 percent off.

We apologize for any inconvenience and thank you for [4] Pinewood Books.

Sincerely,
The Pinewood Books Team''',
   'qs': [
    ('chen', ['This allows our staff to count every item in the store.', 'We are pleased to announce the opening of a second store.', 'All books purchased on Monday will be discounted.', 'The inventory was completed ahead of schedule.'],
     '«This» bám vào «closed … for our annual inventory»: đóng cửa để nhân viên **kiểm đếm** hàng. (B) lạc đề. (C) mâu thuẫn: thứ Hai đóng cửa. (D) sai thời gian: chưa kiểm kho.'),
    ('vung', ['accepted', 'refused', 'delivered', 'canceled'], 'Đơn online **vẫn được nhận** như thường (as usual), chỉ giao chậm tới thứ Ba. «delivered» mâu thuẫn với «not be shipped».'),
    ('noi', ['During', 'Although', 'Unless', 'Whereas'], 'Sau chỗ trống là cụm danh từ «the sale» → giới từ **During** (trong suốt). Ba từ kia là liên từ, cần mệnh đề.'),
    ('mau', ['choosing', 'choose', 'chosen', 'choice'], '«thank you for + V-ing» → **choosing**. Câu mẫu C4: «Thank you for choosing…».'),
   ],
   'vn': 'Nhà sách Pinewood đóng cửa thứ Hai 6/10 để kiểm kho, mở lại 9h thứ Ba. Đơn online vẫn nhận nhưng thứ Ba mới gửi. Giảm giá mùa thu từ 10/10: sách bìa cứng giảm 25%.'},
  {'kind': 'article', 'title': 'Local Firm Names New Director', 'head': [],
   'text': '''BRIGHTON, March 3 — Calder Engineering has named Fatima Haddad as its new director of operations. She will begin her new role on April 1. [1]

Ms. Haddad joined Calder in 2015 as a project engineer. Since then, she [2] several major projects, including the expansion of the Brighton Harbor bridge. [3], she helped the company win two national awards for safety.

"Fatima knows our business from the ground up," said company president Owen Clarke. "We are [4] that she will lead the operations team to even greater success."''',
   'qs': [
    ('chen', ['She will replace Robert Lyle, who is retiring after 25 years with the company.', 'Calder Engineering is looking for a new director of operations.', 'Ms. Haddad will leave the company at the end of the month.', 'The bridge was built by a different company.'],
     '«She» bám vào Fatima Haddad; câu chèn giải thích vì sao có vị trí trống (người cũ nghỉ hưu). (B) sai: đã chọn được người. (C) mâu thuẫn. (D) mâu thuẫn với đoạn sau.'),
    ('thi', ['has managed', 'manages', 'will manage', 'is managing'], '«Since then» → hiện tại hoàn thành **has managed**.'),
    ('noi', ['In addition', 'However', 'Instead', 'Otherwise'], 'Quản lý dự án lớn **+** giúp công ty đạt giải: thêm thành tích cùng chiều → In addition.'),
    ('loai', ['confident', 'confidence', 'confidently', 'confide'], '«We are ___ that…»: sau «be» cần tính từ → **confident** (tin chắc).'),
   ],
   'vn': 'Công ty Calder Engineering bổ nhiệm Fatima Haddad làm giám đốc vận hành từ 1/4, thay ông Lyle nghỉ hưu. Bà vào công ty năm 2015, đã quản lý nhiều dự án lớn và góp phần giành hai giải an toàn quốc gia.'},
  {'kind': 'notice', 'title': 'Notice to All Tenants', 'head': [('Building', 'Maple Court Office Tower'), ('Date', 'January 15')],
   'text': '''The elevators in the Maple Court Office Tower will be [1] on Saturday, January 25, from 7 A.M. to 6 P.M. During this time, technicians will install new control panels and safety sensors.

Tenants who need to access their offices on that day should use the east stairway. [2] The west stairway will be closed for cleaning.

The [3] will make the elevators faster and more reliable. We apologize for any [4] this may cause and thank you for your cooperation.''',
   'qs': [
    ('vung', ['out of service', 'open to the public', 'under budget', 'on sale'], 'Thợ đến lắp bảng điều khiển → thang máy **ngừng hoạt động** (out of service).'),
    ('chen', ['It is the only stairway that will be open that day.', 'The elevators were replaced last year.', 'Tenants are welcome to use the elevators as usual.', 'The east stairway leads to the parking garage.'],
     '«It» bám vào «the east stairway»; câu sau giải thích lý do (cầu thang tây đóng). (B) mâu thuẫn. (C) mâu thuẫn: thang máy ngừng. (D) không nối được với câu sau.'),
    ('vung', ['upgrades', 'delays', 'complaints', 'payments'], 'Lắp bảng điều khiển và cảm biến mới → **nâng cấp** (upgrades) giúp thang nhanh hơn.'),
    ('mau', ['inconvenience', 'convenience', 'inconvenient', 'conveniently'], 'Câu mẫu C4 của thông báo: «We apologize for any **inconvenience** this may cause.» Sau «any» cần danh từ, và xin lỗi thì phải là **bất tiện**.'),
   ],
   'vn': 'Thang máy toà Maple Court ngừng chạy thứ Bảy 25/1 (7h–18h) để lắp bảng điều khiển và cảm biến mới. Hôm đó chỉ mở cầu thang phía đông; cầu thang tây đóng để vệ sinh.'},
 ],
},
# ------------------------------------------------------------------ 8
{
 'no': 8, 'slug': 'chen-cau-loai-tru', 'bg': '✗✗✗✓', 'freq': '4 câu / đề',
 'title': 'Chèn câu (2): loại 3 giữ 1',
 'short': 'Ba kiểu câu sai: Mâu thuẫn, Lạc đề, Móc hụt',
 'lead': 'Khi không chắc câu nào đúng, hãy đi đường ngược: tìm lý do để loại. Ba đáp án sai trong câu chèn câu hầu như luôn thuộc một trong ba kiểu. Gọi đúng tên lỗi, bạn loại được rất nhanh.',
 'goal': 'gọi tên lỗi của từng đáp án sai',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Ba cái thùng rác cho đáp án sai', 'b': [
    ('tree', 'Đáp án này sai vì…', [
      ('nói ngược thông tin trong bài', 'Mâu thuẫn', 'v', 'sai ngày, sai thì, sai sự thật: «The event was canceled» khi bài nói sự kiện vẫn diễn ra'),
      ('đúng chủ đề chung nhưng không nối được mạch', 'Lạc đề', 'x', 'đúng từ khoá «gym», «members» nhưng nói chuyện khác'),
      ('có móc nhưng không có gì để móc', 'Móc hụt', 'r', '«These products…» mà phía trước không có sản phẩm nào'),
    ], 'Loại được 3, đáp án còn lại là đúng, kể cả khi bạn chưa hiểu hết nó.'),
    ('mnemo', 'LOẠI 3 · GIỮ 1: Mâu thuẫn · Lạc đề · Móc hụt', 'Ghi nhanh chữ M, L, H cạnh từng đáp án khi luyện. Sau vài chục câu, mắt bạn sẽ tự thấy lỗi.'),
  ]},
  {'k': 'Vị trí', 'h': 'Chỗ trống ở đâu thì câu chèn làm việc gì', 'b': [
    ('doc', 'vị trí chỗ trống', '🧭', [], [
      ('Đầu bài', 'Câu chèn nêu **mục đích**: «I am writing to…», «We are pleased to announce…». Câu sau sẽ là chi tiết.', '#2563EB'),
      ('Giữa đoạn', 'Câu chèn **thêm chi tiết / ví dụ / lý do** cho câu trước. Hay có móc: this, these, also, for example.', '#16A34A'),
      ('Cuối đoạn 1, đầu đoạn 2', 'Câu chèn **chuyển ý**: kết ý cũ, hoặc mở chuyện mới mà đoạn sau triển khai.', '#EA580C'),
      ('Cuối bài', 'Câu chèn **kêu gọi / cảm ơn / mời liên hệ**: «Please call…», «We look forward to…».', '#7C3AED'),
    ], 'Biết vị trí là biết “nhiệm vụ” của câu chèn, giúp loại các câu làm sai nhiệm vụ.'),
    ('tip', 'Làm câu chèn câu **sau cùng** trong 4 câu của đoạn. Lúc đó bạn đã điền xong 3 chỗ trống khác và hiểu mạch văn hơn.'),
  ]},
  {'k': 'Bẫy lặp từ', 'h': 'Câu lặp nhiều từ khoá nhất thường là bẫy', 'b': [
    ('ex', '«Brookside Hotel will reopen on May 1 after renovations. ___ The hotel now has a rooftop pool and 40 new rooms.»', [
      'Guests will notice many improvements.',
      'Brookside Hotel was closed in May for renovations to its rooftop pool.',
      'Many hotels in the city have rooftop pools.',
      'These rooms were booked by a tour group last year.'], 0, [
      '(B) lặp nhiều từ nhất: «Brookside Hotel», «May», «renovations», «rooftop pool», nhưng **mâu thuẫn**: khách sạn mở lại tháng 5, không đóng tháng 5.',
      '(C) đúng chủ đề khách sạn nhưng **lạc đề**: nói về khách sạn khác.',
      '(D) «These rooms» là **móc hụt**: phía trước chưa nhắc phòng nào; 40 phòng mới thì năm ngoái chưa có.',
      '(A) ngắn và chung chung nhưng nối được: “nhiều cải tiến” → câu sau kể ra hồ bơi và phòng mới.']),
    ('note', 'Câu đúng thường **ngắn và nhạt** hơn bạn tưởng. Đừng bị hút vào câu dài nhiều chi tiết.'),
  ]},
 ],
 'tasks': [
  sort('Gọi tên lỗi của mỗi đáp án sai', [('Mâu thuẫn', 'v'), ('Lạc đề', 'x'), ('Móc hụt', 'r')], [
      ['«The sale ended yesterday.» (bài: sale bắt đầu tuần sau)', '«The office is closed on weekends.» (bài: mở cả thứ Bảy)', '«All tickets are free.» (bài: vé $20)'],
      ['«Our CEO enjoys playing golf.» (bài: chính sách nghỉ phép)', '«Many cities have parks.» (bài: công viên Riverside đóng cửa)', '«Coffee prices are rising worldwide.» (bài: quán cà phê đổi giờ mở cửa)'],
      ['«These changes start Monday.» (trước đó chưa nêu thay đổi nào)', '«She will lead the team.» (trước đó chỉ có ông Lee)', '«Another benefit is free parking.» (chưa nêu lợi ích nào)'],
  ], hint='Mỗi thẻ là một đáp án sai kèm hoàn cảnh trong ngoặc. Kéo thẻ vào đúng “thùng rác”.'),
  insert('Chèn câu: nhớ loại 3 giữ 1', [
      (['Dear Mr. Novak,', 'Thank you for your order of 200 business cards.', 'Unfortunately, the paper you selected is currently unavailable.', 'Please let us know which option you prefer by Friday.'], 3,
       'We can print your cards on a similar paper at the same price, or wait two weeks for new stock.', 'Câu sau nói «which option» → phía trước phải đưa ra **các lựa chọn**. Câu chèn nêu hai lựa chọn.'),
      (['Riverside Park will be closed from June 1 to June 30.', 'The city will build a new playground and walking path.', 'We look forward to welcoming you back in July.'], 2,
       'The park will reopen on July 1 with these new features.', '«these new features» móc vào sân chơi và đường đi bộ; câu sau «welcoming you back in July» nối tiếp.'),
      (['Our company is proud to introduce FlexDesk, a desk that adjusts to any height.', 'In addition, it comes with a five-year warranty.', 'Order yours today at flexdesk.com.'], 1,
       'It can be raised or lowered with the touch of a button.', '«In addition» cần một ưu điểm đứng trước nó; câu chèn là ưu điểm thứ nhất (điều chỉnh bằng nút bấm).'),
  ]),
  para('Xếp lại đoạn thông báo cho đúng mạch', [
      (['We are pleased to announce that Dr. Mei Lin will join Westside Clinic on September 1.', 'Dr. Lin has fifteen years of experience in family medicine.', 'She will see patients on Mondays, Wednesdays, and Fridays.', 'To make an appointment with her, please call 555-0123.'],
       'Mục đích → kinh nghiệm → lịch làm việc → kêu gọi đặt lịch. Đại từ «She», «her» phải đứng sau tên.'),
  ]),
  flip('Thẻ lật: đáp án sai này thuộc lỗi gì?', [
      ('Bài: “Hội thảo sẽ diễn ra thứ Sáu tới.” Đáp án: «Thank you for attending the workshop.»', '**Mâu thuẫn** (sai thời gian: hội thảo chưa diễn ra).'),
      ('Bài: “Thông báo đổi giờ làm của thư viện.” Đáp án: «Reading is good for your health.»', '**Lạc đề**.'),
      ('Bài chưa nhắc tới người phụ nữ nào. Đáp án: «She has worked here for ten years.»', '**Móc hụt** («She» không có ai để trỏ).'),
      ('Bài: “Đơn hàng đã được giao hôm qua.” Đáp án: «Your order will be shipped next week.»', '**Mâu thuẫn**.'),
  ]),
 ],
 'ps': [
  {'kind': 'e-mail', 'head': [('To', 'Jonas Becker'), ('From', 'Westline Airways Customer Care'), ('Date', 'November 21'), ('Subject', 'Your recent flight')],
   'text': '''Dear Mr. Becker,

Thank you for contacting us about your flight from Frankfurt to Chicago on November 18. We are sorry that your suitcase did not arrive with you. [1]

Our records show that your bag was [2] placed on a flight to Toronto. It has now been located and will be delivered to your hotel by 6 P.M. today.

[3] the inconvenience, we have added 5,000 bonus miles to your Westline Rewards account. These miles can be [4] for flights, seat upgrades, and hotel stays.

Sincerely,
Elena Ruiz
Westline Airways Customer Care''',
   'qs': [
    ('chen', ['We understand how stressful this situation must have been.', 'Your suitcase arrived in Chicago on time.', 'These flights are available at a discount this month.', 'Many passengers travel from Frankfurt every day.'],
     'Câu xin lỗi cùng chiều, ngắn mà nối mạch. (B) **Mâu thuẫn**: vali không tới. (C) **Móc hụt**: «These flights» không có gì để trỏ. (D) **Lạc đề**.'),
    ('loai', ['mistakenly', 'mistaken', 'mistake', 'mistakes'], 'Giữa «was» và V3 «placed» → trạng từ **mistakenly** (do nhầm).'),
    ('noi', ['To make up for', 'In spite of', 'Instead of', 'According to'], '«___ the inconvenience, we have added 5,000 bonus miles»: tặng dặm **để bù cho** sự bất tiện → To make up for.'),
    ('vung', ['redeemed', 'refused', 'reported', 'repaired'], 'Dặm thưởng được **đổi** lấy chuyến bay, nâng hạng ghế → **redeemed**.'),
   ],
   'vn': 'Hãng bay xin lỗi ông Becker vì vali bị gửi nhầm sang Toronto; vali đã được tìm thấy và giao tới khách sạn trước 18h hôm nay. Để bù, hãng tặng 5.000 dặm thưởng, dùng đổi vé, nâng hạng ghế, khách sạn.'},
  {'kind': 'advertisement', 'title': 'Brookside Hotel: Grand Reopening', 'head': [],
   'text': '''After a six-month renovation, Brookside Hotel will reopen its doors on May 1. [1] The hotel now features a rooftop swimming pool, a fitness center, and 40 newly designed guest rooms.

Each room is equipped with high-speed Internet, a coffee maker, and a large work desk. [2], guests can enjoy a free breakfast buffet every morning in our new garden restaurant.

To celebrate the reopening, we are offering 30 percent off all [3] made before April 15 for stays in May and June. Rooms are limited, so we [4] booking early. To book, call 555-0198 or visit brooksidehotel.com.''',
   'qs': [
    ('chen', ['Guests will notice many improvements.', 'Brookside Hotel was closed in May for renovations to its rooftop pool.', 'Many hotels in the city also have rooftop pools.', 'These rooms were booked by a tour group last year.'],
     '(A) ngắn, nối với danh sách cải tiến ở câu sau. (B) **Mâu thuẫn** (mở lại tháng 5, không đóng tháng 5). (C) **Lạc đề**. (D) **Móc hụt**: trước đó chưa nhắc phòng nào.'),
    ('noi', ['In addition', 'However', 'As a result', 'For example'], 'Phòng đầy đủ tiện nghi **+** bữa sáng miễn phí: thêm ưu điểm → In addition.'),
    ('vung', ['reservations', 'complaints', 'renovations', 'cancellations'], 'Giảm 30% cho việc **đặt phòng** trước 15/4 → reservations. «renovations» là bẫy lặp từ khoá.'),
    ('loai', ['recommend', 'recommendation', 'recommending', 'recommends'], 'Sau chủ ngữ «we» cần động từ chia thì hiện tại → **recommend** (+ V-ing: khuyên đặt sớm).'),
   ],
   'vn': 'Khách sạn Brookside mở lại 1/5 sau 6 tháng sửa: hồ bơi sân thượng, phòng tập, 40 phòng mới, bữa sáng miễn phí. Giảm 30% cho đặt phòng trước 15/4 ở tháng 5 và 6; số phòng có hạn.'},
  {'kind': 'memo', 'head': [('To', 'All staff'), ('From', 'Human Resources'), ('Date', 'August 28'), ('Re', 'Volunteer Day')],
   'text': '''This year, Carlton Industries will hold its first company-wide Volunteer Day on Friday, September 19. [1] Employees will spend the day helping local charities instead of working at the office.

Three activities have been planned. Staff can help clean up Elm Creek Park, sort donations at the city food bank, or read to children at Oakdale Library. Each activity [2] about five hours, and lunch will be provided.

Participation is [3], but we hope that as many of you as possible will join us. Please sign up for one activity by September 5 using the link below. [4] spaces are limited, activities will be filled on a first-come, first-served basis.''',
   'qs': [
    ('chen', ['The event is part of our effort to give back to the community.', 'Last year\'s Volunteer Day was very successful.', 'These charities have asked us to donate money instead.', 'The office will be open as usual that day.'],
     'Câu nêu mục đích ngay sau thông báo. (B) **Mâu thuẫn**: đây là lần **đầu tiên** (first). (C) **Móc hụt** + mâu thuẫn: chưa nhắc tổ chức nào, và họ cần người làm. (D) **Mâu thuẫn**: nhân viên không làm ở văn phòng hôm đó.'),
    ('thi', ['will last', 'lasted', 'has lasted', 'had lasted'], 'Ngày 19/9 sau ngày gửi 28/8 → tương lai **will last**; câu sau cũng dùng «will be provided».'),
    ('vung', ['optional', 'required', 'expensive', 'finished'], '«…but we hope that as many of you as possible will join»: hi vọng nhiều người tham gia → tham gia là **tự nguyện** (optional). «required» mâu thuẫn với «but we hope».'),
    ('noi', ['Because', 'Despite', 'However', 'Therefore'], 'Hai mệnh đề trong một câu: **vì** chỗ có hạn nên ai đăng ký trước được trước → liên từ **Because**. «However/Therefore» không nối hai vế trong một câu; «Despite» cần danh từ.'),
   ],
   'vn': 'Công ty Carlton tổ chức Ngày tình nguyện đầu tiên vào thứ Sáu 19/9 để đóng góp cho cộng đồng. Ba hoạt động: dọn công viên, phân loại đồ quyên góp, đọc truyện cho trẻ; mỗi hoạt động khoảng 5 tiếng, có bữa trưa. Tự nguyện; đăng ký trước 5/9, ai đăng ký trước được trước.'},
 ],
},
]
