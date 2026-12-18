from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 1
{
 'no': 1, 'slug': 'ban-do-van-ban-va-cum-mau', 'bg': '✉', 'freq': 'Cả 4 đoạn',
 'title': 'Bản đồ văn bản và cụm câu mẫu',
 'short': 'Thư nào cũng 4 phần: Chào lý do, Chi tiết, Cần bạn làm, Cảm ơn',
 'lead': 'Mọi đoạn Part 6 đều là văn bản công việc: e-mail, thông báo, quảng cáo, thư mời… Chúng được viết theo khuôn rất giống nhau. Biết khuôn, bạn đoán được câu nào nằm ở đâu và cụm nào sẽ xuất hiện.',
 'goal': 'nhận ra bố cục trong 10 giây đầu',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Công thức 4C của một e-mail công việc', 'b': [
    ('doc', 'e-mail', '✉️', ['**To:** All staff', '**Subject:** Office closure on Friday'], [
      ('C1 · Chào, lý do', '«I am writing to let you know that the office will be closed this Friday.»', '#2563EB'),
      ('C2 · Chi tiết', '«Electricians will be replacing the wiring on all floors. The work is expected to take the whole day.»', '#16A34A'),
      ('C3 · Cần bạn làm', '«Please save your files and turn off your computers before you leave on Thursday.»', '#EA580C'),
      ('C4 · Cảm ơn, kết', '«Thank you for your cooperation. If you have any questions, please contact me.»', '#7C3AED'),
    ], 'Câu chèn hay rơi vào **chỗ nối giữa hai phần**: cuối C1 (nói rõ thêm lý do), giữa C2 (thêm chi tiết), đầu C3 (yêu cầu).'),
    ('mnemo', '4C: Chào · Chi tiết · Cần bạn làm · Cảm ơn', 'Đọc tiêu đề (Subject) và câu đầu là biết C1. Tìm chữ «Please…» là thấy C3. Câu kết gần như luôn là cảm ơn hoặc mời liên hệ.'),
  ]},
  {'k': 'Sáu khuôn hay gặp', 'h': 'Nhìn dòng đầu, đoán ngay loại văn bản', 'b': [
    ('tbl', ['Loại', 'Dấu hiệu', 'Thường nói về', 'Câu kết hay gặp'], [
      ['✉️ E-mail / 📮 Letter', 'To, From, Subject, Dear…', 'đơn hàng, lịch hẹn, tuyển dụng, phàn nàn', '«Please do not hesitate to contact me.»'],
      ['📝 Memo', 'To: All staff, Re:', 'quy định mới, thay đổi nội bộ', '«Thank you for your cooperation.»'],
      ['📌 Notice / 📢 Announcement', 'tiêu đề in đậm, không có người nhận', 'đóng cửa, sửa chữa, sự kiện', '«We apologize for any inconvenience.»'],
      ['📣 Advertisement', 'tên sản phẩm, giá, ưu đãi', 'giảm giá, khai trương, dịch vụ', '«Call today to …»'],
      ['📰 Article / Press release', 'tên thành phố, ngày ở đầu', 'công ty mở rộng, nhân sự mới', 'trích lời một người (quote)'],
      ['🌐 Web page', 'About us, FAQ, tên mục', 'giới thiệu, hướng dẫn', '«Visit our Web site for details.»'],
    ]),
    ('tip', 'Đọc dòng «Questions 131–134 refer to the following …» trong đề: nó **báo trước loại văn bản**. Thấy «notice» là biết có thông tin đóng cửa, sửa chữa và lời xin lỗi.'),
  ]},
  {'k': 'Cụm câu mẫu', 'h': 'Những câu “đúc sẵn” hay bị đục lỗ', 'b': [
    ('p', 'Văn bản công việc dùng đi dùng lại một số câu. Đề hay đục đúng **một từ** trong các câu này. Thuộc nguyên câu thì chỉ mất 3 giây.'),
    ('chips', [
      ('C1 · mở đầu', 'n', ['I am writing to **inform** you that…', 'Thank you for your **recent** order.', 'Please be **advised** that…', 'On **behalf** of…, I am pleased to…', 'In **response** to your inquiry…']),
      ('C2 · chi tiết', 'a', ['Please find **attached**…', 'As **requested**, …', 'According to our **records**, …', '**Enclosed** is…', 'As **mentioned** earlier, …']),
      ('C3 · yêu cầu', 'd', ['Please **note** that…', 'Be **sure** to…', 'Kindly **submit**…', 'You are **required** to…', 'Please **refer** to…']),
      ('C4 · kết', 'r', ['We **apologize** for any inconvenience.', 'Thank you for your **patience**.', 'Please do not **hesitate** to contact…', 'We look **forward** to **hearing**…', 'Should you have any **questions**, …']),
    ], 'Chữ in đậm là chữ hay bị đục. Để ý «look forward **to** + V-ing», «Should you have…» = «If you have…».'),
    ('note', '«We look forward to **see** you» là sai: «to» ở đây là giới từ nên phải là «**seeing**». Đề rất thích bẫy này.'),
  ]},
 ],
 'tasks': [
  sort('Câu này thuộc phần nào trong 4C?', [('C1 · Chào, lý do', 'n'), ('C2 · Chi tiết', 'a'), ('C3 · Cần bạn làm', 'd'), ('C4 · Cảm ơn, kết', 'r')], [
      ['I am writing to confirm your reservation.', 'Thank you for your recent inquiry.', 'Please be advised that our hours have changed.'],
      ['The room includes a projector and seats 30.', 'The new hours begin on May 1.', 'Lunch will be served at noon.'],
      ['Please reply by Friday.', 'Kindly bring your ID card.', 'Be sure to arrive 15 minutes early.'],
      ['We look forward to seeing you.', 'Thank you for your patience.', 'Feel free to call me with any questions.'],
  ]),
  para('Xếp lại cho thành một e-mail hoàn chỉnh', [
      (['Thank you for your interest in the sales manager position.', 'We have reviewed your application and would like to invite you for an interview.', 'The interview will take place on Tuesday, May 6, at 10 A.M. in our main office.', 'Please call me at 555-0142 to confirm that you can attend.', 'We look forward to meeting you.'], 'C1 → C1 → C2 → C3 → C4'),
      (['Please be advised that the elevators in Building B will be out of service next Monday.', 'Technicians will be performing routine maintenance from 8 A.M. to 5 P.M.', 'During this time, please use the stairs or the elevators in Building A.', 'We apologize for any inconvenience this may cause.'], 'Thông báo: lý do → chi tiết → hướng dẫn → xin lỗi'),
  ]),
  fill('Kéo đúng chữ vào câu mẫu', [
      ('Please find ___ a copy of the revised schedule.', 'attached'),
      ('Please do not ___ to contact me if you need help.', 'hesitate'),
      ('We look forward to ___ from you soon.', 'hearing'),
      ('We apologize for any ___ this may cause.', 'inconvenience'),
      ('Thank you for your ___ while we fix the problem.', 'patience'),
      ('On ___ of the board, I would like to welcome you.', 'behalf'),
  ], ['hear', 'convenience', 'patient', 'attaching']),
  match('Nối loại văn bản với dấu hiệu của nó', [
      ('memo', '«To: All employees · Re: New dress code»'),
      ('advertisement', '«Save 30% this weekend only!»'),
      ('article', '«SEOUL, March 4 — Hanbit Foods announced…»'),
      ('notice', '«ATTENTION RESIDENTS: Water will be shut off…»'),
      ('letter', '«Dear Mr. Owens, … Sincerely, Ana Ruiz»'),
      ('web page', '«About Us · Our Mission · FAQ»'),
  ]),
  flip('Thẻ lật: nói tiếp câu mẫu', [
      ('I am writing to ___ you that…', '«I am writing to **inform** you that…» (thông báo cho bạn rằng)'),
      ('Should you have any ___, …', '«Should you have any **questions**, please call…» = If you have…'),
      ('We look forward to ___ with you.', '«…to **working** with you.» to + V-ing'),
      ('Please be ___ that…', '«Please be **advised** that…» (xin lưu ý rằng)'),
      ('Thank you for your ___. (khi bắt khách chờ)', '«Thank you for your **patience**.»'),
      ('___ is a copy of the contract. (gửi kèm thư giấy)', '«**Enclosed** is a copy…»'),
  ]),
 ],
 'ps': [
  {'kind': 'e-mail', 'head': [('To', 'Laura Pierce'), ('From', 'Customer Service, Haldon Office Supply'), ('Date', 'April 14'), ('Subject', 'Your order #48213')],
   'text': '''Dear Ms. Pierce,

Thank you for your recent order. I am writing to [1] you that the ergonomic chairs you requested are temporarily out of stock. [2]

We expect a new shipment to arrive at our warehouse on April 22. Your chairs will be shipped the [3] day, and you should receive them by April 25.

We apologize for any inconvenience this may cause. If you would prefer to cancel your order, please do not [4] to contact us at 555-0187.

Sincerely,
Martin Okafor''',
   'qs': [
    ('mau', ['inform', 'describe', 'express', 'discuss'], 'Cụm mẫu C1: «I am writing to **inform** you that…». Ba từ còn lại không đi với cấu trúc «___ you that + mệnh đề».'),
    ('chen', ['This model has been very popular since we lowered its price last month.', 'Your payment has been refunded in full.', 'The chairs are available in three different colors.', 'Please visit our store to pick them up today.'],
     'Câu trước nói ghế **hết hàng**; câu chèn giải thích **vì sao** hết (bán chạy sau khi giảm giá). (B) sai vì đơn chưa bị hủy; (C) lạc đề; (D) mâu thuẫn: hết hàng thì không thể đến lấy hôm nay.'),
    ('vung', ['following', 'previous', 'entire', 'total'], 'Hàng về ngày 22, khách nhận trước ngày 25 → ghế được gửi đi **ngày hôm sau** (the following day). «previous» (hôm trước) vô lý vì hàng chưa về.'),
    ('mau', ['hesitate', 'avoid', 'prevent', 'refuse'], 'Cụm mẫu C4: «please do not **hesitate** to contact us» (đừng ngần ngại liên hệ). «avoid/prevent» không đi với «to V».'),
   ],
   'vn': 'Cửa hàng báo ghế khách đặt tạm hết hàng (do bán chạy). Lô mới về 22/4, gửi ngay hôm sau, khách nhận trước 25/4. Muốn hủy thì gọi điện.'},
  {'kind': 'memo', 'head': [('To', 'All employees'), ('From', 'Facilities Department'), ('Date', 'June 2'), ('Re', 'North parking lot')],
   'text': '''Please be [1] that the north parking lot will be closed from Monday, June 9, to Friday, June 13, while it is being repaved. During this period, employees may park in the south lot or at the city garage on Pine Street. [2]

Parking at the city garage normally costs $8 per day. [3], the company will cover this cost for all staff during the closure. Simply show your employee ID card to the attendant when you exit.

[4] questions about this arrangement should be directed to Sung-min Park in Facilities at extension 214.''',
   'qs': [
    ('mau', ['advised', 'advising', 'advice', 'advise'], 'Cụm mẫu «Please be **advised** that…» (xin lưu ý). Sau «be» trong câu bị động cần V3.'),
    ('chen', ['Spaces in the south lot will be available on a first-come, first-served basis.', 'The repaving was completed ahead of schedule.', 'The garage recently raised its daily rate to $10.', 'Employees are reminded to submit their timesheets by Friday.'],
     'Câu trước vừa nêu hai chỗ đỗ thay thế; câu chèn nói thêm về **bãi phía nam** (ai đến trước đỗ trước). (B) sai thì: việc trải nhựa chưa diễn ra. (C) mâu thuẫn với giá $8 ở đoạn sau. (D) lạc đề.'),
    ('noi', ['However', 'Therefore', 'For example', 'Similarly'], 'Bình thường **mất $8** ↔ công ty **trả hộ**: hai ý ngược chiều → **However**.'),
    ('loai', ['Any', 'Every', 'Each', 'Much'], '«questions» là danh từ số nhiều → «Any». «Every/Each» đi với danh từ số ít; «Much» đi với danh từ không đếm được.'),
   ],
   'vn': 'Bãi đỗ phía bắc đóng 9–13/6 để trải nhựa. Nhân viên đỗ ở bãi phía nam hoặc gara thành phố; công ty trả phí gara $8/ngày. Hỏi anh Park, số máy lẻ 214.'},
  {'kind': 'letter', 'head': [('To', 'Mr. Daniel Alvarez, 18 Birch Road, Fairview'), ('Date', 'June 5')],
   'text': '''Dear Mr. Alvarez,

On behalf of Brightline Consulting, I am pleased to [1] you the position of Junior Analyst in our Denver office. Your starting salary will be $52,000 per year, and your first day of work will be Monday, July 1. [2]

Please [3] the enclosed contract and return it to our human resources department by June 20. If you have any questions about the terms, feel free to call me directly at 555-0163.

We look forward to [4] with you.

Sincerely,
Grace Holloway
Director of Human Resources''',
   'qs': [
    ('mau', ['offer', 'apply', 'accept', 'provide'], 'Thư mời nhận việc: «I am pleased to **offer** you the position». «provide» phải là «provide you **with**»; «apply/accept» là việc của ứng viên.'),
    ('chen', ['On that day, you will attend an orientation session with other new employees.', 'We regret that we cannot offer you a position at this time.', 'Thank you for applying for the Senior Manager role.', 'Your interview has been scheduled for next week.'],
     '«On that day» móc vào «Monday, July 1» ngay trước đó. (B) mâu thuẫn: thư đang mời nhận việc. (C) sai vị trí (Junior Analyst). (D) sai trình tự: đã nhận việc thì không còn phỏng vấn.'),
    ('vung', ['sign', 'signal', 'assign', 'design'], '«**sign** the enclosed contract» = ký hợp đồng gửi kèm. Ba từ còn lại trông giống nhưng không hợp nghĩa.'),
    ('mau', ['working', 'work', 'worked', 'works'], '«We look forward **to** + **V-ing**»: «to» là giới từ → «working».'),
   ],
   'vn': 'Thư mời anh Alvarez nhận vị trí Junior Analyst, lương $52.000/năm, đi làm từ 1/7 (có buổi định hướng ngày đó). Ký hợp đồng gửi kèm và gửi lại trước 20/6.'},
 ],
},
# ------------------------------------------------------------------ 2
{
 'no': 2, 'slug': 'thi-theo-ngu-canh', 'bg': '⏳', 'freq': '2–4 câu / đề',
 'title': 'Thì động từ theo ngữ cảnh',
 'short': 'Ngày ghi trên thư là “bây giờ”, manh mối nằm ở câu khác',
 'lead': 'Ở Part 5, câu nào cũng có sẵn «yesterday» hay «next week». Ở Part 6, câu chứa chỗ trống thường không có dấu hiệu gì: cả quá khứ lẫn tương lai đều đúng ngữ pháp. Manh mối nằm ở ngày gửi thư hoặc ở một câu khác.',
 'goal': 'chọn thì nhờ ngày gửi và câu xung quanh',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Ngày ghi trên thư chính là “bây giờ”', 'b': [
    ('timeline', [
      ('Quá khứ đơn', '«The fair **was held** on May 3.»', [('dot', -0.6)], 'Sự việc **trước** ngày gửi, có mốc: «Thank you for attending…», «last week», ngày nhỏ hơn ngày gửi.'),
      ('Hiện tại hoàn thành', '«We **have received** 300 entries.»', [('bar', -0.7, 0), ('ring', 0)], 'Kéo dài tới bây giờ hoặc có kết quả bây giờ: «so far», «since», «recently», «already».'),
      ('Hiện tại đơn', '«The store **opens** at 9 A.M.»', [('bar', -0.9, 0.9)], 'Quy định, lịch cố định, sự thật: giờ mở cửa, chính sách.'),
      ('Tương lai', '«The forum **will be held** in Osaka.»', [('dot', 0.6)], 'Sự việc **sau** ngày gửi: «upcoming», «next», «starting», «is scheduled to», ngày lớn hơn ngày gửi.'),
    ], 'Đặt ngày gửi (Date) vào giữa trục. Mọi mốc thời gian trong thư đều so với điểm này.'),
    ('mnemo', 'Ngày trên đầu thư = BÂY GIỜ', 'Thấy chỗ trống là động từ có 4 thì khác nhau: liếc lên dòng Date trước, rồi tìm một mốc thời gian bất kỳ trong đoạn và so với nó.'),
  ]},
  {'k': 'Vì sao khó hơn Part 5', 'h': 'Câu chứa chỗ trống đứng một mình thì thì nào cũng đúng', 'b': [
    ('ex', '«Date: October 2» … «Thank you for attending the Riverside Business Forum, which ___ on September 28.»', ['took place', 'will take place', 'takes place', 'is taking place'], 0, [
      'Đứng riêng, «which will take place on September 28» cũng đúng ngữ pháp.',
      'Soi lên đầu: thư gửi ngày **2/10** → 28/9 đã qua.',
      'Thêm một manh mối: «Thank you for **attending**» → khách đã dự xong.',
      'Chọn quá khứ: **took place**.']),
    ('lamp', [
      ('📅', 'Dòng Date', 'So ngày trong bài với ngày gửi.'),
      ('🙏', 'Lời cảm ơn', '«Thank you for attending / your purchase» → việc đã xong.'),
      ('🔜', 'Từ chỉ tương lai', '«upcoming, next, starting, will, soon, in the coming weeks».'),
      ('🧾', 'Câu phía sau', 'Câu sau dùng thì nào? «So far, 50 people **have signed up**» → sự kiện chưa diễn ra.'),
    ], 'Không thấy manh mối trong câu, hãy bật lần lượt 4 đèn này.'),
    ('note', 'Đáp án bị động hay chủ động cũng phải xét: «The meeting **will be held**» (họp được tổ chức), không phải «will hold». Và «be scheduled **to**» luôn chỉ tương lai.'),
  ]},
  {'k': 'Dấu hiệu nhanh', 'h': 'Bảng tra từ khoá thời gian hay ra trong Part 6', 'b': [
    ('tbl', ['Từ khoá', 'Thì', 'Ví dụ'], [
      ['last, ago, Thank you for (attending)', 'Quá khứ đơn', '«The workshop **was** a success.»'],
      ['so far, since, recently, already, to date', 'Hiện tại hoàn thành', '«Sales **have increased** since May.»'],
      ['as of now, currently, at the moment', 'Hiện tại tiếp diễn / đơn', '«We **are currently** reviewing…»'],
      ['upcoming, next, starting, soon, once (+ hiện tại)', 'Tương lai', '«The new policy **will take** effect next month.»'],
      ['by the time / by + mốc tương lai', 'Tương lai hoàn thành', '«By June, we **will have opened** five stores.»'],
    ]),
  ]},
 ],
 'tasks': [
  spot('Săn manh mối thời gian (có thể nằm ở câu khác)', [
      S('*Date:* *March* *10.* The training session ___ on *March* *3.* Thank you to everyone who *attended.*', 'Ngày gửi 10/3, buổi học 3/3 đã qua, lại có «attended» → quá khứ (was held).'),
      S('Our new branch ___ next month. *So* *far,* we *have* *hired* 12 staff for it.', '«So far … have hired» cho thấy chi nhánh chưa mở → tương lai (will open).'),
      S('The museum ___ closed *since* *January* for repairs.', '«since January» → hiện tại hoàn thành (has been closed).'),
      S('Registration for the *upcoming* conference ___ on Monday.', '«upcoming» (sắp tới) → tương lai (will open / opens).'),
  ]),
  speed('Thử thách: manh mối chỉ thì nào?', [('Quá khứ', 'v'), ('Hiện tại hoàn thành', 'a'), ('Tương lai', 'n')], [
      ['Thank you for attending…', 'last quarter', 'two weeks ago', 'Date: May 9 · event on May 2', 'yesterday\'s meeting', 'in 2019'],
      ['so far', 'since the merger', 'to date', 'recently', 'already', 'over the past year'],
      ['upcoming', 'starting next Monday', 'in the coming weeks', 'is scheduled to', 'Date: May 9 · event on May 20', 'soon'],
  ], secs=45),
  fill('Kéo đúng thì vào câu (ngày gửi: 12/9)', [
      ('Thank you for visiting our booth at the trade show, which ___ on September 5.', 'ended'),
      ('Since it opened, the café ___ more than 2,000 customers.', 'has served'),
      ('Our next workshop ___ on October 1.', 'will begin'),
      ('The store ___ at 9 A.M. every day except Sunday.', 'opens'),
      ('By the end of this year, we ___ three new offices.', 'will have opened'),
  ], ['will end', 'served', 'began', 'is opening']),
  insert('Chèn câu theo trình tự thời gian', [
      (['Thank you for attending our product launch on Tuesday.', 'We hope you enjoyed the demonstration.', 'As a token of our thanks, we have attached a 15% discount code.'], 1,
       'Over 300 guests joined us for the event.', 'Câu chèn ở thì quá khứ, nói về sự kiện vừa xong → đặt sau lời cảm ơn, trước «We hope you enjoyed…».'),
      (['The Greenway Hotel will reopen on May 1 after a six-month renovation.', 'All 120 rooms now feature new furniture.', 'To celebrate, we are offering 20% off all stays in May.'], 1,
       'During this time, workers replaced the roof and upgraded every guest room.', '«During this time» móc vào «six-month renovation» ở câu trước.'),
  ]),
 ],
 'ps': [
  {'kind': 'e-mail', 'head': [('To', 'Kenji Tanaka'), ('From', 'Riverside Business Forum'), ('Date', 'October 2'), ('Subject', 'Thank you')],
   'text': '''Dear Mr. Tanaka,

Thank you for attending the Riverside Business Forum, which [1] on September 28. We hope you found the sessions useful and enjoyed meeting other professionals in your field.

We are pleased to announce that next year's forum [2] in Osaka from September 15 to 17. [3]

Registration will open in March, and those who sign up before April 30 will receive a 20 percent [4] on the regular fee.

Best regards,
The Forum Team''',
   'qs': [
    ('thi', ['took place', 'will take place', 'takes place', 'is taking place'], 'Thư gửi 2/10, diễn đàn 28/9 đã qua; lại có «Thank you for attending» → quá khứ **took place**.'),
    ('thi', ['will be held', 'was held', 'has been held', 'had been held'], '«next year\'s forum» → tương lai; diễn đàn **được tổ chức** → bị động **will be held**.'),
    ('chen', ['Details about speakers and hotel rates will be posted on our Web site in the coming months.', 'Unfortunately, this year\'s forum was canceled due to low registration.', 'We look forward to seeing you at this year\'s forum next week.', 'Your payment for the September forum is now overdue.'],
     'Câu chèn nói thêm về **forum năm sau** (thông tin sẽ đăng dần). (B) mâu thuẫn: ông Tanaka vừa dự forum. (C) sai thời gian: forum năm nay đã xong. (D) không liên quan tới lời cảm ơn.'),
    ('vung', ['discount', 'increase', 'deposit', 'refund'], 'Đăng ký sớm thì được **giảm** 20% phí → discount. «increase» ngược nghĩa; «refund» là hoàn tiền sau khi đã trả.'),
   ],
   'vn': 'Cảm ơn ông Tanaka đã dự diễn đàn ngày 28/9. Diễn đàn năm sau ở Osaka 15–17/9, thông tin diễn giả và khách sạn sẽ đăng dần. Đăng ký mở tháng 3, ai đăng ký trước 30/4 được giảm 20%.'},
  {'kind': 'notice', 'title': 'Westfield Public Library · Second-Floor Renovation', 'head': [('Posted', 'May 2')],
   'text': '''The Westfield Public Library [1] renovations to its second floor since February. The work [2] by the end of this month. Until then, the reading room and the computer lab will remain closed.

[3] the work is finished, the second floor will include a new children's area, twelve private study rooms, and additional seating near the windows. [4]

We thank you for your patience during this project.''',
   'qs': [
    ('thi', ['has been undergoing', 'undergoes', 'will undergo', 'underwent'], '«since February» → hiện tại hoàn thành (tiếp diễn): việc sửa đã bắt đầu và **vẫn đang** diễn ra (câu sau: «Until then… will remain closed»).'),
    ('thi', ['is expected to be completed', 'was completed', 'has completed', 'completing'], '«by the end of this month» là mốc tương lai, và phòng đọc vẫn đang đóng → chưa xong. «The work» được hoàn thành → bị động.'),
    ('noi', ['Once', 'Despite', 'Unless', 'Whereas'], 'Hai vế: **khi** sửa xong → tầng 2 có khu thiếu nhi mới. «Once» = một khi. «Despite» không đi với mệnh đề; «Unless» (trừ khi) sai nghĩa.'),
    ('chen', ['Study rooms may be reserved online beginning next month.', 'The children\'s area was very popular last year.', 'Thank you for attending the reopening ceremony.', 'Overdue fines have been eliminated at all branches.'],
     'Câu trước vừa nhắc «twelve private study rooms»; câu chèn nói cách **đặt phòng học** đó. (B) sai: khu thiếu nhi là **mới**. (C) sai thời gian: chưa mở lại. (D) lạc đề.'),
   ],
   'vn': 'Thư viện đang sửa tầng 2 từ tháng 2, dự kiến xong cuối tháng này; phòng đọc và phòng máy tạm đóng. Sửa xong sẽ có khu thiếu nhi, 12 phòng học riêng (đặt online từ tháng sau) và thêm chỗ ngồi.'},
  {'kind': 'e-mail', 'head': [('To', 'Marketing team'), ('From', 'Olivia Chen'), ('Date', 'January 10'), ('Subject', 'TaskFlow training')],
   'text': '''Hi team,

As you know, we [1] to a new project management program, TaskFlow, last week. So far, most of you [2] it without any problems. However, a few people have reported difficulty with the shared calendar feature.

To help, Rachel Kim from the IT department [3] a short training session this Thursday at 3 P.M. in Conference Room B. The session will last about 45 minutes. [4]

Thanks,
Olivia''',
   'qs': [
    ('thi', ['switched', 'will switch', 'are switching', 'have been switching'], '«last week» → quá khứ đơn **switched**.'),
    ('thi', ['have used', 'will use', 'were used', 'are used to'], '«So far» (tính đến giờ) → hiện tại hoàn thành **have used**.'),
    ('thi', ['will lead', 'led', 'has led', 'had led'], '«this Thursday» là sau ngày gửi, và đoạn sau «The session **will** last» → tương lai **will lead**.'),
    ('chen', ['Please let me know by Wednesday if you plan to attend.', 'Thank you all for attending yesterday\'s session.', 'The old program will be installed again next month.', 'Rachel joined the company as an intern ten years ago.'],
     'Đây là phần C3 “Cần bạn làm”: báo lại trước thứ Tư nếu đi. (B) sai thời gian: buổi học là thứ Năm tới. (C) vô lý. (D) lạc đề.'),
   ],
   'vn': 'Tuần trước nhóm chuyển sang phần mềm TaskFlow; đa số dùng ổn nhưng vài người gặp khó ở lịch chung. Rachel Kim (IT) sẽ hướng dẫn chiều thứ Năm, 45 phút; ai đi thì báo trước thứ Tư.'},
 ],
},
]
