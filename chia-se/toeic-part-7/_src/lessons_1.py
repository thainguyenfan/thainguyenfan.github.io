from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 1
{
 'no': 1, 'slug': 'muc-dich-va-y-chinh', 'bg': '🎯', 'freq': '8–10 câu / đề',
 'title': 'Mục đích và ý chính',
 'short': 'Why was … written? What is … mainly about? Nhìn phần đầu',
 'lead': 'Câu hỏi đầu tiên của gần như mọi bộ đọc là “Văn bản này viết ra để làm gì?”. Câu trả lời thường nằm ở 1–2 câu đầu, nhưng được nói lại bằng một động từ khác: announce, request, confirm, apologize…',
 'goal': 'đổi câu mở đầu thành một động từ mục đích',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Mục đích nằm ở cửa ra vào', 'b': [
    ('doc', 'e-mail', '✉️', ['**Subject:** Problem with order #2291'], [
      ('Cửa vào · 80% đáp án ở đây', '«I am writing because the printer I received on May 3 does not turn on.» → mục đích: **to report a problem**', '#DC2626'),
      ('Thân bài', '«I have tried two different power cables…» → chi tiết, ít khi là mục đích', '#64748B'),
      ('Cửa ra · 20% còn lại', '«**Please send a replacement** as soon as possible.» → đôi khi mục đích thật nằm ở lời yêu cầu cuối', '#2563EB'),
    ], 'Đọc **tiêu đề + câu đầu**. Nếu câu đầu chỉ là chào hỏi («Thank you for…», «I hope you are well»), mục đích nằm ở câu kế tiếp hoặc ở lời yêu cầu cuối thư.'),
    ('mnemo', 'Câu đầu → một động từ', 'Tập tóm câu đầu thành “to + động từ”: «Our store will open a new branch…» → **to announce**. «Could you send me…» → **to request**. «This is to remind you…» → **to remind**.'),
  ]},
  {'k': 'Từ điển mục đích', 'h': 'Câu mở đầu nào ứng với động từ nào', 'b': [
    ('tbl', ['Câu mở đầu trong bài', 'Đáp án hay viết'], [
      ['«I am pleased to inform you… / We are excited to announce…»', 'To **announce** / **introduce** something'],
      ['«Could you… / I would like to ask… / Please send…»', 'To **request** information / assistance'],
      ['«This is to confirm… / As we discussed…»', 'To **confirm** an arrangement'],
      ['«Unfortunately… / I was disappointed…»', 'To **complain** / report a problem'],
      ['«We apologize for…»', 'To **apologize** for an error'],
      ['«This is a reminder… / Don\'t forget…»', 'To **remind** of a deadline'],
      ['«I am interested in the position…»', 'To **apply** for a job'],
      ['«Thank you for… We would like to invite you…»', 'To **invite** to an event'],
    ]),
    ('note', 'Bẫy hay gặp: đáp án nhắc tới **một chi tiết có thật** trong bài nhưng không phải mục đích chính. Ví dụ thư xin lỗi có nhắc phiếu giảm giá; đáp án “To offer a discount” nghe đúng nhưng mục đích chính là **xin lỗi**.'),
  ]},
  {'k': 'Ý chính bài báo', 'h': '“What is the article mainly about?”: đọc tiêu đề và đoạn đầu', 'b': [
    ('formula', [
      ('Bài báo TOEIC hầu như luôn có dạng', [('Tiêu đề', 'tóm tắt', 'n'), '+', ('Đoạn 1', 'ai làm gì, ở đâu', 'v'), '+', ('Đoạn sau', 'chi tiết, trích lời', 'x')]),
    ], 'Đáp án ý chính phải **đủ rộng** để bao cả bài, nhưng **không quá rộng** tới mức nói chuyện ngoài bài.'),
    ('tip', 'Loại đáp án quá hẹp (chỉ đúng với một đoạn) và quá rộng (“The history of the food industry” trong bài nói về một quán ăn).'),
  ]},
 ],
 'tasks': [
  match('Nối câu mở đầu với mục đích', [
      ('«This is to confirm your reservation for June 3.»', 'to confirm'),
      ('«We are excited to announce our new location.»', 'to announce'),
      ('«Could you send me a copy of the contract?»', 'to request'),
      ('«I was disappointed with the service I received.»', 'to complain'),
      ('«Please remember that reports are due Friday.»', 'to remind'),
      ('«We are sorry that your order arrived late.»', 'to apologize'),
  ]),
  speed('Thử thách: câu đầu này nhằm mục đích gì?', [('announce', 'n'), ('request', 'v'), ('complain', 'a'), ('remind', 'd')], [
      ['Hollis Bank will open a branch downtown.', 'We have hired a new head chef.', 'Our app now has a dark mode.', 'Ms. Lee has been promoted to director.'],
      ['Could you send me your price list?', 'I would like to know if the room is free.', 'Please let me know your availability.', 'Would it be possible to extend the deadline?'],
      ['The heater in my room did not work.', 'My order arrived damaged.', 'I was charged twice for one meal.', 'Nobody answered the support line.'],
      ['Timesheets are due by Friday.', 'Your membership expires next week.', 'Don\'t forget the meeting at 3 P.M.', 'This is a reminder about your appointment.'],
  ], secs=50),
  sort('Đáp án này rộng vừa, quá hẹp hay quá rộng? (bài: một quán cà phê mở thêm chi nhánh thứ hai)', [('Vừa (đúng ý chính)', 'a'), ('Quá hẹp', 'd'), ('Quá rộng', 'v')], [
      ['A local café\'s expansion', 'A business opening a second location'],
      ['The café\'s new menu item', 'The owner\'s first job', 'The price of a latte'],
      ['The coffee industry in Asia', 'How to start a business', 'Trends in city restaurants'],
  ]),
  flip('Thẻ lật: tóm câu đầu thành mục đích', [
      ('«I am interested in the sales assistant position advertised on your Web site.»', '**To apply for a job**'),
      ('«Thank you for your order. Unfortunately, the item is out of stock.»', '**To report a delay / problem with an order** (không phải “to thank”)'),
      ('«As we discussed on the phone, the delivery will be on Tuesday.»', '**To confirm** a delivery date'),
      ('«We would be honored if you could speak at our annual dinner.»', '**To invite** someone to speak'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'e-mail', 'head': [('To', 'customer.care@brightmart.com'), ('From', 'Ines Duarte'), ('Date', 'May 6'), ('Subject', 'Order #2291')],
     'text': '''Dear Customer Care,

I am writing because the printer I received from your online store on May 3 does not turn on. I have tried two different power cables and three outlets in my apartment, but nothing has worked.

I bought this printer specifically for my home office, and I need it for a project that is due next week. Could you please send me a replacement as soon as possible? I would prefer an exchange to a refund.

I have attached a photo of the receipt and the product's serial number.

Thank you,
Ines Duarte'''}],
   'qs': [
    ('muc', 'Why did Ms. Duarte write the e-mail?', ['To report a defective product', 'To request a refund', 'To ask about a delivery date', 'To complain about a late shipment'],
     'Câu đầu: máy in **không bật được** → báo sản phẩm lỗi (defective). (B) bẫy: bà nói rõ thích **đổi** hơn hoàn tiền. (C), (D): hàng đã tới ngày 3/5.', 'the printer I received from your online store on May 3 does not turn on'),
    ('chi', 'What does Ms. Duarte say she has already done?', ['Tested the printer with different power sources', 'Taken the printer to a repair shop', 'Called the customer care line', 'Ordered a second printer'],
     '«tried two different power cables and three outlets» được nói lại thành «tested… with different power sources». Đáp án đúng **đổi chữ**, không lặp lại «cables», «outlets».', 'I have tried two different power cables and three outlets'),
    ('suy', 'What is suggested about Ms. Duarte?', ['She works from home.', 'She owns a printing company.', 'She has bought from the store many times.', 'She will move to a new apartment.'],
     '«for my home office» → bà làm việc ở nhà. Các đáp án khác không có căn cứ.', 'for my home office'),
   ],
   'vn': 'Chị Duarte nhận máy in ngày 3/5 nhưng máy không bật được dù đã thử dây và ổ cắm khác. Chị cần máy cho dự án tuần sau, xin đổi máy mới (không muốn hoàn tiền), gửi kèm ảnh hoá đơn và số seri.'},
  {'docs': [{'kind': 'article', 'title': 'Bakery Brings Fresh Life to Old Fire Station', 'head': [],
     'text': '''MILFORD, April 2 — For nearly thirty years, the old fire station on Elm Street stood empty. Next month, it will open its doors again, this time as the second location of Rosa's Bakery.

Owner Rosa Delgado, who opened her first shop on Main Street in 2016, bought the building last year. "People kept asking me to open somewhere closer to the university," she said. "When I saw this building, I knew it was perfect."

The renovation kept many original features, including the large red doors and the brass pole, which now stands in the middle of the dining area. The new bakery will seat 40 customers and will stay open until 9 P.M., three hours later than the Main Street shop.

Ms. Delgado plans to hire twelve new employees. Applications can be submitted at either location.'''}],
   'qs': [
    ('muc', 'What is the article mainly about?', ['A business opening an additional location', 'The history of a city\'s fire department', 'A university\'s new dining area', 'The renovation of Main Street'],
     'Tiêu đề và đoạn đầu: tiệm bánh mở **chi nhánh thứ hai** trong trạm cứu hoả cũ. (B) quá rộng và lạc. (C), (D) chỉ là chi tiết sai lệch.', 'this time as the second location of Rosa\'s Bakery'),
    ('chi', 'Why did Ms. Delgado choose the new location?', ['Customers wanted a shop near the university.', 'The rent on Main Street was too high.', 'The fire station was offered for free.', 'She wanted to close the Main Street shop.'],
     '«People kept asking me to open somewhere closer to the university» → khách muốn có tiệm gần trường đại học.', 'People kept asking me to open somewhere closer to the university'),
    ('dong', 'In paragraph 3, the word "features" is closest in meaning to', ['parts', 'articles', 'faces', 'shows'],
     '«kept many original **features**, including the large red doors and the brass pole» → những **bộ phận, chi tiết** của toà nhà = parts. «articles» là nghĩa “bài báo nổi bật”, sai ngữ cảnh.', 'The renovation kept many original features'),
    ('chi', 'How late will the new bakery be open?', ['Until 9 P.M.', 'Until 6 P.M.', 'Until 3 P.M.', 'Until midnight'],
     '«will stay open until 9 P.M., three hours later than the Main Street shop» → 9 giờ tối. Bẫy (B): 6 P.M. là giờ đóng của tiệm cũ.', 'will stay open until 9 P.M.'),
   ],
   'vn': 'Trạm cứu hoả cũ bỏ trống 30 năm sẽ thành chi nhánh thứ hai của tiệm bánh Rosa\'s, gần trường đại học theo yêu cầu của khách. Giữ cửa đỏ và cột đồng nguyên bản, 40 chỗ, mở tới 9 giờ tối, tuyển 12 người.'},
  {'docs': [{'kind': 'notice', 'title': 'To All Gym Members', 'head': [('Posted', 'August 20')],
     'text': '''Thank you for being a member of Coastline Fitness. We are writing to let you know about a change to our class schedule.

Beginning September 1, all evening yoga classes will move from Studio A to Studio C on the second floor. Studio C is larger and has new heating and cooling equipment, so we will be able to welcome up to 30 participants per class instead of 20.

Class times will remain the same. Members who have already reserved a spot do not need to book again.

Questions may be directed to the front desk or sent to info@coastlinefit.com.'''}],
   'qs': [
    ('muc', 'Why was the notice posted?', ['To announce that some classes will change rooms', 'To introduce a new yoga instructor', 'To announce a change in class times', 'To invite members to a grand opening'],
     'Câu đầu chỉ là cảm ơn; mục đích ở câu thứ hai: thay đổi lịch → lớp yoga buổi tối **chuyển phòng**. (C) bẫy: giờ học **giữ nguyên**.', 'all evening yoga classes will move from Studio A to Studio C'),
    ('not', 'What is NOT mentioned about Studio C?', ['It has a sound system.', 'It is on the second floor.', 'It is bigger than Studio A.', 'It has new heating and cooling equipment.'],
     'Bài nói tầng 2 (B), rộng hơn (C), có máy sưởi/làm mát mới (D). **Không nhắc** hệ thống âm thanh → (A).', ['on the second floor', 'Studio C is larger and has new heating and cooling equipment']),
    ('chi', 'What are members with reservations told?', ['They do not have to make a new booking.', 'They must contact the front desk.', 'They will be charged an extra fee.', 'They should arrive ten minutes early.'],
     '«do not need to book again» = «do not have to make a new booking». Paraphrase điển hình.', 'Members who have already reserved a spot do not need to book again.'),
   ],
   'vn': 'Từ 1/9 các lớp yoga buổi tối chuyển từ phòng A sang phòng C tầng 2 (rộng hơn, máy sưởi/làm mát mới, nhận 30 người thay vì 20). Giờ học giữ nguyên, ai đã đặt chỗ không cần đặt lại.'},
 ],
},
# ------------------------------------------------------------------ 2
{
 'no': 2, 'slug': 'chi-tiet-va-paraphrase', 'bg': 'A=A′', 'freq': '15–20 câu / đề',
 'title': 'Chi tiết và paraphrase',
 'short': 'Quét từ khoá, đọc kỹ câu đó; đáp án đúng nói lại bằng chữ khác',
 'lead': 'Câu hỏi chi tiết chiếm nhiều nhất Part 7: When, Where, How much, What does X ask for… Cách làm: lấy từ khoá trong câu hỏi, quét tìm nó (hoặc từ đồng nghĩa) trong bài, đọc kỹ đúng câu đó. Đáp án đúng gần như luôn được diễn đạt lại.',
 'goal': 'quét nhanh và nhận ra paraphrase',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Đáp án đúng không mặc lại áo cũ', 'b': [
    ('pair', ('👔', 'Câu trong bài', 'áo gốc', '«The meeting has been **pushed back** to **Thursday**.»'), ('🧥', 'Đáp án đúng', 'áo mới, cùng người', '«The meeting was **postponed**.»'), 'Cùng một ý, khác chữ. Đáp án nào **chép y nguyên** nhiều chữ trong bài thì cảnh giác: rất hay là bẫy đặt cạnh câu đúng.'),
    ('mnemo', 'Từ khoá dẫn đường, từ đồng nghĩa trả lời', 'Từ khoá trong câu hỏi (tên, số, ngày) thường xuất hiện **nguyên văn** trong bài, giúp bạn tìm chỗ. Còn đáp án thì **đổi chữ**.'),
  ]},
  {'k': 'Bảng đổi áo', 'h': 'Những cặp paraphrase hay gặp nhất', 'b': [
    ('tbl', ['Trong bài', 'Trong đáp án'], [
      ['pushed back, moved to a later date', 'postponed, rescheduled'],
      ['free of charge, at no cost, complimentary', 'free'],
      ['send us your résumé', 'submit an application'],
      ['a 20 percent reduction', 'a discount'],
      ['call, e-mail, stop by', 'contact'],
      ['new hire, recently joined', 'a new employee'],
      ['out of stock, sold out', 'unavailable'],
      ['the shuttle, the train, the bus', 'public transportation'],
      ['laptops, printers, monitors', 'office equipment / electronics'],
    ]),
    ('note', 'Đề hay “nâng cấp” từ cụ thể lên **từ chung**: bài nói «printers and laptops», đáp án nói «equipment». Hãy luyện nhìn ra nhóm chung của một danh sách.'),
  ]},
  {'k': 'Bảng biểu', 'h': 'Hoá đơn, lịch, bảng giá: đọc theo hàng và cột', 'b': [
    ('p', 'Với văn bản dạng bảng, câu hỏi gần như luôn nhắm vào **dòng ghi chú** hoặc **ô khác thường**: một ô có dấu *, một dòng “discount”, một mục ghi “canceled”.'),
    ('tip', 'Đọc dòng tiêu đề cột trước, rồi nhảy thẳng tới hàng chứa từ khoá. Đừng đọc bảng từ trên xuống dưới như đọc văn.'),
  ]},
 ],
 'tasks': [
  match('Nối câu trong bài với cách đáp án nói lại', [
      ('«The event has been pushed back a week.»', 'The event was postponed.'),
      ('«Admission is complimentary.»', 'There is no entry fee.'),
      ('«Please forward your CV to Ms. Ito.»', 'Send an application to Ms. Ito.'),
      ('«The blue model is sold out.»', 'One item is unavailable.'),
      ('«Stop by the front desk.»', 'Visit the reception area.'),
      ('«Laptops, tablets and phones»', 'Electronic devices'),
  ]),
  speed('Thử thách: hai câu có cùng ý không?', [('Cùng ý', 'a'), ('Khác ý', 'v')], [
      ['sold out ≈ unavailable', 'at no cost ≈ free', 'relocate ≈ move', 'reimburse ≈ pay back', 'expand ≈ grow', 'reschedule ≈ change the date'],
      ['postponed ≈ canceled', 'by Friday ≈ after Friday', 'discount ≈ refund', 'hire ≈ fire', 'decline ≈ accept', 'renovate ≈ relocate'],
  ], secs=40),
  spot('Bấm vào từ khoá nên dùng để quét bài', [
      S('*When* will the *new* *menu* be available?', 'Quét «menu» và tìm mốc thời gian quanh nó.'),
      S('How much is the *fee* for *late* *registration*?', 'Quét «late registration» và con số tiền gần nó.'),
      S('What does *Mr.* *Okada* ask *Ms.* *Brown* to do?', 'Quét tên «Okada», rồi tìm lời yêu cầu: please, could you…'),
      S('Where will the *workshop* be *held*?', 'Quét «workshop», tìm tên địa điểm.'),
  ], hint='Bấm vào những từ bạn sẽ mang theo để dò tìm trong bài.'),
  flip('Thẻ lật: đáp án sẽ nói lại thế nào?', [
      ('Bài: «Our office will move to 50 Park Avenue.»', 'Đáp án: «The company is **relocating**.»'),
      ('Bài: «You will receive 15% off your next purchase.»', 'Đáp án: «A **discount** on a future order.»'),
      ('Bài: «Please bring a photo ID.»', 'Đáp án: «Bring **identification**.»'),
      ('Bài: «The shuttle runs every 20 minutes.»', 'Đáp án: «**Transportation** is provided frequently.»'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'invoice', 'title': 'Greenway Office Supply · Invoice #7730', 'head': [('Customer', 'Pell & Hart Law Firm'), ('Date', 'March 14')],
     'text': '''| Item | Quantity | Unit price | Total |
| Printer paper (box) | 10 | $32.00 | $320.00 |
| Black ink cartridge | 6 | $45.00 | $270.00 |
| Desk lamp (model DL-2) | 4 | $28.00 | $112.00 |
| Delivery | 1 | $0.00 | $0.00 |
| Loyalty discount (10%) | | | –$70.20 |
| **Amount due** | | | **$631.80** |

Note: Delivery is free for orders over $500. One desk lamp is currently out of stock and will be sent separately by March 21. Payment is due within 30 days.'''}],
   'qs': [
    ('chi', 'Why was the customer not charged for delivery?', ['The order exceeded a certain amount.', 'The customer has a special contract.', 'The items were picked up in person.', 'The delivery was late.'],
     '«Delivery is free for orders over $500» → đơn **vượt một mức tiền nhất định**. Paraphrase: over $500 → exceeded a certain amount.', 'Delivery is free for orders over $500.'),
    ('chi', 'What is indicated about one of the items?', ['It will arrive at a later date.', 'It was damaged during shipping.', 'It was replaced with a different model.', 'It has been discontinued.'],
     '«out of stock and will be sent separately by March 21» → sẽ tới **sau**. Bẫy (D): hết hàng tạm thời chứ không ngừng sản xuất.', 'One desk lamp is currently out of stock and will be sent separately by March 21.'),
    ('suy', 'What is suggested about Pell & Hart Law Firm?', ['It has ordered from Greenway before.', 'It recently opened a new office.', 'It paid for the order in advance.', 'It ordered more lamps than paper.'],
     'Có dòng «**Loyalty** discount» → giảm giá cho khách quen → đã mua ở đây trước. (C) mâu thuẫn: «Payment is due within 30 days». (D) sai: 4 đèn, 10 hộp giấy.', 'Loyalty discount (10%)'),
   ],
   'vn': 'Hoá đơn văn phòng phẩm cho công ty luật Pell & Hart: giấy, mực, đèn bàn; miễn phí giao vì đơn trên $500, giảm 10% khách quen. Một đèn tạm hết hàng, gửi sau trước 21/3. Thanh toán trong 30 ngày.'},
  {'docs': [{'kind': 'schedule', 'title': 'Northfield Marketing Conference · Day 2 · Saturday, October 11', 'head': [],
     'text': '''| Time | Session | Room |
| 8:30 A.M. | Registration and coffee | Main Lobby |
| 9:00 A.M. | Keynote: The Future of Online Advertising (Dana Whitfield) | Hall A |
| 10:30 A.M. | Workshop: Writing for Social Media (Kevin Osei) | Room 204 |
| 12:00 P.M. | Lunch (provided for all registered attendees) | Garden Terrace |
| 1:30 P.M. | Panel: Small Business Branding* | Hall A |
| 3:00 P.M. | Closing remarks | Hall A |

*The panel was originally scheduled for Room 108 but has been moved to Hall A because of high demand. Attendees must bring their name badges to every session.'''}],
   'qs': [
    ('chi', 'Who will lead a session on writing for social media?', ['Kevin Osei', 'Dana Whitfield', 'A panel of business owners', 'The conference organizer'],
     'Hàng 10:30: «Workshop: Writing for Social Media (Kevin Osei)».', 'Workshop: Writing for Social Media (Kevin Osei)'),
    ('chi', 'Why was a session moved to a different room?', ['Many people want to attend it.', 'Room 108 is being repaired.', 'The speaker requested a larger stage.', 'It was combined with another session.'],
     '«because of high demand» → **nhiều người muốn dự**. Đáp án đổi áo hoàn toàn.', 'because of high demand'),
    ('chi', 'What are attendees required to do?', ['Wear identification at sessions', 'Register for lunch in advance', 'Arrive before 8:30 A.M.', 'Sign up for the workshop online'],
     '«must bring their name badges to every session» → mang **thẻ tên** (identification). (B) sai: bữa trưa có sẵn cho mọi người đã đăng ký.', 'Attendees must bring their name badges to every session.'),
   ],
   'vn': 'Lịch ngày 2 hội nghị marketing: đăng ký 8:30, bài chính 9:00, workshop viết cho mạng xã hội 10:30 (Kevin Osei), ăn trưa 12:00, toạ đàm 1:30 chuyển sang Hall A vì đông người, bế mạc 3:00. Phải mang thẻ tên.'},
  {'docs': [{'kind': 'e-mail', 'head': [('To', 'Tomás Ibarra'), ('From', 'Hyun-woo Lim'), ('Date', 'June 9'), ('Subject', 'Next week\'s client visit')],
     'text': '''Hi Tomás,

Thanks for agreeing to show the clients from Delmar Foods around our factory next Wednesday. Their flight lands at 9:15 A.M., so they should arrive by around 10:30.

The tour should take about an hour. After that, I have reserved a table for five at Luca's Kitchen. Please note that one of the visitors, Ms. Park, does not eat meat, so I asked the restaurant to prepare a vegetarian dish for her.

Could you also bring twenty copies of our new product catalog? The ones from last year have the old prices.

Best,
Hyun-woo'''}],
   'qs': [
    ('chi', 'What is Mr. Ibarra asked to do next Wednesday?', ['Give visitors a tour', 'Pick up clients at the airport', 'Cook lunch for a group', 'Prepare a sales presentation'],
     '«show the clients… around our factory» = dẫn khách **tham quan**. (B) bẫy: có nhắc chuyến bay nhưng không ai nhờ ra sân bay.', 'show the clients from Delmar Foods around our factory'),
    ('chi', 'What has Mr. Lim already done?', ['Made a special meal request', 'Printed new catalogs', 'Booked a hotel for the visitors', 'Changed the tour time'],
     '«I asked the restaurant to prepare a vegetarian dish» → đã **yêu cầu món đặc biệt**. (B) là việc ông nhờ Tomás làm.', 'I asked the restaurant to prepare a vegetarian dish for her'),
    ('suy', 'Why does Mr. Lim mention last year\'s catalogs?', ['They contain outdated information.', 'They are more popular with clients.', 'There are not enough copies left.', 'They were designed by Ms. Park.'],
     '«have the old prices» → thông tin **lỗi thời** (outdated).', 'The ones from last year have the old prices.'),
   ],
   'vn': 'Anh Lim nhờ Tomás dẫn khách Delmar Foods tham quan nhà máy thứ Tư tới (khoảng 10:30), sau đó ăn trưa ở Luca\'s Kitchen (đã đặt món chay cho cô Park), và mang 20 cuốn catalog mới vì bản cũ ghi giá cũ.'},
 ],
},
]
