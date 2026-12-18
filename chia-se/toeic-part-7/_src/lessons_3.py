from h import F, S, O, sort, speed, fill, order, fix, spot, match, flip, typ, para, insert

LESSONS = [
# ------------------------------------------------------------------ 5
{
 'no': 5, 'slug': 'tu-dong-nghia', 'bg': '≈', 'freq': '2–4 câu / đề',
 'title': 'Từ đồng nghĩa: “closest in meaning”',
 'short': 'Từ quen, nghĩa lạ: thay đáp án vào câu rồi đọc lại',
 'lead': '«The word "cover" in paragraph 2, line 3, is closest in meaning to…». Từ được hỏi thường là từ rất quen nhưng mang một nghĩa ít gặp. Đáp án sai thường là nghĩa phổ biến nhất của từ đó.',
 'goal': 'chọn nghĩa theo câu, không theo trí nhớ',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Một từ, nhiều chiếc áo: chỉ chiếc hợp câu mới đúng', 'b': [
    ('chips', [
      ('cover', 'n', ['cover the cost = **pay for**', 'cover the topic = **discuss**', 'cover a shift = **work instead of**', 'cover the table = đậy']),
      ('address', 'v', ['address a problem = **deal with**', 'address the audience = **speak to**', 'address = địa chỉ']),
      ('run', 'a', ['run a store = **manage**', 'the offer runs until May = **lasts**', 'run an ad = **publish**', 'run = chạy']),
      ('figure', 'd', ['sales figures = **numbers**', 'a key figure = **person**', 'figure out = hiểu ra']),
      ('carry', 'r', ['we carry that brand = **sell, stock**', 'carry a bag = mang']),
      ('term', 'x', ['terms of the contract = **conditions**', 'a two-year term = **period**', 'a technical term = **word**']),
    ], 'Nghĩa **in đậm** là nghĩa TOEIC hay hỏi. Nghĩa thường ngày (chạy, mang, địa chỉ) thường là bẫy.'),
    ('mnemo', 'Thay vào, đọc lại, nghe có “trơn” không', 'Che từ gốc, đặt từng đáp án vào câu. Đáp án đúng giữ nguyên ý câu. Đừng chọn chỉ vì đó là nghĩa đầu tiên bạn thuộc.'),
  ]},
  {'k': 'Thêm từ hay ra', 'h': 'Những từ “đa nghĩa” TOEIC hay hỏi', 'b': [
    ('tbl', ['Từ', 'Câu ví dụ', 'Nghĩa trong câu'], [
      ['honor', '«We will **honor** the old price.»', 'giữ đúng, chấp nhận (accept)'],
      ['meet', '«to **meet** the requirements»', 'đáp ứng (satisfy)'],
      ['reflect', '«The price **reflects** the quality.»', 'thể hiện (show)'],
      ['secure', '«to **secure** funding»', 'có được (obtain)'],
      ['assume', '«to **assume** the role of manager»', 'đảm nhận (take on)'],
      ['observe', '«to **observe** the rules»', 'tuân theo (follow)'],
      ['credit', '«She was **credited** with the idea.»', 'ghi nhận công (recognize)'],
      ['subject', '«Prices are **subject** to change.»', 'có thể bị (likely to)'],
      ['outstanding', '«an **outstanding** balance»', 'chưa trả (unpaid)'],
      ['exercise', '«**exercise** caution»', 'thể hiện, dùng (use)'],
    ]),
    ('note', '«outstanding» trong «an outstanding payment» là **chưa thanh toán**, không phải “xuất sắc”. Đây là bẫy kinh điển.'),
  ]},
 ],
 'tasks': [
  match('Nối từ in đậm với nghĩa trong câu', [
      ('«The fee **covers** lunch and materials.»', 'pays for'),
      ('«We need to **address** these complaints.»', 'deal with'),
      ('«The promotion **runs** until June 30.»', 'lasts'),
      ('«Do you **carry** size 42?»', 'sell'),
      ('«Please pay the **outstanding** amount.»', 'unpaid'),
      ('«He will **assume** the director role.»', 'take on'),
  ]),
  speed('Thử thách: “cover” nghĩa nào?', [('pay for', 'v'), ('discuss', 'n'), ('work instead of', 'a')], [
      ['The grant covers all travel costs.', 'Insurance covers the repair.', 'The fee covers two meals.'],
      ['The lecture covers three topics.', 'The report covers sales in Asia.', 'Chapter 4 covers taxes.'],
      ['Can you cover my shift?', 'Tom will cover for Ana on Friday.', 'Who is covering the front desk today?'],
  ], secs=35),
  fill('Kéo đúng từ đồng nghĩa (giữ nguyên ý câu)', [
      ('Prices are ___ to change without notice. (subject)', 'likely'),
      ('All staff must ___ the safety rules. (observe)', 'follow'),
      ('We were able to ___ a loan from the bank. (secure)', 'obtain'),
      ('The new design ___ our company values. (reflects)', 'shows'),
      ('The applicant does not ___ the requirements. (meet)', 'satisfy'),
  ], ['watch', 'protect', 'think', 'join']),
  flip('Thẻ lật: nghĩa TOEIC của từ quen', [
      ('«We will **honor** your coupon.»', '= **accept** (chấp nhận, giữ đúng)'),
      ('«The sales **figures** are strong.»', '= **numbers**'),
      ('«The **terms** of the agreement»', '= **conditions**'),
      ('«Dr. Kim is a leading **figure** in medicine.»', '= **person**'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'e-mail', 'head': [('To', 'Ravi Shah'), ('From', 'Carla Jensen'), ('Date', 'April 22'), ('Subject', 'Conference sponsorship')],
     'text': '''Dear Mr. Shah,

Thank you for agreeing to speak at this year's Green Building Summit. We are pleased to confirm that the summit will cover your hotel stay for two nights as well as your round-trip train ticket.

Your session will address the challenges of designing energy-efficient schools. We expect around 150 attendees, many of whom are architects and city planners.

Please send us a short biography and a photo by May 1 so that we can include them in the printed program.

Best regards,
Carla Jensen
Summit Coordinator'''}],
   'qs': [
    ('dong', 'In paragraph 1, line 2, the word "cover" is closest in meaning to', ['pay for', 'discuss', 'protect', 'hide'],
     '«the summit will **cover** your hotel stay… and train ticket» → hội nghị **trả tiền** cho khách sạn và vé tàu.', 'the summit will cover your hotel stay'),
    ('dong', 'In paragraph 2, line 1, the word "address" is closest in meaning to', ['deal with', 'speak to', 'locate', 'write on'],
     '«Your session will **address** the challenges…» → bài nói **bàn về, xử lý** những thách thức. «speak to» là nghĩa “nói với khán giả”, không hợp vì tân ngữ là «the challenges».', 'Your session will address the challenges'),
    ('muc', 'Why was the e-mail sent?', ['To confirm arrangements for a speaker', 'To invite someone to apply for a job', 'To request payment for a ticket', 'To announce a change of venue'],
     'Cảm ơn đã nhận lời nói, xác nhận chi phí, nội dung bài, xin tiểu sử → **xác nhận sắp xếp cho diễn giả**.', 'We are pleased to confirm'),
   ],
   'vn': 'Ban tổ chức hội nghị Green Building cảm ơn ông Shah nhận lời nói chuyện, xác nhận trả 2 đêm khách sạn và vé tàu khứ hồi. Bài nói về thách thức thiết kế trường học tiết kiệm năng lượng, khoảng 150 người nghe. Gửi tiểu sử và ảnh trước 1/5.'},
  {'docs': [{'kind': 'article', 'title': 'Local Grocer Marks 25 Years', 'head': [],
     'text': '''DUNMORE, July 7 — Hillside Grocers celebrated its 25th anniversary on Saturday with live music and free samples. The store was founded by brothers Ahmed and Karim Nasser, who still run it today.

When the store first opened, it carried only fruit and vegetables from nearby farms. Today, it stocks more than 4,000 products, but local produce remains its most popular section.

"Our customers trust us because we have never changed our approach," said Ahmed Nasser. "We buy directly from farmers and pass the savings on to shoppers." The store's sales figures support his claim: revenue has risen every year for the past decade.'''}],
   'qs': [
    ('dong', 'In paragraph 1, line 3, the word "run" is closest in meaning to', ['manage', 'hurry', 'continue', 'race'],
     '«brothers… who still **run** it today» → vẫn **quản lý** cửa hàng.', 'who still run it today'),
    ('dong', 'In paragraph 2, line 1, the word "carried" is closest in meaning to', ['sold', 'lifted', 'delivered', 'transported'],
     '«it **carried** only fruit and vegetables» → chỉ **bán** rau quả. Câu sau dùng «stocks» cùng nghĩa.', 'it carried only fruit and vegetables'),
    ('dong', 'In paragraph 3, line 3, the word "figures" is closest in meaning to', ['numbers', 'people', 'shapes', 'ideas'],
     '«sales **figures**» = **số liệu** doanh số.', 'The store\'s sales figures support his claim'),
    ('not', 'What is NOT mentioned about Hillside Grocers?', ['It has opened a second store.', 'Its owners are related.', 'It buys from farmers directly.', 'Its income has grown for ten years.'],
     'Có: hai anh em (B), mua thẳng từ nông dân (C), doanh thu tăng 10 năm (D). Không nhắc cửa hàng thứ hai.', ['brothers Ahmed and Karim Nasser', 'We buy directly from farmers', 'revenue has risen every year for the past decade']),
   ],
   'vn': 'Cửa hàng Hillside Grocers của hai anh em Nasser mừng 25 năm. Ban đầu chỉ bán rau quả nông trại gần đó, nay có hơn 4.000 mặt hàng. Họ mua thẳng từ nông dân, doanh thu tăng đều 10 năm.'},
  {'docs': [{'kind': 'letter', 'head': [('To', 'Mr. Peter Walsh'), ('Date', 'November 12')],
     'text': '''Dear Mr. Walsh,

Our records show that your account has an outstanding balance of $240 for services provided in September. According to the terms of your contract, payment was due on October 31.

We understand that mistakes happen. If you have already sent your payment, please disregard this letter. Otherwise, we ask that you pay the full amount by November 30. After that date, a late fee of $15 will be added.

If you have any questions, please contact our billing department at 555-0175.

Sincerely,
Lena Ortiz
Billing Department, Clearpoint Internet'''}],
   'qs': [
    ('dong', 'In paragraph 1, line 1, the word "outstanding" is closest in meaning to', ['unpaid', 'excellent', 'noticeable', 'additional'],
     '«an **outstanding** balance… payment was due» → số tiền **chưa trả**. «excellent» là nghĩa thường gặp → bẫy kinh điển.', 'your account has an outstanding balance of $240'),
    ('dong', 'In paragraph 1, line 2, the word "terms" is closest in meaning to', ['conditions', 'words', 'periods', 'relations'],
     '«the **terms** of your contract» = **điều khoản**, điều kiện của hợp đồng.', 'According to the terms of your contract'),
    ('suy', 'What is suggested about Mr. Walsh?', ['He may have already paid.', 'He has canceled his contract.', 'He works in a billing department.', 'He was charged a late fee in September.'],
     '«If you have already sent your payment, please disregard this letter» → có thể ông **đã trả** rồi. Các đáp án khác không có căn cứ.', 'If you have already sent your payment, please disregard this letter.'),
   ],
   'vn': 'Nhà mạng Clearpoint nhắc ông Walsh còn nợ $240 tiền dịch vụ tháng 9, hạn theo hợp đồng là 31/10. Nếu đã trả thì bỏ qua thư; nếu chưa thì trả trước 30/11, sau đó cộng phí trễ $15.'},
 ],
},
# ------------------------------------------------------------------ 6
{
 'no': 6, 'slug': 'y-nguoi-viet-trong-tin-nhan', 'bg': '💬', 'freq': '2 câu / đề',
 'title': 'Ý người viết trong tin nhắn',
 'short': '“What does she mean when she writes …?” Đọc câu ngay trước đó',
 'lead': 'Mỗi đề có 2 đoạn chat với câu hỏi «At 10:42 A.M., what does Mr. X mean when he writes, "I\'m on it"?». Câu được trích thường là một câu nói ngắn rất đời thường. Nghĩa của nó phụ thuộc vào câu người kia vừa nói.',
 'goal': 'hiểu câu nói tắt dựa vào câu trước nó',
 'secs': [
  {'k': 'Hình nhớ', 'h': 'Câu trả lời ngắn chỉ có nghĩa khi đặt cạnh câu hỏi', 'b': [
    ('chain', [
      ('s', '«**Anna (9:14):** Has anyone sent the invoice to Delmar yet?»'),
      ('l', 'câu ngay trước: một câu hỏi / một lời nhờ'),
      ('q', '«**Ben (9:15):** I\'m on it.»'),
      ('l', '→ «Tôi đang làm việc đó» = Ben sẽ gửi hoá đơn'),
      ('s', '«**Anna (9:15):** Great, thanks!»'),
    ], 'Cùng câu «I\'m on it», nếu câu trước là «Who can fix the printer?» thì nghĩa là Ben sẽ **sửa máy in**. Đáp án đúng luôn gắn với **việc cụ thể** ở câu trước.', 'Đọc lên một dòng'),
    ('mnemo', 'Đọc lên một dòng, đọc xuống một dòng', 'Dòng trên cho biết câu trích **trả lời cái gì**. Dòng dưới xác nhận người kia **hiểu nó thế nào** («Great, thanks!» → đó là lời đồng ý).'),
  ]},
  {'k': 'Từ điển câu nói tắt', 'h': 'Những câu chat hay bị hỏi nhất', 'b': [
    ('tbl', ['Câu trích', 'Nghĩa thường gặp'], [
      ['«I\'m on it.» / «I\'ll take care of it.» / «Leave it to me.»', 'Tôi sẽ làm việc đó (nhận việc)'],
      ['«Sure thing.» / «You bet.» / «No problem.» / «Will do.»', 'Đồng ý, sẵn lòng'],
      ['«That works (for me).»', 'Lịch/đề xuất đó được, tôi đồng ý'],
      ['«Count me in.»', 'Tôi tham gia'],
      ['«I\'d rather not.» / «Not this time.»', 'Từ chối lịch sự'],
      ['«Tell me about it.»', 'Tôi cũng thấy y như vậy (đồng cảm), KHÔNG phải “kể tôi nghe”'],
      ['«I wouldn\'t worry about it.»', 'Đừng lo, không vấn đề gì'],
      ['«That\'s a relief.»', 'Thật nhẹ nhõm (tin tốt sau lo lắng)'],
      ['«Good call.»', 'Quyết định hay đấy'],
      ['«I\'m afraid not.»', 'Tiếc là không'],
      ['«Not yet.»', 'Chưa (sẽ làm sau)'],
      ['«It\'s up to you.»', 'Bạn quyết định'],
    ]),
    ('note', 'Đáp án sai thường hiểu **theo nghĩa đen**: «Tell me about it» → “He wants more details”. Trong chat công việc, nó gần như luôn là đồng cảm: “Tôi cũng gặp vậy”.'),
  ]},
 ],
 'tasks': [
  match('Nối câu chat với ý thật sự', [
      ('«I\'m on it.»', 'I will handle the task.'),
      ('«That works for me.»', 'I agree with the proposed time.'),
      ('«Tell me about it.»', 'I have had the same experience.'),
      ('«Count me in.»', 'I want to participate.'),
      ('«Good call.»', 'That was a smart decision.'),
      ('«I wouldn\'t worry about it.»', 'It is not a serious problem.'),
  ]),
  speed('Thử thách: đồng ý, từ chối hay đồng cảm?', [('Đồng ý / nhận làm', 'a'), ('Từ chối', 'v'), ('Đồng cảm', 'n')], [
      ['Sure thing.', 'Will do.', 'You bet.', 'Leave it to me.', 'That works.', 'Count me in.'],
      ['I\'d rather not.', 'I\'m afraid not.', 'Not this time.', 'I\'ll have to pass.'],
      ['Tell me about it.', 'I know what you mean.', 'Same here.', 'I feel the same way.'],
  ], secs=40),
  insert('Đặt câu trích vào đúng chỗ trong đoạn chat', [
      (['Mia (2:01): The client moved our meeting to 4 P.M.', 'Mia (2:02): Can you still make it?', 'Mia (2:03): Great. I\'ll book Room B.'], 2,
       'Jon (2:02): That works.', '«That works» trả lời câu hỏi «Can you still make it?» và được xác nhận bằng «Great».'),
      (['Lee (8:40): Traffic on Route 9 is terrible this morning.', 'Lee (8:42): I\'ll be about 15 minutes late.', 'Kim (8:42): No problem, we\'ll start without you.'], 1,
       'Kim (8:41): Tell me about it. I was stuck there for an hour yesterday.', '«Tell me about it» = đồng cảm, ngay sau lời than kẹt xe.'),
  ]),
 ],
 'ps': [
  {'docs': [{'kind': 'text-message chain', 'head': [],
     'text': '''Nadia Rahman (10:38 A.M.): Hi Owen, the projector in Meeting Room 3 isn't working, and the clients from Brightway arrive at 11.
Owen Fisher (10:39 A.M.): I'm on it. Is it the bulb again?
Nadia Rahman (10:40 A.M.): I'm not sure. The screen just stays blue.
Owen Fisher (10:41 A.M.): Probably the cable. I'll bring a new one from the storage room.
Nadia Rahman (10:42 A.M.): Thanks! If it can't be fixed, we could move to Room 5.
Owen Fisher (10:44 A.M.): Good call. Room 5 is free all morning, so let's keep it as a backup.'''}],
   'qs': [
    ('chat', 'At 10:39 A.M., what does Mr. Fisher mean when he writes, "I\'m on it"?', ['He will deal with the projector problem.', 'He is already in Meeting Room 3.', 'He will meet the clients from Brightway.', 'He has replaced the bulb.'],
     'Câu ngay trước: máy chiếu hỏng → «I\'m on it» = **tôi sẽ xử lý**. (B) hiểu nghĩa đen «on». (D) sai: anh còn đang hỏi có phải bóng đèn không.', ["the projector in Meeting Room 3 isn't working", "I'm on it."]),
    ('chat', 'At 10:44 A.M., what does Mr. Fisher most likely mean when he writes, "Good call"?', ['He thinks Ms. Rahman made a sensible suggestion.', 'He wants Ms. Rahman to phone the clients.', 'He has finished repairing the projector.', 'He believes the clients will arrive late.'],
     'Câu trước: đề xuất dời sang phòng 5 → «Good call» = **ý hay**; câu sau xác nhận giữ phòng 5 làm dự phòng. (B) hiểu nghĩa đen «call».', ['we could move to Room 5', 'Good call.']),
    ('suy', 'What will Mr. Fisher most likely do next?', ['Get a cable from a storage area', 'Buy a new projector', 'Cancel the meeting', 'Clean Meeting Room 5'],
     '«I\'ll bring a new one from the storage room» → lấy cáp mới từ kho.', "I'll bring a new one from the storage room"),
   ],
   'vn': 'Máy chiếu phòng họp 3 hỏng (màn hình xanh) trong khi khách tới lúc 11 giờ. Owen nhận xử lý, nghĩ do cáp nên lấy cáp mới trong kho. Nadia đề xuất chuyển sang phòng 5 nếu không sửa được; Owen khen ý hay và giữ phòng 5 dự phòng.'},
  {'docs': [{'kind': 'online chat', 'head': [],
     'text': '''Grace Liu (2:15 P.M.): Team, the printing company says our new brochures won't be ready until Monday.
Daniel Ortiz (2:16 P.M.): Monday? The trade show starts on Saturday!
Grace Liu (2:17 P.M.): I know. Their main machine broke down this morning.
Yuki Sato (2:18 P.M.): Tell me about it. Last year the same thing happened with our banners.
Daniel Ortiz (2:19 P.M.): Could we print a smaller number somewhere else?
Grace Liu (2:21 P.M.): Quickprint on Fifth Street can do 300 copies by Friday, but it costs more.
Daniel Ortiz (2:22 P.M.): That's fine. It's worth the extra cost.
Grace Liu (2:23 P.M.): Will do. I'll send them the file now.'''}],
   'qs': [
    ('chat', 'At 2:18 P.M., what does Ms. Sato most likely mean when she writes, "Tell me about it"?', ['She has had a similar problem before.', 'She wants more information about the machine.', 'She would like Ms. Liu to call the printer.', 'She is not aware of the trade show.'],
     '«Tell me about it» + «Last year the same thing happened…» → **đồng cảm**: cô cũng từng gặp. (B) là nghĩa đen, bẫy kinh điển.', ['Tell me about it.', 'Last year the same thing happened with our banners.']),
    ('chat', 'At 2:23 P.M., what does Ms. Liu mean when she writes, "Will do"?', ['She will place an order with Quickprint.', 'She will cancel the trade show.', 'She will repair the printing machine.', 'She will reduce the cost of the brochures.'],
     'Daniel vừa đồng ý trả thêm tiền → «Will do» = cô sẽ **đặt in ở Quickprint**; câu sau «send them the file» xác nhận.', ['Will do.', "I'll send them the file now."]),
    ('chi', 'Why will the brochures from the original company be late?', ['A machine stopped working.', 'The file was sent too late.', 'The company ran out of paper.', 'The order was too large.'],
     '«Their main machine broke down this morning» = một **máy ngừng hoạt động**.', 'Their main machine broke down this morning.'),
   ],
   'vn': 'Xưởng in báo tờ rơi mới phải thứ Hai mới xong vì máy chính hỏng, trong khi hội chợ bắt đầu thứ Bảy. Yuki kể năm ngoái cũng bị như vậy. Quickprint in được 300 bản trước thứ Sáu, đắt hơn; Daniel đồng ý, Grace gửi file ngay.'},
  {'docs': [{'kind': 'text-message chain', 'head': [],
     'text': '''Marcus Bell (7:52 A.M.): Morning, Priya. Are you still able to cover the front desk this afternoon? My dentist appointment is at 2.
Priya Desai (7:55 A.M.): Sure thing. What time do you need to leave?
Marcus Bell (7:56 A.M.): Around 1:30. I should be back by 4.
Priya Desai (7:58 A.M.): No problem. Is there anything special I should know?
Marcus Bell (7:59 A.M.): A delivery from Ardent Furniture is coming at 3. Someone needs to sign for it.
Priya Desai (8:01 A.M.): I wouldn't worry about it. I've done that plenty of times.'''}],
   'qs': [
    ('chat', 'At 7:55 A.M., what does Ms. Desai mean when she writes, "Sure thing"?', ['She agrees to work at the front desk.', 'She is certain about the appointment time.', 'She will go to the dentist with Mr. Bell.', 'She has already signed for a delivery.'],
     'Câu trước: «Are you still able to cover the front desk?» → «Sure thing» = **đồng ý** trực thay.', ['Are you still able to cover the front desk this afternoon?', 'Sure thing.']),
    ('dong', 'In the message sent at 7:52 A.M., the word "cover" is closest in meaning to', ['take responsibility for', 'pay for', 'report on', 'protect'],
     '«cover the front desk» = trực thay, **chịu trách nhiệm** quầy lễ tân khi người kia vắng.', 'cover the front desk'),
    ('chat', 'At 8:01 A.M., what does Ms. Desai imply when she writes, "I wouldn\'t worry about it"?', ['She is familiar with receiving deliveries.', 'She thinks the delivery will be canceled.', 'She does not plan to be at the desk at 3.', 'She is worried about the furniture.'],
     'Câu sau: «I\'ve done that plenty of times» → cô **quen việc** ký nhận hàng.', ["I wouldn't worry about it.", "I've done that plenty of times."]),
   ],
   'vn': 'Marcus nhờ Priya trực quầy lễ tân chiều nay (đi nha sĩ, đi 1:30, về khoảng 4 giờ). Priya đồng ý. Lúc 3 giờ có hàng nội thất giao tới cần ký nhận; Priya bảo đừng lo vì đã làm nhiều lần.'},
 ],
},
]
