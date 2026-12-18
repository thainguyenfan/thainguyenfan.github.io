from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 7
{
 'no': 7, 'slug': 'vi-tri-chen-cau', 'bg': '[1]–[4]', 'freq': '2 câu / đề',
 'title': 'Chọn vị trí [1]–[4] để chèn câu',
 'short': 'Tìm “móc” trong câu cho sẵn, rồi tìm chỗ nó móc vào',
 'lead': 'Câu hỏi đưa sẵn một câu và hỏi nó thuộc vị trí nào trong bốn vị trí [1], [2], [3], [4] của bài. Khác Part 6: ở đây bạn có câu, phải đi tìm chỗ. Bí quyết vẫn là “móc nối”: câu cho sẵn luôn có một chữ bám vào câu đứng trước nó.',
 'goal': 'dùng móc nối để tìm đúng vị trí',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Câu cho sẵn là một mảnh ghép có “gai”', 'b': [
    ('chain', [
      ('s', '«Bayside Library has added a new collection of **audiobooks**. [1]»'),
      ('l', '«They» cần một danh từ số nhiều ngay trước nó'),
      ('q', '«**They** can be borrowed for up to three weeks.» → đặt ở [1]'),
      ('l', 'câu sau tiếp tục được: cách mượn'),
      ('s', '«Members can download them using the library\'s app. [2]»'),
    ], 'Câu cho sẵn có “gai” là «They». Gai đó chỉ cắm vừa vào chỗ ngay sau một danh từ số nhiều phù hợp.', 'Mảnh ghép và cái gai'),
    ('mnemo', 'Gạch gai trước, đi tìm lỗ sau', 'Bước 1: gạch chân móc trong câu cho sẵn (this, they, also, however, the + N, such…). Bước 2: soi các câu ngay trước [1], [2], [3], [4], xem câu nào có thứ để móc vào.'),
  ]},
  {'k': 'Các loại gai', 'h': 'Gai trong câu cho sẵn → câu trước cần có gì', 'b': [
    ('tbl', ['Gai', 'Câu trước [n] phải có'], [
      ['They / These + N', 'danh từ số nhiều tương ứng'],
      ['This / That + N', 'một sự việc, thay đổi, sản phẩm số ít'],
      ['However / Nevertheless', 'một ý ngược lại'],
      ['As a result / Therefore', 'nguyên nhân'],
      ['In addition / also / another', 'một ý cùng loại đứng trước'],
      ['For example', 'một ý chung cần ví dụ'],
      ['the + danh từ', 'danh từ đó đã được nhắc (lần đầu dùng a/an)'],
      ['Tên riêng + chức danh lần đầu («Ms. Ito, our new director»)', 'vị trí **đầu tiên** người đó được nhắc'],
    ]),
    ('note', 'Nếu câu cho sẵn **giới thiệu đầy đủ** một người («Mr. Okafor, who joined us in 2019…») thì nó phải đứng **trước** những chỗ chỉ gọi «Mr. Okafor» hay «he».'),
    ('tip', 'Làm câu vị trí **sau cùng** trong bộ: lúc đó bạn đã đọc kỹ bài để trả lời các câu khác.'),
  ]},
 ],
 'tasks': [
  spot('Gạch “gai” trong câu cho sẵn', [
      S('*These* *workshops* are free for all members.', '«These workshops» → câu trước phải nhắc tới các buổi workshop.'),
      S('*As* *a* *result,* the opening was delayed by two weeks.', '«As a result» → câu trước là nguyên nhân gây chậm.'),
      S('She will *also* lead the marketing team.', '«also» → câu trước đã nêu một việc khác của cô ấy.'),
      S('*The* *new* *system* will save us 10 hours a week.', '«The new system» → hệ thống mới đã được nhắc trước đó.'),
  ], hint='Bấm vào mọi chữ làm “gai” bám vào câu trước.'),
  insert('Kéo câu cho sẵn vào đúng vị trí', [
      (['Bayside Library has added a collection of 500 audiobooks.', 'Members can download them using the library app.', 'The library also plans to add e-magazines next year.'], 1,
       'They can be borrowed for up to three weeks.', '«They» = audiobooks; câu sau «download them» tiếp tục chuyện mượn sách nói.'),
      (['Our office will move to a new building in June.', 'The new building has a large parking garage.', 'Staff will no longer need to park on the street.'], 2,
       'As a result, parking will be much easier.', 'Câu sau «no longer need to park on the street» giải thích thêm cho «parking will be much easier»; nguyên nhân (có gara) đứng trước.'),
      (['Dr. Amara Osei has been named head of research at Lumen Labs.', 'Dr. Osei will begin her new role on March 1.', 'She replaces Dr. Paul Hart, who is retiring.'], 1,
       'Dr. Osei previously worked at the National Health Institute for ten years.', 'Câu cho sẵn nói về quá khứ của bà, đặt ngay sau câu giới thiệu đầy đủ tên và trước lịch bắt đầu.'),
  ]),
  flip('Thẻ lật: câu cho sẵn này cần câu trước nói gì?', [
      ('«However, the east entrance will remain open.»', 'Câu trước nói một lối vào / khu vực **bị đóng**.'),
      ('«This decision was made after a customer survey.»', 'Câu trước nêu **một quyết định / thay đổi**.'),
      ('«Another popular feature is the rooftop garden.»', 'Câu trước nêu **một tiện ích nổi bật khác**.'),
      ('«Those who cannot attend can watch the recording online.»', 'Câu trước nói về **một sự kiện** (họp, hội thảo).'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'article', 'title': 'Bayside Library Expands Digital Services', 'head': [],
     'text': '''SEAVIEW, January 14 — Bayside Public Library has added a collection of more than 500 audiobooks to its Web site. [1] Members can download them to a phone or tablet using the library's free app.

"Many of our members have long commutes," said head librarian Tessa Morgan. "Audiobooks let them enjoy a book while they drive or take the train." [2]

The project was paid for by a grant from the Seaview Arts Foundation. [3] The library also plans to add digital magazines later this year.

Membership is free for all Seaview residents. [4] Non-residents may join for an annual fee of $25.'''}],
   'qs': [
    ('vitri', 'Like printed books, they can be borrowed for up to three weeks.', 0,
     '«they» cần một danh từ số nhiều ngay trước: «more than 500 audiobooks» ở trước [1]. Câu sau («download them») nói tiếp cách mượn.', 'has added a collection of more than 500 audiobooks to its Web site'),
    ('chi', 'According to Ms. Morgan, why are audiobooks useful for members?', ['They can be listened to while traveling.', 'They are cheaper than printed books.', 'They help children learn to read.', 'They do not require an app.'],
     '«enjoy a book while they drive or take the train» → nghe khi **di chuyển**.', 'Audiobooks let them enjoy a book while they drive or take the train.'),
    ('chi', 'How was the new collection funded?', ['Through a grant', 'Through membership fees', 'Through a book sale', 'Through a city tax'],
     '«paid for by a grant from the Seaview Arts Foundation».', 'The project was paid for by a grant from the Seaview Arts Foundation.'),
   ],
   'vn': 'Thư viện Bayside thêm hơn 500 sách nói trên web (mượn tối đa 3 tuần như sách in), tải qua app miễn phí, giúp người đi làm xa nghe khi lái xe hoặc đi tàu. Tiền từ quỹ nghệ thuật Seaview; năm nay sẽ thêm tạp chí số. Cư dân miễn phí, người ngoài $25/năm.'},
  {'docs': [{'kind': 'e-mail', 'head': [('To', 'All employees'), ('From', 'Facilities Team'), ('Date', 'March 3'), ('Subject', 'Main entrance repairs')],
     'text': '''Dear colleagues,

From Monday, March 10, to Friday, March 14, the main entrance on Grant Street will be closed while workers replace the revolving doors. [1]

During this period, please use the side entrance on Pine Avenue. [2] Security staff will be stationed there from 7 A.M. to 7 P.M. to check employee badges. [3]

Visitors should also be directed to the Pine Avenue entrance. If you are expecting a guest, please let the security office know their name in advance. [4]

Thank you for your patience.
Facilities Team'''}],
   'qs': [
    ('vitri', 'They will also be able to give directions to visitors.', 2,
     '«They» cần danh từ số nhiều chỉ người; «also» cần một nhiệm vụ đã nêu trước. Trước [3]: «Security staff… to check employee badges» → nhân viên bảo vệ, nhiệm vụ thứ nhất là kiểm thẻ. Đặt ở [3].', 'Security staff will be stationed there from 7 A.M. to 7 P.M. to check employee badges.'),
    ('muc', 'What is the purpose of the e-mail?', ['To explain a temporary change for entering a building', 'To announce the opening of a new office', 'To request help with a security problem', 'To introduce new security staff'],
     'Lối chính đóng trong một tuần, dùng lối phụ → giải thích **thay đổi tạm thời** về lối vào.', 'the main entrance on Grant Street will be closed'),
    ('chi', 'What are employees asked to do if they expect a visitor?', ['Give the visitor\'s name to security beforehand', 'Meet the visitor on Grant Street', 'Reschedule the visit', 'Obtain a badge for the visitor'],
     '«let the security office know their name in advance» = báo tên cho bảo vệ **trước**.', 'please let the security office know their name in advance'),
   ],
   'vn': 'Từ 10 đến 14/3 lối chính phố Grant đóng để thay cửa xoay. Dùng lối bên đường Pine (có bảo vệ 7h–19h kiểm tra thẻ). Khách cũng đi lối này; có khách thì báo tên cho phòng bảo vệ trước.'},
  {'docs': [{'kind': 'web page', 'title': 'About Us · Terra Verde Landscaping', 'head': [],
     'text': '''Terra Verde Landscaping was started in 2009 by Miguel Herrera, a former park designer for the city of Riverton. [1] What began as a two-person business now employs 35 gardeners, designers, and project managers.

We design and maintain gardens for homes, offices, and public spaces. [2] Our most popular service is our water-saving garden package, which uses native plants that need very little watering. [3]

Every project begins with a free consultation at your property. [4] After that, we will send you a detailed design and a price estimate within one week.'''}],
   'qs': [
    ('vitri', 'In 2022, it won the Riverton Green Business Award for this work.', 2,
     '«it… for **this work**» cần ngay trước một công việc cụ thể đáng khen: gói vườn tiết kiệm nước trước [3]. «it» = the package / Terra Verde.', 'Our most popular service is our water-saving garden package'),
    ('suy', 'What is suggested about Mr. Herrera?', ['He has experience working for a local government.', 'He still designs parks for Riverton.', 'He started the company alone.', 'He grows plants for sale.'],
     '«a former park designer for the city of Riverton» → từng làm cho **chính quyền thành phố**. (B) sai: «former». (C) sai: «two-person business».', 'a former park designer for the city of Riverton'),
    ('chi', 'What happens after a consultation?', ['A plan and cost estimate are sent.', 'Work begins the next day.', 'A deposit must be paid.', 'Plants are delivered to the property.'],
     '«we will send you a detailed design and a price estimate within one week».', 'we will send you a detailed design and a price estimate within one week'),
   ],
   'vn': 'Công ty cảnh quan Terra Verde do Miguel Herrera (cựu thiết kế công viên của thành phố) lập năm 2009, nay có 35 người. Dịch vụ nổi bật: vườn tiết kiệm nước dùng cây bản địa (đạt giải năm 2022). Tư vấn tận nơi miễn phí, gửi thiết kế và báo giá trong một tuần.'},
 ],
},
# ------------------------------------------------------------------ 8
{
 'no': 8, 'slug': 'doc-nhieu-van-ban', 'bg': '⧉', 'freq': '25 câu / đề',
 'title': 'Bộ 2 và 3 văn bản: nối thông tin',
 'short': 'Câu hỏi có hai manh mối → nhìn hai văn bản',
 'lead': 'Từ câu 176 đến 200 là 5 bộ đọc, mỗi bộ 2 hoặc 3 văn bản và 5 câu hỏi. Phần lớn câu chỉ cần một văn bản. Nhưng mỗi bộ luôn có 1–2 câu bắt bạn ghép: lấy một thông tin ở văn bản này để tra ở văn bản kia.',
 'goal': 'nhận ra câu nối và biết tra ở đâu',
 'time': 'khoảng 50 phút',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Hai văn bản nối với nhau bằng một “sợi chỉ”', 'b': [
    ('chain', [
      ('s', '📣 **Quảng cáo:** «Orders over **$100** get free shipping. Orders over **$200** also get a free tote bag.»'),
      ('l', 'sợi chỉ: con số tổng tiền'),
      ('s', '✉️ **E-mail của khách:** «My order came to **$150**, but I was charged for shipping.»'),
      ('l', 'câu hỏi nối'),
      ('q', '«What is suggested about the customer?» → **She should not have paid for shipping.** (và không được túi)'),
    ], 'Câu nối hỏi một điều **không văn bản nào nói thẳng**: phải lấy $150 ở e-mail đặt vào bảng điều kiện ở quảng cáo.', 'Sợi chỉ nối hai văn bản'),
    ('mnemo', 'Một tên, một số, một ngày: kéo sang văn bản kia', 'Sợi chỉ thường là: tên người / mã sản phẩm, con số (giá, số lượng), ngày giờ, địa điểm. Thấy câu hỏi nhắc tới một thứ có mặt ở cả hai văn bản → câu nối.'),
  ]},
  {'k': 'Bản đồ bộ đọc', 'h': 'Câu hỏi thường đi theo thứ tự văn bản', 'b': [
    ('tbl', ['Câu', 'Thường hỏi', 'Nhìn vào'], [
      ['1–2', 'mục đích, chi tiết của văn bản 1', 'văn bản 1'],
      ['3', 'câu nối (rất hay ở đây)', 'văn bản 1 + 2'],
      ['4', 'chi tiết / từ đồng nghĩa', 'văn bản 2 (hoặc 3)'],
      ['5', 'câu nối hoặc chi tiết văn bản cuối', 'văn bản 2 + 3'],
    ]),
    ('lamp', [
      ('📄', 'Đọc lướt tiêu đề cả bộ', 'Mỗi văn bản là gì? Ai viết cho ai? Mất 20 giây nhưng cho bạn tấm bản đồ.'),
      ('🔗', 'Gạch sợi chỉ', 'Tên, mã số, giá tiền, ngày xuất hiện ở hơn một văn bản: khoanh lại.'),
      ('🧮', 'Tính toán nhỏ', 'Câu nối hay cần cộng, so sánh hoặc tra bảng: «Which item was NOT delivered?»'),
    ], ''),
    ('note', 'Đáp án sai của câu nối thường **đúng với một văn bản** nhưng sai khi ghép. Ví dụ đúng là quảng cáo có tặng túi, nhưng đơn $150 chưa đủ để được túi.'),
  ]},
 ],
 'tasks': [
  match('Nối thông tin văn bản A với văn bản B để ra kết luận', [
      ('Lịch: «Room B is closed on Friday.» + E-mail: «Meet me in Room B on Friday.»', 'The meeting location has a problem.'),
      ('Bảng giá: «Express: 2 days, $15» + Hoá đơn: «Shipping: $15»', 'The customer chose express delivery.'),
      ('Quảng cáo: «10% off for members» + Biên lai: «Discount: 10%»', 'The buyer is a member.'),
      ('Lịch hội thảo: «Dr. Ng: 2 P.M.» + E-mail: «I will miss the 2 P.M. talk.»', 'The writer will not hear Dr. Ng.'),
  ], hint='Mỗi ô trái gồm hai mảnh thông tin từ hai văn bản. Ghép chúng để ra kết luận bên phải.'),
  sort('Câu hỏi này cần mấy văn bản? (bộ: quảng cáo khoá học + form đăng ký + e-mail của học viên)', [('Một văn bản', 'n'), ('Phải nối hai văn bản', 'v')], [
      ['What is the purpose of the advertisement?', 'When does the course begin?', 'In the e-mail, the word "issue" is closest in meaning to'],
      ['How much did the student most likely pay?', 'Which class did the student miss?', 'Why was the student not eligible for the discount?'],
  ]),
  flip('Thẻ lật: kết luận gì khi ghép hai văn bản?', [
      ('Thực đơn: «Soup of the day: Tue – tomato». Đánh giá: «I loved the tomato soup.»', 'Người viết đánh giá đã ăn vào **thứ Ba**.'),
      ('Thông báo: «Staff parking in Lot C from May 1». E-mail (May 4): «I parked in Lot A and got a ticket.»', 'Người viết **đỗ sai bãi** theo quy định mới.'),
      ('Bảng size: «M = 38–40». Đơn hàng: «Size M». Phàn nàn: «The shirt is too small; I wear 42.»', 'Khách **chọn sai size** (cần L).'),
  ]),
 ],
 'ps': [
  {'docs': [
    {'kind': 'advertisement', 'title': 'Corbin Outdoor Gear · Spring Sale', 'head': [],
     'text': '''Get ready for hiking season! From April 1 to April 15, enjoy these offers at corbingear.com:

- 20% off all tents and sleeping bags
- Free shipping on orders over $100
- A free water bottle with every order over $200

Members of the Corbin Trail Club receive an extra 5% off everything. Discounts cannot be applied to gift cards.'''},
    {'kind': 'e-mail', 'head': [('To', 'help@corbingear.com'), ('From', 'Helen Park'), ('Date', 'April 18'), ('Subject', 'Order #55120')],
     'text': '''Hello,

I placed an order on your Web site on April 9 for a two-person tent and a sleeping bag. The total came to $164 after the discount, but I was also charged $9.95 for shipping. I believe this was a mistake.

The items arrived yesterday and are in excellent condition. I am especially happy with the tent, which I will use on a camping trip next weekend.

Could you please refund the shipping charge to my credit card?

Thank you,
Helen Park'''}],
   'qs': [
    ('muc', 'What is the purpose of the advertisement?', ['To promote a limited-time sale', 'To announce a new store location', 'To introduce a hiking club', 'To sell gift cards'],
     'Ưu đãi từ 1 đến 15/4 → quảng cáo **đợt giảm giá có thời hạn**.', 'From April 1 to April 15, enjoy these offers'),
    ('noi', 'Why does Ms. Park believe there was a mistake?', ['Her order qualified for free shipping.', 'She is a member of a hiking club.', 'Her items arrived damaged.', 'She ordered after the sale ended.'],
     'E-mail: tổng $164. Quảng cáo: miễn phí giao cho đơn **trên $100** → lẽ ra không mất phí. Phải **ghép hai văn bản**.', ['Free shipping on orders over $100', 'The total came to $164 after the discount']),
    ('noi', 'What is suggested about Ms. Park\'s order?', ['It did not include a free gift.', 'It included a gift card.', 'It was placed before the sale began.', 'It was paid for in cash.'],
     'Bình nước tặng cho đơn **trên $200**; đơn của bà $164 → **không có quà**. (C) sai: 9/4 nằm trong đợt sale.', ['A free water bottle with every order over $200', 'The total came to $164']),
    ('chi', 'What does Ms. Park say about the tent?', ['She plans to use it soon.', 'It was smaller than expected.', 'It was out of stock.', 'She bought it as a gift.'],
     '«which I will use on a camping trip next weekend» → sẽ dùng **sớm**.', 'which I will use on a camping trip next weekend'),
    ('chi', 'What does Ms. Park request?', ['Money back for a fee', 'A replacement sleeping bag', 'A membership card', 'A discount on her next order'],
     '«refund the shipping charge» = hoàn lại **một khoản phí**.', 'Could you please refund the shipping charge to my credit card?'),
   ],
   'vn': 'Quảng cáo sale 1–15/4: giảm 20% lều và túi ngủ, miễn phí giao cho đơn trên $100, tặng bình nước cho đơn trên $200, hội viên giảm thêm 5%. Chị Park đặt hàng 9/4, tổng $164 nhưng vẫn bị tính $9.95 phí giao, nên xin hoàn lại. Hàng tốt, lều sẽ dùng tuần sau.'},
  {'docs': [
    {'kind': 'schedule', 'title': 'Halden Business Forum · Friday, June 6 · Afternoon Sessions', 'head': [],
     'text': '''| Time | Session | Speaker | Room |
| 1:00 P.M. | Hiring in a Changing Market | Joanna Reyes | Room 101 |
| 2:00 P.M. | Building a Brand on a Budget | Samuel Achebe | Room 204 |
| 3:00 P.M. | Managing Remote Teams | Lin Qiao | Room 101 |
| 4:00 P.M. | Panel: Funding Your Startup | Various | Main Hall |

All sessions last 50 minutes. Attendees who arrive more than 10 minutes late may not be admitted.'''},
    {'kind': 'e-mail', 'head': [('To', 'Forum Registration'), ('From', 'Victor Lemaire'), ('Date', 'June 2'), ('Subject', 'Friday sessions')],
     'text': '''Hello,

I am registered for the forum on Friday. Unfortunately, my train from Brussels does not arrive in Halden until 2:30 P.M., so I will miss the first part of the afternoon.

I was especially hoping to hear the talk on managing remote teams, since my company recently allowed most of our staff to work from home. Could you tell me whether a recording of the session will be available afterward, in case my train is delayed?

Also, I would like to bring a colleague, Ms. Durand, to the panel at the end of the day. Is it possible to add her to my registration?

Best regards,
Victor Lemaire'''},
    {'kind': 'e-mail', 'head': [('To', 'Victor Lemaire'), ('From', 'Forum Registration'), ('Date', 'June 3'), ('Subject', 'RE: Friday sessions')],
     'text': '''Dear Mr. Lemaire,

Thank you for your message. All sessions will be recorded, and registered attendees will receive a link to the videos by e-mail within three days of the forum.

Regarding your colleague, we are happy to add her. Since the panel is the only session she will attend, she qualifies for our single-session rate of $40. Please send us her full name and e-mail address, and we will forward her a payment link.

Kind regards,
Amira Haddad
Registration Team'''}],
   'qs': [
    ('noi', 'Which session will Mr. Lemaire most likely miss completely?', ['Hiring in a Changing Market', 'Building a Brand on a Budget', 'Managing Remote Teams', 'Funding Your Startup'],
     'Tàu đến **2:30 P.M.** (e-mail 1). Lịch: buổi 1:00 kết thúc 1:50 → lỡ trọn. Buổi 2:00 lỡ một phần (và vào trễ quá 10 phút có thể không được vào). Câu hỏi «completely» → buổi 1:00.', ['does not arrive in Halden until 2:30 P.M.', 'Hiring in a Changing Market']),
    ('noi', 'Who will lead the session Mr. Lemaire is most interested in?', ['Lin Qiao', 'Joanna Reyes', 'Samuel Achebe', 'Amira Haddad'],
     'E-mail 1: muốn nghe «managing remote teams». Lịch: Managing Remote Teams — **Lin Qiao**.', ['the talk on managing remote teams', 'Lin Qiao']),
    ('suy', 'What is suggested about Mr. Lemaire\'s company?', ['Many of its employees work from home.', 'It is located in Halden.', 'It is a sponsor of the forum.', 'It recently hired Ms. Durand.'],
     '«my company recently allowed most of our staff to work from home».', 'my company recently allowed most of our staff to work from home'),
    ('chi', 'According to the second e-mail, how will attendees receive the recordings?', ['Through a link sent by e-mail', 'On a USB drive at the forum', 'By request from the speakers', 'On the forum\'s social media page'],
     '«will receive a link to the videos by e-mail within three days».', 'registered attendees will receive a link to the videos by e-mail'),
    ('noi', 'Where will Ms. Durand most likely be at 4:00 P.M. on June 6?', ['In the Main Hall', 'In Room 101', 'In Room 204', 'On a train from Brussels'],
     'E-mail 1 & 3: Ms. Durand chỉ dự **panel cuối ngày**. Lịch: Panel 4:00 P.M. ở **Main Hall**. Ghép 3 văn bản.', ['to the panel at the end of the day', 'Panel: Funding Your Startup', 'Main Hall']),
   ],
   'vn': 'Lịch buổi chiều diễn đàn Halden: 1:00 tuyển dụng, 2:00 xây thương hiệu, 3:00 quản lý nhóm làm từ xa (Lin Qiao), 4:00 toạ đàm gọi vốn ở Main Hall. Anh Lemaire tàu tới 2:30 nên lỡ đầu buổi, hỏi có bản ghi không và muốn đưa đồng nghiệp Durand đi dự toạ đàm. Ban tổ chức: mọi buổi đều ghi hình, gửi link trong 3 ngày; Durand trả $40 vé một buổi.'},
  {'docs': [
    {'kind': 'notice', 'title': 'Ellison Tower · Tenant Parking Update', 'head': [('Date', 'August 25')],
     'text': '''Beginning September 1, parking assignments for tenants of Ellison Tower will change.

| Floors | Parking area |
| 1–5 | Lot A (north side) |
| 6–10 | Lot B (east side) |
| 11–15 | Underground garage, Level 2 |

Each company will receive new parking permits by August 29. Vehicles parked in the wrong area after September 1 may be fined $30.'''},
    {'kind': 'e-mail', 'head': [('To', 'Building Management'), ('From', 'Rachel Kowalski'), ('Date', 'September 3'), ('Subject', 'Parking fine')],
     'text': '''Hello,

This morning I found a $30 fine on my car, which was parked in Lot A. I understand the new rules, but our company never received the new parking permits, so none of our employees knew where to park.

I spoke with three colleagues who were also fined this week. Would it be possible to cancel these fines, since the permits were not delivered?

Thank you,
Rachel Kowalski
Office Manager, Nova Design (Floor 8)'''}],
   'qs': [
    ('muc', 'Why was the notice written?', ['To inform tenants of new parking areas', 'To announce the opening of a garage', 'To explain an increase in rent', 'To ask tenants to move their offices'],
     'Phân lại khu đỗ xe theo tầng từ 1/9 → thông báo **khu đỗ mới**.', 'parking assignments for tenants of Ellison Tower will change'),
    ('noi', 'Where should Ms. Kowalski have parked?', ['In Lot B', 'In Lot A', 'In the underground garage', 'On the street'],
     'E-mail: công ty ở **tầng 8**. Bảng: tầng 6–10 → **Lot B**. Bà đỗ ở Lot A nên bị phạt.', ['Nova Design (Floor 8)', 'Lot B (east side)']),
    ('noi', 'What does Ms. Kowalski suggest about Nova Design?', ['It did not receive something by August 29.', 'It recently moved to Ellison Tower.', 'Its employees usually take public transportation.', 'It has its own parking garage.'],
     'Thông báo: giấy phép phát **trước 29/8**. E-mail: «never received the new parking permits» → không nhận được như hứa.', ['Each company will receive new parking permits by August 29.', 'our company never received the new parking permits']),
    ('chi', 'What does Ms. Kowalski request?', ['That some penalties be removed', 'That her company get more parking spaces', 'That the parking rules be changed', 'That her car be moved'],
     '«Would it be possible to cancel these fines» → xoá các **khoản phạt**.', 'Would it be possible to cancel these fines'),
    ('dong', 'In the e-mail, paragraph 1, line 2, the word "rules" is closest in meaning to', ['regulations', 'measurements', 'leaders', 'habits'],
     '«the new rules» về chỗ đỗ = **quy định** (regulations).', 'I understand the new rules'),
   ],
   'vn': 'Từ 1/9 toà Ellison chia bãi đỗ theo tầng: tầng 1–5 bãi A, 6–10 bãi B, 11–15 hầm tầng 2; giấy phép phát trước 29/8, đỗ sai bị phạt $30. Chị Kowalski (công ty ở tầng 8) đỗ bãi A và bị phạt, vì công ty chưa từng nhận giấy phép; chị xin huỷ phạt cho mình và 3 đồng nghiệp.'},
 ],
},
]
