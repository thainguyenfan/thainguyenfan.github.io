from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 3
{
 'no': 3, 'slug': 'tu-noi-giua-cau', 'bg': '+ ↔ →', 'freq': '2–3 câu / đề',
 'title': 'Từ nối giữa hai câu',
 'short': 'However, Therefore, In addition… gắn dấu + ↔ → cho hai câu',
 'lead': 'Chỗ trống đứng đầu câu, ngay sau dấu chấm và trước dấu phẩy: đó là trạng từ liên kết. Cả bốn đáp án đều đúng ngữ pháp, chỉ một đáp án đúng với quan hệ giữa câu trước và câu sau.',
 'goal': 'gắn đúng dấu quan hệ cho hai câu trong 5 giây',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Che chỗ trống, đọc hai câu, gắn một dấu', 'b': [
    ('tree', 'Câu trước ___, câu sau. Câu sau so với câu trước là…', [
      ('+ thêm ý cùng chiều', 'In addition · Moreover · Furthermore · Also', 'c', '«Rooms are cheap. **In addition**, breakfast is free.»'),
      ('↔ ngược chiều', 'However · Nevertheless · On the other hand', 'c', '«Sales rose. **However**, profits fell.»'),
      ('→ kết quả', 'Therefore · As a result · Consequently', 'c', '«It rained. **As a result**, the race was delayed.»'),
      ('⊂ ví dụ', 'For example · For instance', 'c', '«We offer perks. **For example**, free parking.»'),
      ('⇄ thay vào đó', 'Instead · Rather', 'c', '«We won\'t mail it. **Instead**, we\'ll e-mail it.»'),
    ], 'Dấu do **bạn** gắn sau khi đọc hai câu. Gắn xong mới nhìn đáp án: chỉ một từ có đúng dấu đó.'),
    ('mnemo', '+  ↔  →  ⊂  ⇄', 'Năm dấu cho năm nhóm. Tập gắn dấu bằng mắt ở mọi đoạn văn bạn đọc, kể cả khi không có chỗ trống.'),
  ]},
  {'k': 'Nhóm dễ nhầm', 'h': 'Những từ nối “khó tính” hay làm bẫy', 'b': [
    ('tbl', ['Từ nối', 'Nghĩa', 'Dùng khi', 'Ví dụ'], [
      ['Otherwise', 'nếu không thì', 'câu trước là yêu cầu/điều kiện', '«Register by May 1. **Otherwise**, you will pay more.»'],
      ['Instead', 'thay vào đó', 'câu trước có phủ định (not, no, canceled)', '«The talk was canceled. **Instead**, a video will be shown.»'],
      ['In fact', 'thật ra, hơn thế', 'câu sau nhấn mạnh/đẩy mạnh câu trước', '«The app is popular. **In fact**, it has 2 million users.»'],
      ['Meanwhile · In the meantime', 'trong lúc chờ', 'hai việc song song, thường khi chờ sửa chữa', '«Repairs begin Monday. **In the meantime**, use the side door.»'],
      ['Afterward · Then', 'sau đó', 'trình tự thời gian', '«Lunch is at noon. **Afterward**, we will tour the plant.»'],
      ['Even so · Still', 'dù vậy', '↔ giống However', '«The price is high. **Even so**, it sells well.»'],
      ['Likewise · Similarly', 'tương tự', '+ hai việc giống nhau', '«Staff must wear badges. **Likewise**, visitors must sign in.»'],
      ['In short · Overall', 'tóm lại', 'câu cuối gói ý', '«**Overall**, the event was a success.»'],
    ]),
    ('note', '«Otherwise» và «Instead» bị dùng làm bẫy nhiều nhất. Mẹo: «Otherwise» = «If not, …» (thử thay vào xem có nghĩa không). «Instead» cần câu trước có ý **không/huỷ/không chọn**.'),
  ]},
  {'k': 'Dấu câu', 'h': 'Trạng từ liên kết hay liên từ? Nhìn dấu chấm', 'b': [
    ('formula', [
      ('Part 6 hay gặp: bắt đầu câu mới', [('Câu trước', '', 'v'), ('.', 'dấu chấm', 'x'), ('___ ,', 'However / Therefore…', 'd'), ('câu sau', '', 'v')]),
      ('Liên từ: nối hai vế trong một câu', [('Vế 1', '', 'v'), ('because · although · while', 'không có dấu chấm', 'c'), ('vế 2', '', 'v')]),
    ], 'Chỗ trống đứng **sau dấu chấm, trước dấu phẩy** → loại ngay «although, because, despite, so that».'),
  ]},
 ],
 'tasks': [
  sort('Gắn dấu: từ nối này thuộc nhóm nào?', [('+ thêm', 'a'), ('↔ ngược', 'v'), ('→ kết quả', 'n'), ('⊂ ví dụ', 'd')], [
      ['In addition', 'Moreover', 'Furthermore', 'Also', 'Likewise'],
      ['However', 'Nevertheless', 'On the other hand', 'Even so'],
      ['Therefore', 'As a result', 'Consequently', 'Accordingly'],
      ['For example', 'For instance', 'In particular'],
  ]),
  speed('Thử thách: đọc hai câu, gắn dấu', [('+ thêm', 'a'), ('↔ ngược', 'v'), ('→ kết quả', 'n')], [
      [('The hotel has a pool. ___, it offers free Wi-Fi.', 'In addition'), ('The job pays well. ___, it offers flexible hours.', 'Moreover'), ('Our staff are friendly. ___, they are experts.', 'Furthermore'), ('The course is free. ___, lunch is included.', 'Also')],
      [('Sales rose. ___, profits fell.', 'However'), ('The price is high. ___, demand is strong.', 'Even so'), ('The plan is cheap. ___, it is slow.', 'On the other hand'), ('We tried hard. ___, we missed the deadline.', 'Nevertheless')],
      [('The road was closed. ___, we arrived late.', 'As a result'), ('Demand grew. ___, we hired more staff.', 'Therefore'), ('The printer broke. ___, the report was delayed.', 'Consequently'), ('Costs went up. ___, prices will rise.', 'As a result')],
  ], secs=50),
  fill('Kéo từ nối vào giữa hai câu', [
      ('Please submit your form by Friday. ___, your request cannot be processed.', 'Otherwise'),
      ('The outdoor concert has been canceled. ___, a short film will be shown indoors.', 'Instead'),
      ('The elevator will be repaired on Monday. ___, please use the stairs.', 'In the meantime'),
      ('Our new app is popular. ___, it was downloaded 1 million times in a week.', 'In fact'),
      ('The tour starts at 10 A.M. ___, guests will have lunch at the café.', 'Afterward'),
  ], ['However', 'For example', 'Therefore']),
  match('Nối từ nối với “câu thử” của nó', [
      ('Otherwise', '= If not, …'), ('Instead', '= Thay vì điều vừa nói, …'), ('In fact', '= Thật ra còn hơn thế, …'),
      ('In the meantime', '= Trong lúc chờ việc đó, …'), ('Accordingly', '= Vì vậy, làm cho phù hợp, …'), ('For instance', '= Ví dụ như, …'),
  ]),
  insert('Chèn câu có từ nối vào đúng chỗ', [
      (['Our café will close early on Friday for a private event.', 'Regular hours will resume on Saturday.', 'We apologize for any inconvenience.'], 1,
       'However, takeout orders will still be available until 3 P.M.', '«However» báo hiệu ↔: đóng cửa sớm **nhưng** vẫn bán mang đi. Đặt ngay sau câu nói về đóng cửa.'),
      (['Membership offers many benefits.', 'In addition, members receive a free monthly newsletter.'], 1,
       'For example, members get 10 percent off all purchases.', '«For example» phải đứng ngay sau câu nêu ý chung («many benefits»); «In addition» sau đó thêm một lợi ích nữa.'),
  ]),
 ],
 'ps': [
  {'kind': 'notice', 'title': 'Attention, Hartfield Apartments Residents', 'head': [('Date', 'August 18')],
   'text': '''The water supply to Buildings C and D will be shut off on Tuesday, August 26, from 9 A.M. to 4 P.M. so that workers can replace an old main pipe. [1], residents will not be able to use sinks, showers, or washing machines during these hours.

We understand that this is an inconvenience. [2], we will set up a water station with free bottled water in the lobby of Building C. [3]

If the work is finished early, water service will be [4] immediately. Thank you for your understanding.''',
   'qs': [
    ('noi', ['As a result', 'For example', 'Nevertheless', 'Otherwise'], 'Câu trước: cắt nước → câu sau: không dùng được bồn rửa, vòi sen. Quan hệ **→ kết quả** → As a result.'),
    ('noi', ['Therefore', 'Otherwise', 'Instead', 'Similarly'], 'Chúng tôi hiểu là bất tiện → **vì vậy** đặt trạm nước miễn phí. Quan hệ → → Therefore.'),
    ('chen', ['Residents may take up to six bottles per household.', 'The new pipe was installed last month.', 'Building D has the largest apartments in the complex.', 'Please pay your water bill by the end of the month.'],
     'Câu trước nói về **nước đóng chai miễn phí**; câu chèn nói rõ mỗi hộ được lấy bao nhiêu. (B) mâu thuẫn: ống sẽ được thay ngày 26/8. (C), (D) lạc đề.'),
    ('vung', ['restored', 'repeated', 'reserved', 'refused'], 'Sửa xong sớm thì dịch vụ nước được **khôi phục** (restored). Các từ còn lại cùng đầu «re-» nhưng sai nghĩa.'),
   ],
   'vn': 'Cắt nước toà C và D ngày 26/8 (9h–16h) để thay ống chính. Ban quản lý đặt trạm nước đóng chai miễn phí ở sảnh toà C (tối đa 6 chai/hộ). Xong sớm thì có nước lại ngay.'},
  {'kind': 'e-mail', 'head': [('To', 'Workshop participants'), ('From', 'Priya Natarajan'), ('Date', 'March 20'), ('Subject', 'Change to Saturday\'s workshop')],
   'text': '''Dear participants,

Unfortunately, our guest speaker, Dr. Henrik Larsen, is unable to travel to Chicago this weekend because of a family matter. [1], he will give his talk on digital marketing by video link from Copenhagen. [2]

The schedule for the rest of the day remains the same. [3], lunch will be served at 12:30, and the afternoon group sessions will begin at 1:30.

Please arrive by 8:45 so that the workshop can begin [4] at 9:00.

Best regards,
Priya Natarajan''',
   'qs': [
    ('noi', ['Instead', 'Similarly', 'Moreover', 'For example'], 'Câu trước có ý **không thể** đến; câu sau: **thay vào đó** nói qua video → Instead.'),
    ('chen', ['A large screen will be set up in the main hall so that everyone can see him clearly.', 'Dr. Larsen will arrive at the airport on Friday evening.', 'Lunch has been canceled because of the schedule change.', 'Thank you for attending Dr. Larsen\'s talk last Saturday.'],
     '«him» móc vào Dr. Larsen, «screen» hợp với «video link». (B) mâu thuẫn: ông không đi được. (C) mâu thuẫn với đoạn sau (vẫn có bữa trưa). (D) sai thời gian.'),
    ('noi', ['For example', 'However', 'Instead', 'Otherwise'], 'Câu trước nêu ý chung «lịch còn lại giữ nguyên»; câu sau đưa **ví dụ cụ thể** (trưa 12:30, nhóm 1:30) → For example.'),
    ('loai', ['promptly', 'prompt', 'prompted', 'promptness'], 'Bổ nghĩa cho động từ «begin» → trạng từ **promptly** (đúng giờ).'),
   ],
   'vn': 'Diễn giả Larsen không đến Chicago được vì việc gia đình, thay vào đó sẽ nói qua video (có màn hình lớn ở hội trường). Lịch còn lại giữ nguyên; đến trước 8:45 để bắt đầu đúng 9:00.'},
  {'kind': 'advertisement', 'title': 'Sunrise Fitness: Now Open in Eastbrook!', 'head': [],
   'text': '''Looking for a gym that fits your busy schedule? Sunrise Fitness is open 24 hours a day, seven days a week. [1], members have access to more than 40 group classes each week, from yoga to indoor cycling.

Many gyms require a one-year contract. [2], Sunrise Fitness offers flexible month-to-month memberships that you can cancel at any time. [3]

To celebrate our grand opening, we are waiving the $50 [4] fee for anyone who joins before June 30. Visit us at 210 Harbor Avenue or sign up online at sunrisefit.com.''',
   'qs': [
    ('noi', ['In addition', 'However', 'As a result', 'Instead'], 'Mở cửa 24/7 **+** hơn 40 lớp nhóm: thêm một ưu điểm cùng chiều → In addition.'),
    ('noi', ['In contrast', 'Similarly', 'For instance', 'Therefore'], 'Phòng tập khác bắt ký hợp đồng một năm **↔** Sunrise cho đăng ký theo tháng. Quan hệ đối lập → In contrast.'),
    ('chen', ['There are no hidden charges or cancellation penalties.', 'Our yoga instructor has 15 years of experience.', 'The gym was closed for several months last year.', 'All members must sign a two-year agreement.'],
     'Tiếp ý «linh hoạt, huỷ bất cứ lúc nào» → không phí ẩn, không phạt huỷ. (B) lạc khỏi ý hợp đồng. (C) sai: phòng tập vừa khai trương. (D) mâu thuẫn trực tiếp.'),
    ('vung', ['registration', 'cancellation', 'parking', 'delivery'], 'Ưu đãi cho **người mới đăng ký** → miễn phí **đăng ký** (registration fee). «cancellation fee» đã nói là không có.'),
   ],
   'vn': 'Quảng cáo phòng tập Sunrise: mở 24/7, hơn 40 lớp nhóm mỗi tuần, đăng ký theo tháng, huỷ lúc nào cũng được, không phí ẩn. Khai trương: miễn phí đăng ký $50 nếu tham gia trước 30/6.'},
 ],
},
# ------------------------------------------------------------------ 4
{
 'no': 4, 'slug': 'dai-tu-va-quy-chieu', 'bg': 'it·they', 'freq': '1–2 câu / đề',
 'title': 'Đại từ và từ quy chiếu',
 'short': 'it, they, this, these, such: nhìn ngược lên tìm “chủ” của nó',
 'lead': 'Đại từ là cái bóng của một danh từ đã xuất hiện trước đó, có khi cách hai câu. Để chọn đúng, bạn phải tìm được danh từ ấy và xem nó số ít hay số nhiều, người hay vật.',
 'goal': 'tìm đúng danh từ mà đại từ thay thế',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Đại từ là cái bóng: nhìn ngược lên tìm người đứng trước', 'b': [
    ('chain', [
      ('s', '«Our company has ordered **two new printers** for the second floor.»'),
      ('l', '«two new printers» → số nhiều, vật'),
      ('s', '«**They** will be installed on Monday.»'),
      ('l', '«They» → «their»'),
      ('s', '«**Their** user manuals are available on the shared drive.»'),
    ], 'Mỗi đại từ có một sợi dây nối ngược về danh từ gốc. Tìm được dây, chọn được đáp án.', 'Chuỗi quy chiếu'),
    ('mnemo', '3 câu hỏi cho mọi đại từ: Số ít hay nhiều? Người hay vật? Đứng vai gì?', 'Vai: chủ ngữ (they) · tân ngữ (them) · sở hữu (their + danh từ) · đứng một mình (theirs) · phản thân (themselves).'),
  ]},
  {'k': 'Bảng tra', 'h': 'Những từ quy chiếu hay gặp trong Part 6', 'b': [
    ('tbl', ['Từ', 'Thay cho', 'Ví dụ'], [
      ['it · its', 'một vật, một công ty, một ý', '«The company … **its** new office»'],
      ['they · them · their', 'nhiều người/vật', '«Employees … **their** badges»'],
      ['this + danh từ', 'gói lại ý câu trước', '«Prices will rise. **This change** …»'],
      ['these / those + danh từ số nhiều', 'nhiều thứ vừa kể', '«a lamp, a desk and a chair. **These items** …»'],
      ['such + danh từ', 'loại như vừa nói', '«**Such** requests must be approved.»'],
      ['one / ones', 'một cái cùng loại', '«old laptops … new **ones**»'],
      ['the former / the latter', 'cái trước / cái sau (trong hai)', '«tea or coffee: **the latter** is popular»'],
      ['those who …', 'những người mà', '«**Those** who register early…»'],
    ]),
    ('note', 'Công ty, phòng ban, tổ chức dùng **it / its** (không dùng their). Nhân viên, khách hàng dùng **they / their**. «Each employee» là số ít nhưng thường dùng «their».'),
  ]},
  {'k': 'Ví dụ', 'h': 'Khi danh từ gốc ở cách hai câu', 'b': [
    ('ex', '«Ms. Diaz and Mr. Cho will lead the training. The session starts at 9 A.M. Please send ___ any questions in advance.»', ['them', 'him', 'it', 'her'], 0, [
      'Ai nhận câu hỏi? Người dẫn buổi học.',
      'Đi ngược hai câu: «Ms. Diaz **and** Mr. Cho» → hai người.',
      '«send ___ questions»: chỗ trống là tân ngữ → **them**.',
      '«it» là bẫy: nó trỏ tới «The session» ở câu ngay trước.']),
    ('train', [('Hartwell Bank', 'chủ ngữ · công ty', 'n'), ('→', '', 'x'), ('opened', 'động từ', 'v'), ('?its', 'sở hữu, số ít', 'r'), ('new branch', 'danh từ', 'n')], 'Công ty số ít → **its**, không phải «their».'),
  ]},
 ],
 'tasks': [
  spot('Bấm vào danh từ mà từ in hoa thay thế', [
      S('The *new* *tablets* arrived this morning. THEY will be given to the sales team.', '«They» = the new tablets (số nhiều, vật).'),
      S('*Ms.* *Tran* has been promoted. Please congratulate HER when you see her.', '«her» = Ms. Tran.'),
      S('*Bellmore* *Foods* will open a factory in Ohio. ITS products are sold in 20 countries.', 'Công ty → «its» = Bellmore Foods.'),
      S('There will be a *price* *increase* in May. THIS change will help pay for repairs.', '«This change» gói lại «a price increase».'),
  ], hint='Bấm vào từ (hoặc các từ) là danh từ gốc. Số bên cạnh cho biết cần bấm mấy từ.'),
  sort('Danh từ này đi với its hay their?', [('its', 'r'), ('their', 'r')], [
      ['the company', 'the committee', 'the museum', 'the city council', 'the new software'],
      ['the employees', 'our customers', 'all applicants', 'the managers', 'both teams'],
  ]),
  fill('Kéo từ quy chiếu đúng vào chỗ trống', [
      ('We received many suggestions. ___ ideas will be reviewed next week.', 'These'),
      ('The old chairs will be replaced with new ___ next month.', 'ones'),
      ('Prices will rise by 5 percent. ___ increase is due to higher fuel costs.', 'This'),
      ('___ who wish to attend must register by Friday.', 'Those'),
      ('Visitors must sign in. ___ rules apply to all guests.', 'These'),
  ], ['They', 'one', 'Them', 'It']),
  fix('Tìm đại từ sai (danh từ gốc ở câu trước)', [
      F('Kenmore Hotel recently renovated *their|its* lobby.', 'Khách sạn là một tổ chức số ít → «its».'),
      F('The interns will start Monday. Please give *him|them* a warm welcome.', '«The interns» số nhiều → «them».'),
      F('We sent the brochure yesterday. Please let us know when you receive *them|it*.', '«the brochure» số ít → «it».'),
      F('Ms. Patel and I reviewed the plan, and *us|we* approved it.', 'Chủ ngữ → «we».'),
  ]),
  flip('Thẻ lật: chọn đại từ', [
      ('The board met yesterday. ___ approved the budget. (it/they)', '«**It** approved…» (the board = một hội đồng, số ít). Tiếng Anh-Anh có thể dùng «they» nhưng TOEIC thường chọn «it».'),
      ('Laptops and tablets are on sale. ___ items are limited. (These/This)', '«**These** items» (số nhiều).'),
      ('The museum is closed today. ___ reopens on Friday.', '«**It** reopens…»'),
      ('Our staff are friendly. Ask ___ for help.', '«Ask **them**» (tân ngữ).'),
  ]),
 ],
 'ps': [
  {'kind': 'article', 'title': 'Hartwell Bank Opens Digital Branch', 'head': [],
   'text': '''PORTLAND, May 14 — Hartwell Bank has opened [1] first fully digital branch in downtown Portland. The branch has no tellers. [2], customers use touch screens and video calls to open accounts, apply for loans, and speak with financial advisers.

"Our customers told us they want faster service," said Hartwell's president, Monica Reyes. "We listened to [3]." [4]

The bank plans to open similar branches in Seattle and Boise next year.''',
   'qs': [
    ('dai', ['its', 'their', 'his', 'our'], 'Danh từ gốc là «Hartwell Bank» (một ngân hàng, số ít) → **its**. «our» chỉ dùng trong lời trích của người nói.'),
    ('noi', ['Instead', 'Moreover', 'Similarly', 'Afterward'], 'Câu trước có phủ định: «no tellers» → câu sau: **thay vào đó** dùng màn hình cảm ứng → Instead.'),
    ('dai', ['them', 'it', 'him', 'us'], '«We listened to ___»: nghe ai? «Our customers» ở câu trước, số nhiều → **them**.'),
    ('chen', ['Since the branch opened, the average wait time has dropped to under five minutes.', 'The branch will be closed for repairs next month.', 'Ms. Reyes previously worked as a teller for ten years.', 'Customers must visit a teller to open an account.'],
     'Câu chèn đưa bằng chứng cho «faster service». (B) không hợp ngữ cảnh. (C) lạc đề. (D) mâu thuẫn: chi nhánh không có giao dịch viên.'),
   ],
   'vn': 'Ngân hàng Hartwell mở chi nhánh số hoá đầu tiên ở Portland: không giao dịch viên, khách dùng màn hình cảm ứng và gọi video. Chủ tịch Reyes nói khách muốn nhanh hơn; thời gian chờ giảm còn dưới 5 phút. Năm sau mở thêm ở Seattle và Boise.'},
  {'kind': 'e-mail', 'head': [('To', 'All department heads'), ('From', 'Felix Wagner, Office Manager'), ('Date', 'November 3'), ('Subject', 'Old equipment')],
   'text': '''Dear department heads,

As part of our office upgrade, we will replace all desktop computers on the fourth floor next week. The old machines will not be thrown away. [1] will be donated to Lakeview Community School.

If your department has any other unused equipment, such as monitors or keyboards, please list [2] on the form attached to this e-mail. [3] items will be collected along with the computers on Friday. [4]

Thank you,
Felix Wagner''',
   'qs': [
    ('dai', ['They', 'It', 'Those who', 'This'], 'Danh từ gốc: «The old machines» (số nhiều, vật), làm chủ ngữ → **They**.'),
    ('dai', ['them', 'it', 'its', 'theirs'], 'Liệt kê cái gì? «any other unused equipment, such as monitors or keyboards» → nhiều món → tân ngữ **them**.'),
    ('dai', ['These', 'This', 'Such a', 'That'], '«___ items» số nhiều → **These**. «This/That» đi với danh từ số ít; «Such a» cũng vậy.'),
    ('chen', ['Please return the completed form to me by Wednesday.', 'The new computers were installed last month.', 'Lakeview Community School was founded in 1952.', 'Monitors are no longer used in our office.'],
     'C3 “Cần bạn làm”: nộp lại mẫu (form) trước thứ Tư, để kịp gom vào thứ Sáu. (B) sai thời gian: máy mới sẽ thay tuần sau. (C) lạc đề. (D) mâu thuẫn: vừa nhắc tới monitors.'),
   ],
   'vn': 'Tuần sau thay toàn bộ máy tính tầng 4; máy cũ được tặng trường Lakeview. Phòng nào có thiết bị không dùng (màn hình, bàn phím) thì ghi vào mẫu đính kèm và nộp trước thứ Tư; thứ Sáu sẽ gom cùng máy tính.'},
  {'kind': 'web page', 'title': 'About Greenleaf Catering', 'head': [],
   'text': '''Greenleaf Catering was founded in 2012 by chefs Ana Moreno and Luis Ortega. [1] first job was a small wedding for 40 guests. Today, the company serves more than 300 events each year, from business lunches to large conferences.

All of our dishes are made with ingredients from local farms. [2] Our menus change with the seasons, so there is always something new to try.

We also understand that many guests have special dietary needs. Vegetarian, vegan, and gluten-free options are available at no extra charge. [3] options can be added to any menu.

Contact us today to request a free tasting. Our event planners will be happy to help [4] create the perfect meal for your event.''',
   'qs': [
    ('dai', ['Their', 'Its', 'His', 'Our'], 'Gốc: «chefs Ana Moreno and Luis Ortega» (hai người) → **Their**. «Its» chỉ dùng nếu gốc là công ty.'),
    ('chen', ['This allows us to serve the freshest food while supporting our community.', 'Most of our ingredients are imported from overseas.', 'The company was sold to a hotel chain in 2020.', 'Ms. Moreno studied engineering before becoming a chef.'],
     '«This» gói lại ý «nguyên liệu từ nông trại địa phương» → tươi và hỗ trợ cộng đồng. (B) mâu thuẫn trực tiếp. (C) mâu thuẫn với «Today, the company serves…». (D) lạc đề.'),
    ('dai', ['These', 'This', 'It', 'Each'], '«___ options» số nhiều, gói lại ba lựa chọn vừa kể → **These**.'),
    ('dai', ['you', 'them', 'him', 'it'], 'Người lên kế hoạch giúp **bạn** (người đọc trang web, người đang đặt tiệc) → **you**.'),
   ],
   'vn': 'Greenleaf Catering do hai đầu bếp Moreno và Ortega lập năm 2012, nay phục vụ hơn 300 sự kiện/năm. Nguyên liệu từ nông trại địa phương, thực đơn đổi theo mùa; có món chay, thuần chay, không gluten miễn phí. Liên hệ để nếm thử miễn phí.'},
 ],
},
]
