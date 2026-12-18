from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 5
{
 'no': 5, 'slug': 'tu-vung-theo-ngu-canh', 'bg': 'A≈B', 'freq': '3–4 câu / đề',
 'title': 'Từ vựng theo ngữ cảnh',
 'short': 'Đoạn văn tự lặp lại mình: tìm từ đồng nghĩa ở câu khác',
 'lead': 'Bốn đáp án cùng từ loại, cùng hợp ngữ pháp. Đứng một mình thì câu nào cũng “nghe được”. Cái quyết định là chủ đề cả đoạn: thư nói về chuyển văn phòng thì chỗ trống là «relocation», không phải «renovation».',
 'goal': 'dùng từ khoá ở câu khác để chốt nghĩa',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Đoạn văn tự nhắc lại mình bằng từ khác', 'b': [
    ('chain', [
      ('s', '«Subject: **Our new address**»'),
      ('l', 'tiêu đề đã lộ chủ đề'),
      ('s', '«Starting May 1, our office will be **moving** to 50 Park Avenue.»'),
      ('l', 'moving = relocation'),
      ('q', '«We expect the ___ to take two days.» → **relocation**? renovation? reduction? registration?'),
      ('l', 'câu sau còn nhắc lại lần nữa'),
      ('s', '«Boxes will be **packed** on Thursday and **unpacked** at the new site on Friday.»'),
    ], 'Câu chứa chỗ trống chỉ nói «___ takes two days». Nhờ tiêu đề và hai câu xung quanh mới biết đó là **việc chuyển chỗ**.', 'Chuỗi đồng nghĩa'),
    ('mnemo', 'Không đoán bằng câu, đoán bằng cả bài', 'Gặp câu từ vựng: đọc tiêu đề + câu trước + câu sau, gạch các từ cùng chủ đề. Đáp án đúng thường là **từ đồng nghĩa** hoặc **từ tóm gọn** của chúng.'),
  ]},
  {'k': 'Cặp bẫy', 'h': 'Cùng loại, cùng ngữ pháp, khác hẳn chuyện', 'b': [
    ('pair', ('🚚', 'relocation', 'chuyển địa điểm', '«moving, new address, boxes»'), ('🛠️', 'renovation', 'sửa sang, nâng cấp', '«workers, paint, new floors, closed for repairs»'), 'Đề hay cho hai từ “nghe giống” cùng lúc. Chỉ manh mối ở câu khác mới phân biệt được.'),
    ('pair', ('📅', 'postpone', 'hoãn sang ngày khác', '«a new date will be announced»'), ('❌', 'cancel', 'huỷ hẳn', '«refunds will be issued», «will not take place»'), 'Có «new date» → postpone. Có «refund» và không hẹn lại → cancel.'),
    ('pair', ('➕', 'expand', 'mở rộng (thêm chi nhánh, thêm dịch vụ)', '«new branches, more staff»'), ('🔀', 'merge', 'sáp nhập (hai công ty thành một)', '«the two companies, combined»'), ''),
  ]},
  {'k': 'Từ theo chủ đề', 'h': 'Năm “ổ từ” hay xuất hiện trong Part 6', 'b': [
    ('chips', [
      ('Tuyển dụng', 'n', ['applicant', 'candidate', 'position', 'qualifications', 'résumé', 'hire', 'interview']),
      ('Đơn hàng, mua bán', 'v', ['shipment', 'invoice', 'refund', 'out of stock', 'warranty', 'replacement', 'delivery']),
      ('Sự kiện', 'a', ['venue', 'registration', 'attendees', 'keynote', 'agenda', 'banquet', 'postpone']),
      ('Sửa chữa, xây dựng', 'd', ['renovation', 'construction', 'maintenance', 'closure', 'contractor', 'repave']),
      ('Công ty, tài chính', 'r', ['merger', 'expansion', 'revenue', 'budget', 'shareholder', 'acquisition']),
    ], 'Đọc tiêu đề, đoán “ổ từ” trước. Đáp án đúng gần như luôn thuộc ổ đó; đáp án sai thường lấy từ ổ khác.'),
    ('tbl', ['Cụm hay ra', 'Nghĩa'], [
      ['take effect', 'có hiệu lực'], ['meet a deadline / requirements', 'kịp hạn / đáp ứng yêu cầu'],
      ['place an order', 'đặt hàng'], ['address a concern', 'giải quyết mối lo'],
      ['issue a refund', 'hoàn tiền'], ['undergo renovations', 'được sửa sang'],
      ['at no extra charge', 'không tính thêm phí'], ['a wide range of', 'nhiều loại'],
    ]),
  ]},
 ],
 'tasks': [
  sort('Xếp từ vào đúng “ổ từ”', [('Tuyển dụng', 'n'), ('Đơn hàng', 'v'), ('Sự kiện', 'a'), ('Sửa chữa', 'd')], [
      ['applicant', 'qualifications', 'résumé', 'candidate'],
      ['invoice', 'shipment', 'refund', 'warranty'],
      ['venue', 'attendees', 'agenda', 'keynote'],
      ['renovation', 'contractor', 'maintenance', 'closure'],
  ]),
  spot('Săn từ khoá giúp chốt nghĩa của chỗ trống', [
      S('Subject: *New* *address.* We expect the ___ to take two days. Boxes will be *packed* on Thursday.', 'new address + packed → relocation (chuyển chỗ).'),
      S('The concert has been ___ . A *new* *date* will be announced soon.', '«new date» → postponed (hoãn), không phải canceled.'),
      S('Your ___ has been approved. The money will appear in your account within *five* *days.*', 'tiền về tài khoản → refund.'),
      S('We are pleased to welcome you as our new ___ . Your *first* *day* is June 3.', 'ngày đi làm đầu tiên → employee / hire.'),
  ]),
  match('Nối cụm hay ra trong Part 6', [
      ('take', 'effect'), ('place', 'an order'), ('meet', 'the deadline'), ('issue', 'a refund'), ('address', 'a concern'), ('undergo', 'renovations'),
  ], hint='Bấm động từ bên trái rồi bấm phần đi kèm bên phải.'),
  speed('Thử thách: postpone hay cancel?', [('postpone', 'v'), ('cancel', 'v')], [
      ['…a new date will be announced.', '…moved to next Friday.', '…rescheduled for March.', '…will take place later.'],
      ['…all tickets will be refunded.', '…will not take place this year.', '…the event has been called off.', '…no future date is planned.'],
  ], secs=35),
  flip('Thẻ lật: từ nào hợp ngữ cảnh?', [
      ('Workers will repaint the walls and replace the floors. The ___ will take a month.', '«**renovation**» (sửa sang). Có thợ, sơn, thay sàn.'),
      ('Two banks will combine to form one company. The ___ will be completed in May.', '«**merger**» (sáp nhập).'),
      ('All candidates must have a degree. Other ___ include three years of experience.', '«**qualifications**» (tiêu chuẩn).'),
      ('The item you ordered is broken. We will send a ___ at no cost.', '«**replacement**» (hàng thay thế).'),
  ]),
 ],
 'ps': [
  {'kind': 'e-mail', 'head': [('To', 'All clients'), ('From', 'Norberg & Lee Accounting'), ('Date', 'April 3'), ('Subject', 'Our new address')],
   'text': '''Dear valued clients,

We are writing to let you know that Norberg & Lee Accounting is moving. Beginning on May 1, our office will be located at 50 Park Avenue, Suite 400. [1]

We expect the [2] to take two days. Our staff will pack up the current office on Thursday, April 29, and set up at the new location on Friday, April 30. During that time, we will not be able to meet with clients in person. [3], you can still reach us by e-mail.

Our phone number and e-mail addresses will not [4]. We look forward to welcoming you to our new office.

Sincerely,
Norberg & Lee Accounting''',
   'qs': [
    ('chen', ['The new space is larger and has parking for clients.', 'We have been at this address for only one month.', 'Our office will close permanently next year.', 'Please send all payments to our bank in Zurich.'],
     'Câu trước nêu địa chỉ mới; câu chèn nói **ưu điểm** của chỗ mới. (B) vô lý: đang chuyển đi. (C) mâu thuẫn: họ chuyển chứ không đóng cửa. (D) lạc đề.'),
    ('vung', ['relocation', 'renovation', 'reduction', 'registration'], 'Tiêu đề «new address», «moving», «pack up», «new location» → **relocation** (chuyển địa điểm). «renovation» là bẫy “nghe giống”.'),
    ('noi', ['However', 'Therefore', 'In addition', 'For example'], 'Không gặp trực tiếp được **↔** vẫn liên lạc qua e-mail → However.'),
    ('vung', ['change', 'stay', 'open', 'arrive'], 'Số điện thoại và e-mail **không đổi** → change. «will not stay» ngược nghĩa.'),
   ],
   'vn': 'Văn phòng kế toán Norberg & Lee chuyển tới 50 Park Avenue từ 1/5 (rộng hơn, có chỗ đỗ xe). Chuyển trong 2 ngày 29–30/4, không tiếp khách trực tiếp nhưng vẫn trả lời e-mail. Số điện thoại và e-mail giữ nguyên.'},
  {'kind': 'announcement', 'title': 'Summer Jazz Night', 'head': [('From', 'Clearwater Arts Center'), ('Date', 'July 8')],
   'text': '''Due to the severe storms expected this weekend, the Summer Jazz Night scheduled for Saturday, July 12, has been [1]. The concert will now take place on Saturday, July 19, at the same time and [2].

Tickets purchased for the original date will be accepted on July 19. Ticket holders who cannot attend on the new date may request a full [3] at the box office or on our Web site until July 18. [4]

We thank you for your understanding and hope to see you there.''',
   'qs': [
    ('vung', ['postponed', 'canceled', 'completed', 'extended'], '«will now take place on July 19» → có ngày mới → **postponed** (hoãn). «canceled» là bẫy: huỷ hẳn thì không có ngày mới.'),
    ('vung', ['location', 'price', 'length', 'speaker'], '«at the same time and the same ___»: hai thứ đi cặp với «time» khi báo đổi lịch → **location** (địa điểm).'),
    ('vung', ['refund', 'discount', 'receipt', 'review'], 'Không đi được ngày mới thì xin **hoàn tiền toàn bộ** (a full refund).'),
    ('chen', ['Requests made after this date cannot be processed.', 'The concert was a great success last Saturday.', 'Tickets for the original date are no longer valid.', 'The storms have damaged the main concert hall.'],
     '«this date» móc vào «until July 18» ngay trước. (B) sai thời gian: chưa diễn ra. (C) mâu thuẫn: vé cũ vẫn dùng được. (D) không được nói tới; buổi diễn vẫn ở chỗ cũ.'),
   ],
   'vn': 'Đêm nhạc jazz 12/7 bị hoãn sang 19/7 vì bão, cùng giờ cùng địa điểm. Vé cũ vẫn dùng được; ai không đi được thì xin hoàn tiền trước 18/7.'},
  {'kind': 'press release', 'title': 'Tovia Electronics to Expand in Southeast Asia', 'head': [],
   'text': '''HANOI, September 9 — Tovia Electronics announced today that it will open three new factories in Vietnam and Thailand over the next two years. The [1] is expected to create about 4,000 jobs.

The company's sales in Asia have grown steadily since 2021. [2] Tovia's chief executive officer, Paul Lindqvist, said that the new factories will help the company [3] the rising demand for its home appliances.

The first factory, located near Hai Phong, is scheduled to begin [4] in early 2026. It will produce refrigerators and washing machines.''',
   'qs': [
    ('vung', ['expansion', 'merger', 'reduction', 'closure'], 'Mở **thêm** ba nhà máy, tạo việc làm → **expansion** (mở rộng). «merger» cần hai công ty sáp nhập; «reduction/closure» ngược nghĩa.'),
    ('chen', ['Last year alone, they increased by 18 percent.', 'The company was founded in Sweden in 1978.', 'Many of its factories in Europe will be closed.', 'Mr. Lindqvist will retire at the end of the year.'],
     '«they» = «sales» ở câu trước; câu chèn đưa con số chứng minh doanh số tăng. (B), (C), (D) không nối tiếp ý doanh số tăng.'),
    ('vung', ['meet', 'raise', 'reach', 'join'], 'Cụm cố định «**meet** the demand» = đáp ứng nhu cầu.'),
    ('loai', ['production', 'producer', 'productive', 'produced'], '«begin + danh từ» chỉ hoạt động → **production** (sản xuất). Câu sau «It will produce…» xác nhận.'),
   ],
   'vn': 'Tovia Electronics sẽ mở 3 nhà máy ở Việt Nam và Thái Lan trong 2 năm, tạo khoảng 4.000 việc làm. Doanh số ở châu Á tăng đều từ 2021 (năm ngoái tăng 18%). Nhà máy đầu tiên gần Hải Phòng sản xuất tủ lạnh và máy giặt từ đầu 2026.'},
 ],
},
# ------------------------------------------------------------------ 6
{
 'no': 6, 'slug': 'tu-loai-va-cau-truc', 'bg': 'n·v·a·d', 'freq': '3–5 câu / đề',
 'title': 'Từ loại và cấu trúc trong đoạn văn',
 'short': 'Những câu “ăn nhanh” giống Part 5: làm trong 10 giây',
 'lead': 'Một phần câu Part 6 chính là câu Part 5 đặt trong đoạn văn: bốn đáp án cùng gốc khác đuôi, hoặc chủ động hay bị động. Loại này chỉ cần nhìn quanh chỗ trống. Làm thật nhanh để dành thời gian cho câu chèn câu.',
 'goal': 'giải câu từ loại trong 10 giây',
 'time': 'khoảng 30 phút',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Mỗi vị trí trong câu là một toa tàu có nhãn', 'b': [
    ('legend',),
    ('train', [('the', 'mạo từ', 'x'), ('?new', 'tính từ', 'a'), ('policy', 'danh từ', 'n'), ('will', '', 'v'), ('?significantly', 'trạng từ', 'd'), ('reduce', 'động từ', 'v'), ('costs', 'danh từ', 'n')], 'Trước danh từ: **tính từ**. Chen giữa trợ động từ và động từ chính: **trạng từ**.'),
    ('tbl', ['Sau / trước chỗ trống', 'Cần', 'Ví dụ'], [
      ['a / the / your / its + ___', 'danh từ (hoặc tính từ + danh từ)', '«your **participation**»'],
      ['be / become / remain + ___', 'tính từ (hoặc V3 bị động)', '«remain **available**»'],
      ['will / has + ___ + V', 'trạng từ', '«has **recently** opened»'],
      ['___ + V (đầu câu, chủ ngữ)', 'danh từ', '«**Applicants** must…»'],
      ['V tân ngữ + ___ (cuối câu)', 'trạng từ', '«finish the work **quickly**»'],
    ]),
    ('mnemo', 'Đuôi nói lên loại từ', '-tion, -ment, -ness, -ity, -ance → danh từ · -ive, -ful, -able, -ous, -al → tính từ · -ly → trạng từ · -ize, -ify, -en → động từ.'),
  ]},
  {'k': 'Bẫy riêng của Part 6', 'h': 'Chủ động hay bị động? Số ít hay nhiều? Hỏi đoạn văn', 'b': [
    ('ex', '«Several new menu items were introduced last month. The dishes ___ by our head chef, Mr. Rossi.»', ['were created', 'created', 'have created', 'are creating'], 0, [
      'Chủ ngữ «The dishes» không thể tự sáng tạo → **bị động**.',
      'Thời gian: câu trước «last month» → quá khứ.',
      '«by our head chef» xác nhận bị động → **were created**.']),
    ('note', 'Ở Part 6, chủ ngữ có khi là đại từ «They / It» và phải tìm ngược lên mới biết đó là người hay vật, số ít hay số nhiều. Kết hợp kỹ năng của Dạng 4.'),
    ('tip', 'Gặp bốn đáp án cùng gốc: **không cần đọc cả đoạn**. Nhìn 2–3 từ quanh chỗ trống, chọn, đi tiếp. Mỗi câu loại này nên dưới 10 giây.'),
  ]},
 ],
 'tasks': [
  speed('Thử thách: chỗ trống cần loại từ nào?', [('Danh từ', 'n'), ('Tính từ', 'a'), ('Trạng từ', 'd'), ('Động từ', 'v')], [
      [('Thank you for your ___.', 'participation'), ('the ___ of the new store', 'opening'), ('We appreciate your ___ .', 'patience'), ('All ___ must wear badges.', 'visitors')],
      [('The room is ___ .', 'available'), ('a ___ schedule', 'flexible'), ('Our staff are very ___ .', 'helpful'), ('remain ___ to new ideas', 'open'), ('an ___ increase', 'unexpected')],
      [('has ___ improved', 'significantly'), ('will ___ be announced', 'soon'), ('finished the report ___', 'quickly'), ('is ___ located', 'conveniently'), ('___ , the shop is closed.', 'Unfortunately')],
      [('Please ___ the form.', 'complete'), ('We will ___ your order.', 'process'), ('Staff must ___ the rules.', 'follow'), ('to ___ costs', 'reduce'), ('The company ___ 200 people.', 'employs')],
  ], secs=50),
  fix('Tìm từ sai loại trong đoạn ngắn', [
      F('We thank you for your *patient|patience* during the repairs.', 'Sau «your» cần danh từ → patience.'),
      F('The new system will *significant|significantly* reduce waiting times.', 'Giữa «will» và động từ → trạng từ.'),
      F('The parking lot will remain *closure|closed* until Friday.', 'Sau «remain» cần tính từ / V3 → closed.'),
      F('All *apply|applicants* must submit two references.', 'Chủ ngữ chỉ người → applicants.'),
      F('The new brochures arrived yesterday. They *printed|were_printed* by a local company.', '«They» = the brochures (vật), có «by» → bị động.'),
  ]),
  fill('Kéo dạng từ đúng vào chỗ trống', [
      ('Ms. Kato will give a short ___ on the new software.', 'presentation'),
      ('The hotel is ___ located near the station.', 'conveniently'),
      ('Please make sure the information is ___ .', 'accurate'),
      ('The report ___ to all managers yesterday.', 'was sent'),
      ('We are ___ to announce our new partner.', 'pleased'),
  ], ['present', 'convenient', 'accurately', 'sent', 'pleasure']),
 ],
 'ps': [
  {'kind': 'memo', 'head': [('To', 'All sales staff'), ('From', 'Daniel Brooks, Sales Director'), ('Date', 'February 12'), ('Re', 'New expense policy')],
   'text': '''Starting March 1, all travel expenses must be submitted through our new online system, ExpenseNow. The system will [1] reduce the time it takes to process reimbursements, from about three weeks to five business days.

To use ExpenseNow, simply take a photo of each receipt and upload it with a short [2] of the purchase. Paper forms will no longer be accepted after February 28. [3]

A training video [4] on the company intranet next week. Please watch it before you submit your first claim.''',
   'qs': [
    ('loai', ['significantly', 'significant', 'significance', 'signify'], 'Giữa «will» và động từ «reduce» → trạng từ **significantly**.'),
    ('loai', ['description', 'describe', 'descriptive', 'described'], '«a short ___ of the purchase»: sau tính từ «short» cần danh từ → **description**.'),
    ('chen', ['Any forms received after that date will be returned to the employee.', 'ExpenseNow was replaced by paper forms last year.', 'Sales increased by 12 percent in January.', 'Receipts are not required for purchases under $500.'],
     '«that date» móc vào «February 28». (B) ngược hoàn toàn với nội dung. (C) lạc đề. (D) mâu thuẫn: phải chụp **mỗi** hoá đơn.'),
    ('thi', ['will be posted', 'posted', 'has posted', 'is posting'], '«next week» → tương lai; video **được đăng** → bị động **will be posted**.'),
   ],
   'vn': 'Từ 1/3 mọi chi phí công tác nộp qua hệ thống ExpenseNow, rút thời gian hoàn tiền từ 3 tuần còn 5 ngày. Chụp hoá đơn và mô tả ngắn; không nhận mẫu giấy sau 28/2. Video hướng dẫn sẽ đăng tuần sau.'},
  {'kind': 'review', 'title': 'Customer Review: Café Lumière', 'head': [('Posted by', 'Hana S.'), ('Rating', '★★★★☆')],
   'text': '''I visited Café Lumière last Sunday with two friends. The café is [1] located on Main Street, just a few minutes from the train station, so it was easy to find.

The food was excellent. I ordered the mushroom soup, and my friends tried the lemon cake. Both were [2] by the staff, and they were right. [3]

My only complaint is that the café was very crowded. We waited about 30 minutes for a table. I would recommend making a [4] if you plan to visit on a weekend.''',
   'qs': [
    ('loai', ['conveniently', 'convenient', 'convenience', 'conveniences'], 'Chen giữa «is» và «located» (V3) → trạng từ **conveniently**.'),
    ('loai', ['recommended', 'recommending', 'recommend', 'recommendation'], 'Chủ ngữ «Both» (hai món ăn) không tự giới thiệu, có «by the staff» → bị động **were recommended**.'),
    ('chen', ['I would definitely order them again.', 'The soup was too cold to eat.', 'The café does not serve desserts.', 'The staff were unable to answer our questions.'],
     '«they were right» → khen; câu chèn tiếp ý khen: sẽ gọi lại. (B), (C) mâu thuẫn («excellent», có bánh). (D) mâu thuẫn: nhân viên đã gợi ý đúng.'),
    ('loai', ['reservation', 'reserve', 'reserved', 'reservable'], '«making a ___»: sau «a» cần danh từ → **reservation** (đặt bàn).'),
   ],
   'vn': 'Khách đánh giá quán Café Lumière: vị trí thuận tiện gần ga, súp nấm và bánh chanh nhân viên gợi ý rất ngon. Điểm trừ là đông, chờ 30 phút; nên đặt bàn nếu đi cuối tuần.'},
  {'kind': 'e-mail', 'head': [('To', 'Seo-yeon Park'), ('From', 'Lakeside Dental Clinic'), ('Date', 'August 4'), ('Subject', 'Appointment reminder')],
   'text': '''Dear Ms. Park,

This is a reminder that you have an appointment with Dr. Evans on Thursday, August 7, at 10:30 A.M. Please arrive 10 minutes early to complete a short health [1].

If you need to change the time of your visit, please call us at least 24 hours in [2]. [3] Appointments that are missed without notice may be subject to a $25 fee.

We look forward to seeing you. Please note that our clinic has [4] moved to the second floor of the Bayview Building.

Lakeside Dental Clinic''',
   'qs': [
    ('loai', ['questionnaire', 'questioned', 'questionable', 'questioning'], '«a short health ___»: cần danh từ (thứ để điền) → **questionnaire** (bảng câu hỏi).'),
    ('mau', ['advance', 'advanced', 'advancing', 'advancement'], 'Cụm cố định «**in advance**» = trước.'),
    ('chen', ['This allows us to offer the time slot to another patient.', 'Dr. Evans has worked at the clinic since 2010.', 'Your last check-up was six months ago.', 'Our clinic is open seven days a week.'],
     '«This» gói lại việc «báo trước 24 giờ» và nêu lý do: để nhường giờ cho bệnh nhân khác. Câu sau (phí $25 nếu bỏ hẹn) nối tiếp. (B), (C), (D) không nối được hai câu.'),
    ('loai', ['recently', 'recent', 'recency', 'more recent'], '«has ___ moved»: giữa «has» và V3 → trạng từ **recently**.'),
   ],
   'vn': 'Nhắc lịch hẹn nha khoa thứ Năm 7/8 lúc 10:30, đến sớm 10 phút điền bảng câu hỏi sức khoẻ. Đổi lịch phải báo trước 24 giờ (để nhường giờ cho người khác); bỏ hẹn không báo có thể mất $25. Phòng khám vừa chuyển lên tầng 2.'},
 ],
},
]
