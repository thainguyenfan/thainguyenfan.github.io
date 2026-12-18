from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 3
{
 'no': 3, 'slug': 'cau-not-va-true', 'bg': 'NOT', 'freq': '4–6 câu / đề',
 'title': 'Câu NOT và câu TRUE',
 'short': 'Tích 3 cái có trong bài, cái còn lại là đáp án',
 'lead': '“What is NOT mentioned…?”, “What is true about…?”, “What is indicated about…?”. Đây là kiểu câu tốn thời gian nhất vì phải kiểm tra cả bốn đáp án. Có cách làm gọn: tích từng đáp án vào bài, đừng đọc lại cả bài bốn lần.',
 'goal': 'kiểm 4 đáp án trong một lượt đọc',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Tích 3, còn 1', 'b': [
    ('chain', [
      ('s', '«What is **NOT** mentioned as a benefit of the job?»'),
      ('l', 'đọc 4 đáp án trước, giữ chúng trong đầu'),
      ('s', '«…a competitive salary ✓, health insurance ✓, and a company car ✓.»'),
      ('l', 'mỗi lần gặp một đáp án trong bài: tích'),
      ('q', 'Đáp án chưa được tích = **flexible hours** → chọn'),
    ], 'Câu NOT: ba đáp án **có** trong bài, một đáp án **không**. Tìm 3 cái có, cái còn lại là đáp án, kể cả khi bạn không tìm thấy nó.', 'Quy trình tích'),
    ('mnemo', 'NOT = tích 3, còn 1 · TRUE = gạch 3, còn 1', 'Câu TRUE / indicated thì ngược lại: ba đáp án **sai** (nói ngược bài hoặc bài không nói), một đáp án **đúng**.'),
  ]},
  {'k': 'Nhận dạng', 'h': 'Câu hỏi NOT và TRUE trông thế nào', 'b': [
    ('tbl', ['Câu hỏi', 'Bạn cần', 'Bẫy hay gặp'], [
      ['«What is **NOT** mentioned / stated / included…?»', 'đáp án **không có** trong bài', 'đáp án có trong bài nhưng nói bằng chữ khác (bạn tưởng không có)'],
      ['«What is **true** about…? / What is **indicated**…? / What is **stated**…?»', 'đáp án **khớp** bài', 'đáp án gần đúng nhưng sai một chi tiết (số, ngày, người)'],
      ['«Which is **NOT** a requirement…?»', 'chỉ xét trong phần yêu cầu', 'đáp án là thứ có trong bài nhưng ở phần khác (ưu tiên chứ không bắt buộc)'],
    ]),
    ('note', 'Đọc chữ NOT thật to trong đầu. Lỗi số một của câu NOT là **quên mất chữ NOT** và chọn đáp án đầu tiên tìm thấy trong bài.'),
    ('tip', 'Câu NOT thường hỏi về một **danh sách** trong bài (lợi ích, yêu cầu, tiện nghi). Tìm danh sách đó trước: dấu phẩy liên tiếp, gạch đầu dòng, «including», «such as».'),
  ]},
 ],
 'tasks': [
  sort('Đọc đoạn rồi phân loại: có hay không có trong bài? «The hotel offers free Wi-Fi, an outdoor pool, and a shuttle to the airport. Breakfast is served from 6 to 10 A.M. for a small fee.»', [('Có trong bài', 'a'), ('Không có', 'v')], [
      ['wireless Internet at no cost', 'a swimming pool', 'transportation to the airport', 'a morning meal'],
      ['free breakfast', 'a fitness center', 'an indoor pool', 'free parking'],
  ], hint='Chú ý: “free breakfast” là bẫy, vì bữa sáng phải trả tiền.'),
  spot('Săn danh sách: bấm vào các mục được liệt kê', [
      S('Benefits include a *competitive* *salary,* *health* *insurance,* and *paid* *vacation.*', 'Ba lợi ích → câu NOT sẽ hỏi lợi ích nào không được nhắc.'),
      S('Applicants must have *a* *degree* *in* *accounting* and *three* *years* *of* *experience.*', 'Hai yêu cầu bắt buộc. Những gì ghi “preferred” thì không bắt buộc.'),
      S('The package includes *a* *guided* *tour,* *two* *meals,* and *a* *souvenir* *bag.*', 'Ba thứ được bao gồm.'),
  ], hint='Bấm vào mọi từ thuộc các mục trong danh sách.'),
  flip('Thẻ lật: TRUE hay FALSE? (bài: «The store, which opened in 2019, is closed on Mondays and offers free gift wrapping.»)', [
      ('The store has been open for over a decade.', '**Sai** (mở 2019).'),
      ('Customers can have presents wrapped at no charge.', '**Đúng** (free gift wrapping).'),
      ('The store is open seven days a week.', '**Sai** (đóng thứ Hai).'),
      ('The store opened before 2020.', '**Đúng** (2019).'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'advertisement', 'title': 'Join the Team at Harbor View Hotel', 'head': [],
     'text': '''Harbor View Hotel is looking for an experienced front desk supervisor. The successful candidate will manage a team of eight receptionists and handle guest complaints.

Requirements:
- At least three years of experience in hotel reception
- Excellent communication skills
- Willingness to work weekend shifts

Knowledge of a second language is preferred but not required.

We offer a competitive salary, health insurance, and free meals during every shift. Staff also receive discounts at partner hotels around the country.

To apply, send your résumé to jobs@harborviewhotel.com by July 15.'''}],
   'qs': [
    ('not', 'What is NOT a requirement for the position?', ['The ability to speak another language', 'Experience in hotel reception', 'Strong communication skills', 'Availability on weekends'],
     'Ba yêu cầu có trong danh sách: kinh nghiệm (B), giao tiếp (C), làm cuối tuần (D). Ngoại ngữ là «preferred but **not required**» → không bắt buộc.', ['At least three years of experience in hotel reception', 'Excellent communication skills', 'Willingness to work weekend shifts', 'preferred but not required']),
    ('not', 'What is NOT mentioned as a benefit?', ['A company car', 'Health insurance', 'Meals at work', 'Reduced rates at other hotels'],
     'Lợi ích: lương, bảo hiểm (B), bữa ăn mỗi ca (C), giảm giá khách sạn đối tác (D). Không có xe công ty.', ['health insurance, and free meals during every shift', 'discounts at partner hotels around the country']),
    ('chi', 'What will the supervisor be responsible for?', ['Leading a group of employees', 'Training new chefs', 'Booking rooms at partner hotels', 'Designing the hotel\'s Web site'],
     '«manage a team of eight receptionists» → **lãnh đạo một nhóm nhân viên**.', 'manage a team of eight receptionists'),
   ],
   'vn': 'Khách sạn Harbor View tuyển giám sát lễ tân, quản lý 8 lễ tân và xử lý phàn nàn. Yêu cầu: 3 năm kinh nghiệm, giao tiếp tốt, làm được cuối tuần (ngoại ngữ là điểm cộng). Quyền lợi: lương, bảo hiểm, bữa ăn, giảm giá khách sạn đối tác. Nộp trước 15/7.'},
  {'docs': [{'kind': 'web page', 'title': 'Pinecrest Community Center · Summer Programs', 'head': [],
     'text': '''The Pinecrest Community Center has served local families since 1987. This summer, we are offering three new programs for children aged 8 to 14.

Junior Coders meets on Tuesday and Thursday mornings. Participants learn to build simple games and Web pages. Laptops are provided.

Art in the Park takes place on Wednesday afternoons at Pinecrest Park. Children paint and draw outdoors. In case of rain, classes are held in the center's main hall.

Little Chefs meets on Friday afternoons in our newly renovated kitchen. Participants prepare healthy snacks and take home a recipe book at the end of the program.

Each program costs $120 for six weeks. Residents of Pinecrest receive a 15 percent discount. Registration opens on May 1.'''}],
   'qs': [
    ('not', 'What is indicated about the community center?', ['It has operated for more than 30 years.', 'It is open only during the summer.', 'It recently built a new main hall.', 'It offers programs for adults.'],
     '«since 1987» → hơn 30 năm. (B) không có căn cứ. (C) sai: cái được sửa mới là **bếp**. (D) sai: chương trình cho trẻ 8–14.', 'has served local families since 1987'),
    ('not', 'What is NOT mentioned about the programs?', ['They include a field trip.', 'They are for children of a certain age.', 'They last six weeks.', 'They cost less for local residents.'],
     'Có: tuổi 8–14 (B), sáu tuần (C), giảm 15% cho cư dân (D). Không nhắc chuyến đi thực tế.', ['for children aged 8 to 14', '$120 for six weeks', 'Residents of Pinecrest receive a 15 percent discount']),
    ('chi', 'What will happen if it rains on a Wednesday?', ['A class will be moved indoors.', 'A class will be canceled.', 'Children should bring umbrellas.', 'The class will start later.'],
     '«In case of rain, classes are held in the center\'s main hall» → chuyển **vào trong nhà**.', 'In case of rain, classes are held in the center\'s main hall.'),
    ('chi', 'What will Little Chefs participants receive?', ['A book of recipes', 'A laptop', 'Art supplies', 'A discount coupon'],
     '«take home a recipe book at the end of the program».', 'take home a recipe book'),
   ],
   'vn': 'Trung tâm cộng đồng Pinecrest (từ 1987) mở 3 chương trình hè cho trẻ 8–14 tuổi: lập trình (có laptop), vẽ ngoài công viên (mưa thì vào hội trường), nấu ăn (nhận sách công thức). Mỗi chương trình $120/6 tuần, cư dân giảm 15%.'},
  {'docs': [{'kind': 'letter', 'head': [('To', 'Ms. Grace Abara'), ('Date', 'February 3')],
     'text': '''Dear Ms. Abara,

Thank you for renewing your membership with the Westbridge Museum of Science. As a Gold Member, you will continue to enjoy free admission for yourself and up to two guests on every visit.

Your new membership card is enclosed. It is valid until February 28 of next year. Please note that the card must be shown at the entrance along with photo identification.

This year, Gold Members are also invited to a special evening preview of our new exhibit, Oceans of Tomorrow, on March 20. Light refreshments will be served. Space is limited, so please reply by March 10 if you would like to attend.

Sincerely,
Martin Cole
Membership Office'''}],
   'qs': [
    ('not', 'What is true about Ms. Abara?', ['She has been a member before.', 'She works at the museum.', 'She recently moved to Westbridge.', 'She has visited the new exhibit.'],
     '«Thank you for **renewing** your membership» → đã là hội viên trước đó. (D) sai: buổi xem trước diễn ra 20/3.', 'Thank you for renewing your membership'),
    ('not', 'What is NOT a benefit mentioned in the letter?', ['A discount at the museum shop', 'Free entry for guests', 'An invitation to a special event', 'Free entry for the member'],
     'Có: vào cửa miễn phí cho bà (D) và tối đa 2 khách (B), mời xem trước (C). Không nhắc giảm giá cửa hàng.', ['free admission for yourself and up to two guests', 'Gold Members are also invited to a special evening preview']),
    ('chi', 'What must Ms. Abara do to attend the preview?', ['Respond by a certain date', 'Pay a small fee', 'Bring two guests', 'Show a printed ticket'],
     '«please reply by March 10» → trả lời **trước một ngày nhất định**.', 'please reply by March 10'),
   ],
   'vn': 'Bảo tàng khoa học cảm ơn bà Abara đã gia hạn thẻ hội viên Vàng: miễn phí vào cửa cho bà và tối đa 2 khách, thẻ mới gửi kèm (xuất trình cùng giấy tờ có ảnh). Mời dự buổi xem trước triển lãm 20/3, trả lời trước 10/3.'},
 ],
},
# ------------------------------------------------------------------ 4
{
 'no': 4, 'slug': 'suy-luan', 'bg': '💭', 'freq': '6–8 câu / đề',
 'title': 'Suy luận',
 'short': 'most likely, suggested, implied: suy 1 bước, không suy 3 bước',
 'lead': 'Câu suy luận hỏi điều bài không nói thẳng: «Who most likely is…?», «What is suggested about…?», «What can be inferred…?». Đáp án đúng chỉ cách bài đúng một bước suy nghĩ. Đáp án sai thường bắt bạn tưởng tượng quá xa.',
 'goal': 'chọn đáp án cách bài đúng một bước',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Cầu thang suy luận: chỉ bước một bậc', 'b': [
    ('scale', [(8, 'Bài nói', '«I bought this for my home office»'), (40, '1 bước ✓', 'Bà làm việc ở nhà'), (72, '2 bước ✗', 'Bà là kế toán tự do'), (96, '3 bước ✗', 'Bà sắp mở công ty')], 'Bài', 'Tưởng tượng', 'Đáp án đúng nằm ở **bậc thứ nhất**. Càng đi xa khỏi bài, càng sai.'),
    ('mnemo', 'Suy 1 bước, không suy 3 bước', 'Hỏi: “Câu nào trong bài **buộc** điều này phải đúng?”. Chỉ ra được câu đó → chọn. Phải nghĩ thêm “có lẽ… nên chắc là…” → đang suy quá đà.'),
  ]},
  {'k': 'Dạng hay gặp', 'h': 'Ba câu suy luận kinh điển và chỗ tìm manh mối', 'b': [
    ('tbl', ['Câu hỏi', 'Manh mối thường nằm ở'], [
      ['«Who most likely is Ms. X?» / «Where does Mr. Y most likely work?»', 'chữ ký cuối thư, địa chỉ e-mail, việc người đó **làm** trong bài'],
      ['«For whom is the notice most likely intended?»', 'người nhận (To:), cách xưng hô, nội dung yêu cầu'],
      ['«What is suggested / implied about…?»', 'một câu cụ thể có thể “dịch” thành đáp án'],
      ['«What will X most likely do next?»', 'câu cuối: lời hứa, lời đề nghị, lịch hẹn'],
    ]),
    ('ex', '«…Please have the conference room ready by 9 A.M. and order lunch for 12 people. — Arturo Ruiz, Office Manager»<br>Who most likely is the recipient?', ['An administrative assistant', 'A restaurant owner', 'A conference speaker', 'A new client'], 0, [
      'Người nhận được giao: chuẩn bị phòng họp, đặt bữa trưa.',
      'Người gửi là quản lý văn phòng → người nhận là cấp dưới làm việc hành chính.',
      '(B) bẫy: có chữ «lunch» nhưng người nhận **đặt** đồ ăn chứ không **nấu**.']),
    ('note', 'Bẫy “từ khoá đúng, suy luận sai”: bài nhắc «restaurant», đáp án «He owns a restaurant». Có chữ «restaurant» trong bài không có nghĩa là ai đó sở hữu nhà hàng.'),
  ]},
 ],
 'tasks': [
  sort('Bài: «Ms. Ito has asked me to cover her shifts while she attends a training course in Osaka next week.» Kết luận nào được?', [('Suy được (1 bước)', 'a'), ('Suy quá đà', 'v'), ('Mâu thuẫn', 'r')], [
      ['Ms. Ito will be away next week.', 'Ms. Ito works in shifts.', 'The writer will work extra hours.'],
      ['Ms. Ito is being promoted.', 'Ms. Ito lives in Osaka.', 'The training is very expensive.'],
      ['Ms. Ito will lead the training.', 'The writer is going to Osaka.'],
  ]),
  match('Nối manh mối với người viết có khả năng nhất là ai', [
      ('«I will check your teeth and clean them.»', 'a dentist'),
      ('«Your table for four is ready.»', 'a restaurant host'),
      ('«The house has three bedrooms and a garden.»', 'a real estate agent'),
      ('«Your flight has been moved to Gate 12.»', 'an airline employee'),
      ('«I have reviewed your contract and found two errors.»', 'a lawyer'),
      ('«Please submit your essays by Friday.»', 'a teacher'),
  ]),
  flip('Thẻ lật: điều gì suy ra được?', [
      ('«Thank you for being a loyal customer for ten years.»', 'Khách đã mua hàng ở đây **nhiều lần / lâu năm**.'),
      ('«The first 50 visitors will receive a free tote bag.»', 'Số túi quà **có hạn**.'),
      ('«I won\'t be able to attend because I will be in Chicago.»', 'Người viết **sẽ đi xa** vào ngày đó.'),
      ('«Our second store will open in May.»', 'Công ty **đã có một cửa hàng**.'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'memo', 'head': [('To', 'All kitchen staff'), ('From', 'Chef Marco Bellini'), ('Date', 'September 2'), ('Re', 'Inspection')],
     'text': '''As you know, the city health inspector will visit on Thursday morning. Our last inspection, in March, went very well, and I would like to keep our excellent rating.

Before you leave on Wednesday night, please make sure that all food is labeled with the date it was prepared, and that the walk-in refrigerator is cleaned. Mr. Haddad will arrive one hour early on Thursday to check the storage areas.

The dining room will open at noon as usual. Thank you for your hard work.'''}],
   'qs': [
    ('suy', 'Where does the memo most likely appear?', ['At a restaurant', 'At a grocery store', 'At a hospital', 'At a city government office'],
     'Người gửi là bếp trưởng, người nhận là nhân viên bếp, có «dining room» mở cửa buổi trưa → nhà hàng.', ['As you know, the city health inspector will visit', 'The dining room will open at noon as usual.']),
    ('suy', 'What is suggested about the previous inspection?', ['The business received a good result.', 'It was canceled at the last minute.', 'It took place in the evening.', 'Mr. Haddad was absent.'],
     '«went very well… keep our excellent rating» → kết quả tốt.', 'Our last inspection, in March, went very well'),
    ('suy', 'What will Mr. Haddad most likely do on Thursday?', ['Come to work earlier than usual', 'Meet the inspector at city hall', 'Prepare lunch for the inspector', 'Label all of the food'],
     '«will arrive one hour early on Thursday» → đi làm **sớm hơn thường lệ**. (D) là việc của mọi người tối thứ Tư.', 'Mr. Haddad will arrive one hour early on Thursday'),
   ],
   'vn': 'Bếp trưởng báo thanh tra y tế đến sáng thứ Năm; lần trước (tháng 3) đạt tốt. Tối thứ Tư phải dán ngày lên mọi món và lau tủ lạnh lớn. Anh Haddad đến sớm một tiếng để kiểm tra kho. Phòng ăn vẫn mở lúc trưa.'},
  {'docs': [{'kind': 'e-mail', 'head': [('To', 'Linh Tran'), ('From', 'Sofia Mendes'), ('Date', 'January 18'), ('Subject', 'Your visit to Lisbon')],
     'text': '''Dear Ms. Tran,

I was delighted to hear that you will be joining our Lisbon office for the three-month exchange program starting February 3. As your local contact, I have arranged a furnished apartment for you just ten minutes' walk from the office.

On your first morning, please come to the reception desk on the fourth floor, where I will give you your security pass. After that, I will introduce you to the design team you will be working with.

You mentioned that this will be your first time in Portugal. If you would like, my colleague Rui can meet you at the airport. Just send me your flight details.

Warm regards,
Sofia Mendes'''}],
   'qs': [
    ('suy', 'Who most likely is Ms. Tran?', ['An employee from another branch', 'A new client of the company', 'A real estate agent', 'A tour guide in Lisbon'],
     '«joining our Lisbon office for the three-month **exchange program**» + làm với nhóm thiết kế → nhân viên **chi nhánh khác** sang trao đổi.', 'joining our Lisbon office for the three-month exchange program'),
    ('suy', 'What is implied about Ms. Tran?', ['She has never visited Portugal.', 'She speaks Portuguese fluently.', 'She will rent a car in Lisbon.', 'She has met Rui before.'],
     '«this will be your first time in Portugal» → chưa từng đến.', 'this will be your first time in Portugal'),
    ('suy', 'What will Ms. Tran most likely do next?', ['Send her travel information', 'Book a hotel room', 'Call the reception desk', 'Contact the design team'],
     'Lời đề nghị cuối: «Just send me your flight details» → việc tiếp theo là **gửi thông tin chuyến bay**. (B) sai: căn hộ đã được thuê sẵn.', 'Just send me your flight details.'),
   ],
   'vn': 'Chị Mendes chào đón chị Tran sang văn phòng Lisbon 3 tháng theo chương trình trao đổi từ 3/2: đã thuê sẵn căn hộ gần văn phòng; sáng đầu tiên lên lễ tân tầng 4 nhận thẻ rồi gặp nhóm thiết kế. Lần đầu đến Bồ Đào Nha nên có thể nhờ Rui đón ở sân bay.'},
  {'docs': [{'kind': 'notice', 'title': 'Attention Shoppers', 'head': [],
     'text': '''Starting Monday, October 6, Fernwood Market will no longer provide plastic bags at the checkout. This change follows a new city regulation that will take effect on that date.

Paper bags will be available for 10 cents each. Customers who bring their own bags will receive 5 cents off their purchase for every bag used.

To help with the change, we will give away a free cotton shopping bag to each of the first 200 customers on October 6. Thank you for helping us keep Fernwood clean.'''}],
   'qs': [
    ('suy', 'For whom is the notice most likely intended?', ['Customers of a grocery store', 'Employees at a bag factory', 'City government officials', 'Delivery drivers'],
     '«Attention **Shoppers**», «at the checkout», «purchase» → khách mua hàng ở siêu thị.', 'will no longer provide plastic bags at the checkout'),
    ('suy', 'Why is Fernwood Market making the change?', ['It must follow a local rule.', 'Plastic bags have become too expensive.', 'Customers complained about the bags.', 'It is opening a new branch.'],
     '«follows a new city **regulation**» = luật địa phương.', 'This change follows a new city regulation'),
    ('suy', 'What is suggested about the cotton bags?', ['A limited number will be given away.', 'They will be sold for 10 cents.', 'They are made in Fernwood.', 'They will be available every Monday.'],
     '«the first 200 customers» → số lượng **có hạn**. (B) sai: 10 cent là giá túi giấy.', 'to each of the first 200 customers'),
   ],
   'vn': 'Từ thứ Hai 6/10 siêu thị Fernwood ngừng phát túi nhựa theo quy định mới của thành phố. Túi giấy 10 cent; mang túi riêng được giảm 5 cent mỗi túi. 200 khách đầu tiên ngày 6/10 được tặng túi vải.'},
 ],
},
]
