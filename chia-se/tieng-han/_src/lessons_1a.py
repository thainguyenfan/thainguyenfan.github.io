# Chặng 1 · Sơ cấp 1 (TOPIK 1) · Bài 11–17
LV = 'Sơ cấp 1'

LESSONS = [
# ---------------------------------------------------------------- Bài 11
{
 'no': 11, 'slug': 'chao-hoi', 'title': 'Chào hỏi', 'bg': '안녕',
 'level': LV, 'goal': 'chào, cảm ơn, xin lỗi lịch sự',
 'lead': 'Người Hàn rất coi trọng phép lịch sự khi gặp mặt. Bài này dạy bạn mọi câu cần cho lần gặp đầu tiên: chào, làm quen, cảm ơn, xin lỗi, tạm biệt, và cả cái cúi đầu đi kèm.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Từ mới',
   'b': [
    ('words', [
      ('안녕하세요', 'an-nyeong-ha-se-yo', 'xin chào', 'Dùng mọi lúc trong ngày, với mọi người.'),
      ('안녕하십니까', 'an-nyeong-ha-sim-ni-kka', 'xin chào (rất trang trọng)', 'Dùng khi phát biểu, chào khách hàng.'),
      ('처음 뵙겠습니다', 'cheo-eum boep-kket-sseum-ni-da', 'lần đầu được gặp', 'Nói khi mới quen.'),
      ('만나서 반갑습니다', 'man-na-seo ban-gap-sseum-ni-da', 'rất vui được gặp'),
      ('감사합니다', 'gam-sa-ham-ni-da', 'cảm ơn (Hán-Hàn)'),
      ('고맙습니다', 'go-map-sseum-ni-da', 'cảm ơn (thuần Hàn)', 'Hai câu cảm ơn lịch sự như nhau.'),
      ('죄송합니다', 'joe-song-ham-ni-da', 'xin lỗi (trang trọng)'),
      ('미안합니다', 'mi-an-ham-ni-da', 'xin lỗi', 'Nhẹ hơn 죄송합니다 một chút.'),
      ('괜찮아요', 'gwaen-cha-na-yo', 'không sao'),
      ('실례합니다', 'sil-lye-ham-ni-da', 'xin phép, xin lỗi (cho tôi hỏi)', 'Hán-Hàn 失禮 “thất lễ”.'),
      ('네 / 예', 'ne / ye', 'vâng, dạ'),
      ('아니요', 'a-ni-yo', 'không ạ'),
    ]),
   ]},
  {'k': 'Phần 2', 'h': 'Hai câu tạm biệt',
   'b': [
    ('p', 'Tiếng Hàn có **hai** câu tạm biệt, tuỳ bạn là người đi hay người ở lại. Nghĩa đen của chúng rất dễ thương:'),
    ('tbl', ['Câu', 'Nghĩa đen', 'Ai nói'], [
      ['«안녕히 가세요» ‹an-nyeong-hi ga-se-yo›', '“Đi bình an nhé”', 'người **ở lại** nói với người đi'],
      ['«안녕히 계세요» ‹an-nyeong-hi gye-se-yo›', '“Ở lại bình an nhé”', 'người **đi** nói với người ở lại'],
    ], 0),
    ('p', 'Nếu cả hai cùng rời đi (gặp nhau ngoài đường rồi chia tay) thì cả hai đều nói «안녕히 가세요». Rời cửa hàng thì bạn nói «안녕히 계세요» với người bán.'),
    ('tip', '«안녕» ‹an-nyeong› là Hán-Hàn 安寧 “an ninh”: bình an. Lời chào của người Hàn thật ra là “anh/chị có bình an không?”, giống người Việt xưa hỏi “bác có khoẻ không?”.'),
   ]},
  {'k': 'Phần 3', 'h': 'Cúi chào',
   'b': [
    ('p', 'Người Hàn chào bằng cách **cúi đầu** «인사» ‹in-sa› (人事 nhân sự: phép chào). Cúi càng sâu càng kính trọng:'),
    ('list', [
      'Cúi nhẹ khoảng 15°: chào bạn bè, đồng nghiệp, người bán hàng.',
      'Cúi 30°: chào người lớn tuổi, cấp trên, khách hàng.',
      'Cúi sâu 45° trở lên: xin lỗi nghiêm túc, chào trong nghi lễ.',
    ]),
    ('note', 'Bắt tay cũng phổ biến trong công việc. Với người lớn tuổi, người Hàn bắt tay bằng **tay phải**, tay trái đỡ nhẹ dưới khuỷu tay phải, đầu hơi cúi. Đưa và nhận đồ vật cũng nên dùng hai tay.'),
   ]},
  {'k': 'Phần 4', 'h': 'Hội thoại',
   'b': [
    ('dlg', 'Gặp nhau lần đầu', [
      ('Minh', '안녕하세요? 처음 뵙겠습니다.', 'an-nyeong-ha-se-yo? cheo-eum boep-kket-sseum-ni-da', 'Xin chào, lần đầu được gặp chị.'),
      ('Ji-su', '안녕하세요. 만나서 반갑습니다.', 'an-nyeong-ha-se-yo. man-na-seo ban-gap-sseum-ni-da', 'Xin chào. Rất vui được gặp anh.'),
      ('Minh', '잘 부탁드립니다.', 'jal bu-tak-tteu-rim-ni-da', 'Mong chị giúp đỡ. (câu xã giao khi mới quen)'),
      ('Ji-su', '저도 잘 부탁드립니다.', 'jeo-do jal bu-tak-tteu-rim-ni-da', 'Tôi cũng mong anh giúp đỡ.'),
    ]),
    ('dlg', 'Ở cửa hàng', [
      ('Khách', '실례합니다. 화장실 있어요?', 'sil-lye-ham-ni-da. hwa-jang-sil i-sseo-yo?', 'Xin lỗi, ở đây có nhà vệ sinh không ạ?'),
      ('Nhân viên', '네, 저기 있어요.', 'ne, jeo-gi i-sseo-yo', 'Vâng, ở đằng kia ạ.'),
      ('Khách', '감사합니다. 안녕히 계세요.', 'gam-sa-ham-ni-da. an-nyeong-hi gye-se-yo', 'Cảm ơn. Chào chị ạ.'),
      ('Nhân viên', '안녕히 가세요.', 'an-nyeong-hi ga-se-yo', 'Anh đi nhé.'),
    ]),
   ]},
  {'k': 'Phần 5', 'h': 'Chào bạn bè',
   'b': [
    ('p', 'Với bạn thân hoặc người nhỏ tuổi hơn, người Hàn dùng câu ngắn, không có đuôi lịch sự (gọi là «반말» ‹ban-mal›, bài 37 học kỹ). Đừng dùng với người lạ hay người lớn tuổi.'),
    ('lines', [
      ('안녕!', 'an-nyeong!', 'Chào! (cả khi gặp lẫn khi chia tay)'),
      ('고마워.', 'go-ma-wo', 'Cảm ơn nhé.'),
      ('미안해.', 'mi-an-hae', 'Xin lỗi nha.'),
      ('잘 가!', 'jal ga!', 'Về nhé!'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('Bạn rời cửa hàng. Bạn nói gì với người bán?', '«안녕히 계세요»', ['«안녕히 가세요»', '«처음 뵙겠습니다»'], 'Người đi nói “ở lại bình an”.'),
    ('Khách rời nhà bạn. Bạn nói gì?', '«안녕히 가세요»', ['«안녕히 계세요»', '«실례합니다»'], 'Người ở lại nói “đi bình an”.'),
    ('Đáp lại «미안합니다» thế nào?', '«괜찮아요»', ['«반갑습니다»', '«네, 감사합니다»'], '“Không sao.”'),
    ('«실례합니다» dùng khi nào?', 'xin phép, muốn hỏi người lạ', ['cảm ơn', 'tạm biệt'], '失禮 thất lễ.'),
    ('Câu nào trang trọng nhất?', '«안녕하십니까»', ['«안녕하세요»', '«안녕»'], 'Đuôi -ㅂ니까 rất trang trọng.'),
    ('«안녕» là Hán-Hàn của từ nào?', 'an ninh (bình an)', ['an lành', 'an vui'], '安寧.'),
    ('«고맙습니다» và «감사합니다» khác nhau thế nào?', 'cùng nghĩa, một thuần Hàn, một Hán-Hàn', ['một cái thân mật hơn hẳn', 'một cái chỉ dùng ở Bắc Hàn'], 'Đều lịch sự.'),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Bạn nghe thấy câu nào?', '«만나서 반갑습니다»', ['«처음 뵙겠습니다»', '«잘 부탁드립니다»'], 'Rất vui được gặp.', '만나서 반갑습니다'),
    ('Bạn nghe thấy câu nào?', '«죄송합니다»', ['«감사합니다»', '«괜찮아요»'], 'Xin lỗi.', '죄송합니다'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 12
{
 'no': 12, 'slug': 'gioi-thieu-ban-than', 'title': 'Giới thiệu bản thân: 이에요/예요', 'bg': '저는',
 'level': LV, 'goal': 'nói tên, quốc tịch, nghề',
 'lead': 'Mẫu câu đầu tiên của bạn: “A là B”. Tiếng Hàn nói “A thì B là”, động từ “là” gắn vào cuối danh từ. Học xong bài này bạn tự giới thiệu được tên, quốc tịch và nghề nghiệp.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Ngữ pháp: N + 이에요 / 예요',
   'b': [
    ('p', '“Là N” trong tiếng Hàn là **N + 이에요** hoặc **N + 예요**, chọn theo âm cuối của danh từ:'),
    ('tbl', ['Danh từ', 'Có patchim?', 'Gắn', 'Kết quả'], [
      ['«학생» học sinh', 'có (ㅇ)', '이에요', '«학생이에요» ‹hak-ssaeng-i-e-yo›'],
      ['«선생님» giáo viên', 'có (ㅁ)', '이에요', '«선생님이에요» ‹seon-saeng-ni-mi-e-yo›'],
      ['«의사» bác sĩ', 'không', '예요', '«의사예요» ‹ui-sa-ye-yo›'],
      ['«가수» ca sĩ', 'không', '예요', '«가수예요» ‹ga-su-ye-yo›'],
    ], 3),
    ('p', 'Câu hỏi giữ nguyên, chỉ **lên giọng** ở cuối: «학생이에요?» “Bạn là học sinh à?”. Trả lời «네, 학생이에요» “Vâng, tôi là học sinh”.'),
    ('p', '«저는» ‹jeo-neun› là “tôi thì”, cách xưng khiêm tốn. «저» = tôi, «는» = trợ từ chủ đề (bài 13). Người Hàn hay bỏ chủ ngữ khi đã rõ, giống tiếng Việt: “Là học sinh ạ.”'),
   ]},
  {'k': 'Phần 2', 'h': 'Quốc tịch và nghề nghiệp',
   'b': [
    ('p', 'Quốc tịch = tên nước + «사람» ‹sa-ram› (người): «베트남 사람» người Việt, «한국 사람» người Hàn.'),
    ('words', [
      ('회사원', 'hoe-sa-won', 'nhân viên công ty', 'Hán-Hàn 會社員 “hội xã viên”.'),
      ('선생님', 'seon-saeng-nim', 'giáo viên; thầy, cô', '先生 “tiên sinh” + 님 (tôn kính).'),
      ('학생', 'hak-ssaeng', 'học sinh, sinh viên'),
      ('대학생', 'dae-hak-ssaeng', 'sinh viên đại học'),
      ('의사', 'ui-sa', 'bác sĩ'),
      ('간호사', 'gan-ho-sa', 'y tá', 'Hán-Hàn 看護師 “khán hộ sư”.'),
      ('요리사', 'yo-ri-sa', 'đầu bếp'),
      ('주부', 'ju-bu', 'nội trợ', 'Hán-Hàn 主婦 “chủ phụ”.'),
      ('엔지니어', 'en-ji-ni-eo', 'kỹ sư'),
      ('공무원', 'gong-mu-won', 'công chức', 'Hán-Hàn 公務員 “công vụ viên”.'),
    ]),
   ]},
  {'k': 'Phần 3', 'h': 'Hỏi tên, hỏi nước, hỏi nghề',
   'b': [
    ('lines', [
      ('이름이 뭐예요?', 'i-reu-mi mwo-ye-yo?', 'Tên bạn là gì?'),
      ('성함이 어떻게 되세요?', 'seong-ha-mi eo-tteo-ke doe-se-yo?', 'Quý danh của anh/chị là gì ạ? (kính trọng)'),
      ('어느 나라 사람이에요?', 'eo-neu na-ra sa-ra-mi-e-yo?', 'Bạn là người nước nào?'),
      ('직업이 뭐예요?', 'ji-geo-bi mwo-ye-yo?', 'Nghề của bạn là gì?'),
      ('저는 흐엉이에요.', 'jeo-neun heu-eong-i-e-yo', 'Tôi là Hương.'),
      ('제 이름은 민이에요.', 'je i-reu-meun mi-ni-e-yo', 'Tên tôi là Minh. («제» = của tôi)'),
    ]),
    ('h3', 'Phủ định: N이/가 아니에요'),
    ('p', '“Không phải N” là **N + 이 아니에요** (có patchim) hoặc **N + 가 아니에요** (không patchim):'),
    ('lines', [
      ('저는 학생이 아니에요.', 'jeo-neun hak-ssaeng-i a-ni-e-yo', 'Tôi không phải học sinh.'),
      ('저는 의사가 아니에요. 간호사예요.', 'jeo-neun ui-sa-ga a-ni-e-yo. gan-ho-sa-ye-yo', 'Tôi không phải bác sĩ. Tôi là y tá.'),
    ]),
   ]},
  {'k': 'Phần 4', 'h': 'Hội thoại',
   'b': [
    ('dlg', 'Ở lớp tiếng Hàn', [
      ('Ji-su', '안녕하세요? 저는 김지수예요.', 'an-nyeong-ha-se-yo? jeo-neun gim-ji-su-ye-yo', 'Xin chào, tôi là Kim Ji-su.'),
      ('Lan', '안녕하세요? 저는 란이에요.', 'an-nyeong-ha-se-yo? jeo-neun ra-ni-e-yo', 'Xin chào, tôi là Lan.'),
      ('Ji-su', '란 씨는 어느 나라 사람이에요?', 'ran ssi-neun eo-neu na-ra sa-ra-mi-e-yo?', 'Chị Lan là người nước nào?'),
      ('Lan', '베트남 사람이에요. 지수 씨는 학생이에요?', 'be-teu-nam sa-ra-mi-e-yo. ji-su ssi-neun hak-ssaeng-i-e-yo?', 'Tôi là người Việt Nam. Chị Ji-su là sinh viên à?'),
      ('Ji-su', '아니요, 학생이 아니에요. 한국어 선생님이에요.', 'a-ni-yo, hak-ssaeng-i a-ni-e-yo. han-gu-geo seon-saeng-ni-mi-e-yo', 'Không, tôi không phải sinh viên. Tôi là giáo viên tiếng Hàn.'),
      ('Lan', '아, 그래요? 반갑습니다!', 'a, geu-rae-yo? ban-gap-sseum-ni-da!', 'À, vậy ạ? Rất vui được gặp chị!'),
    ]),
    ('tip', '«씨» ‹ssi› đặt sau tên (không đặt sau họ) để gọi lịch sự, gần như “anh/chị”: «란 씨», «지수 씨». Không dùng «씨» với chính mình, và không dùng với người lớn tuổi hơn hẳn hay cấp trên.'),
   ]},
 ],
 'quiz': [
  {'title': 'Chọn đuôi đúng', 'items': [
    ('«회사원___» (là nhân viên công ty)', '이에요', ['예요'], '회사원 có patchim ㄴ.'),
    ('«가수___» (là ca sĩ)', '예요', ['이에요'], '가수 không có patchim.'),
    ('«베트남 사람___»', '이에요', ['예요'], '사람 có patchim ㅁ.'),
    ('«저는 의사___ 아니에요»', '가', ['이', '는'], '의사 không patchim → 가 아니에요.'),
    ('«이름이 뭐예요?» nghĩa là?', 'Tên bạn là gì?', ['Bạn là ai?', 'Bạn ở đâu?'], ''),
    ('Cách gọi lịch sự Kim Ji-su là?', '«지수 씨»', ['«김 씨»', '«지수 님 씨»'], '씨 đặt sau tên.'),
    ('«공무원» nghĩa là?', 'công chức', ['công nhân', 'nhân viên công ty'], '公務員 công vụ viên.'),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Bạn nghe thấy câu nào?', '«어느 나라 사람이에요?»', ['«이름이 뭐예요?»', '«직업이 뭐예요?»'], 'Hỏi quốc tịch.', '어느 나라 사람이에요?'),
    ('Bạn nghe thấy câu nào?', '«학생이 아니에요»', ['«학생이에요»', '«선생님이에요»'], 'Không phải học sinh.', '학생이 아니에요'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 13
{
 'no': 13, 'slug': 'tro-tu-chu-de-chu-ngu', 'title': 'Trợ từ 은/는 và 이/가', 'bg': '은는',
 'level': LV, 'goal': 'phân biệt chủ đề và chủ ngữ', 'time': 'khoảng 50 phút',
 'lead': 'Tiếng Hàn đánh dấu vai trò của danh từ bằng trợ từ gắn phía sau. Hai trợ từ đầu tiên, «은/는» và «이/가», làm người học đau đầu nhất. Tiếng Việt lại có sẵn chữ “thì” giúp bạn hiểu chúng.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Hình thức',
   'b': [
    ('tbl', ['Trợ từ', 'Sau patchim', 'Sau nguyên âm', 'Ví dụ'], [
      ['chủ đề', '«은»', '«는»', '«선생님은», «저는»'],
      ['chủ ngữ', '«이»', '«가»', '«학생이», «친구가»'],
    ], None),
    ('p', 'Ba dạng đặc biệt cần nhớ: «저» + «가» → **«제가»** (tôi), «나» + «가» → **«내가»** (tớ), «누구» + «가» → **«누가»** (ai).'),
   ]},
  {'k': 'Phần 2', 'h': '«은/는»: “còn … thì”',
   'b': [
    ('p', '«은/는» đánh dấu **chủ đề**: điều câu nói đang bàn tới, thường là thông tin đã biết. Nó gần với “thì”, “còn … thì” trong tiếng Việt:'),
    ('lines', [
      ('저는 베트남 사람이에요.', 'jeo-neun be-teu-nam sa-ra-mi-e-yo', 'Tôi (thì) là người Việt Nam.'),
      ('커피는 좋아요. 그런데 차는 싫어요.', 'keo-pi-neun jo-a-yo. geu-reon-de cha-neun si-reo-yo', 'Cà phê thì thích. Nhưng trà thì không thích. («은/는» để **so sánh, đối lập**)'),
      ('오늘은 바빠요.', 'o-neu-reun ba-ppa-yo', 'Hôm nay thì bận. (ngụ ý: ngày khác thì không)'),
    ]),
   ]},
  {'k': 'Phần 3', 'h': '«이/가»: “chính … là”',
   'b': [
    ('p', '«이/가» đánh dấu **chủ ngữ**, nhấn vào **ai/cái gì** làm việc đó. Thường dùng cho thông tin mới, và bắt buộc trong mấy trường hợp sau:'),
    ('list', [
      'Với từ để hỏi và câu trả lời: «누가 학생이에요?» – «**제가** 학생이에요.» (Ai là học sinh? – **Tôi** là học sinh.)',
      'Với «있어요» / «없어요» (có / không có): «시간이 있어요» (Tôi có thời gian).',
      'Khi tả sự vật, cảm nhận: «날씨가 좋아요» (Thời tiết đẹp), «머리가 아파요» (Đau đầu).',
      'Trong «N이/가 아니에요» (bài 12).',
    ]),
    ('lines', [
      ('누가 왔어요?', 'nu-ga wa-sseo-yo?', 'Ai đến vậy?'),
      ('제가 할게요.', 'je-ga hal-kke-yo', 'Để tôi làm cho.'),
      ('날씨가 좋아요.', 'nal-ssi-ga jo-a-yo', 'Thời tiết đẹp.'),
    ]),
   ]},
  {'k': 'Phần 4', 'h': 'So sánh hai câu',
   'b': [
    ('tbl', ['Câu', 'Sắc thái', 'Tiếng Việt'], [
      ['«저는 학생이에요»', 'giới thiệu bình thường', 'Tôi là học sinh.'],
      ['«제가 학생이에요»', 'nhấn mạnh: chính tôi', 'Tôi mới là học sinh (chứ không phải người kia).'],
      ['«이 사람은 누구예요?»', 'chủ đề là “người này”', 'Người này là ai?'],
      ['«누가 김 선생님이에요?»', 'hỏi “ai”', 'Ai là thầy Kim?'],
    ], 0),
    ('note', 'Đừng lo nếu chưa phân biệt được ngay: người Hàn vẫn hiểu bạn nói gì. Quy tắc gần đúng cho người mới học: **giới thiệu bản thân, so sánh → 은/는**; **có/không, tả cảm giác, trả lời “ai” → 이/가**. Trong văn nói, người Hàn còn hay bỏ hẳn trợ từ.'),
   ]},
 ],
 'quiz': [
  {'title': 'Chọn trợ từ', 'items': [
    ('«저___ 베트남 사람이에요.» (giới thiệu)', '는', ['가', '은'], '저 không patchim → 는.'),
    ('«누___ 선생님이에요?»', '«누가»', ['«누구는»', '«누구가»'], '누구 + 가 → 누가.'),
    ('Trả lời “Chính tôi”: «___ 선생님이에요.»', '«제가»', ['«저는»', '«저가»'], '저 + 가 → 제가.'),
    ('«시간___ 있어요.» (Tôi có thời gian)', '이', ['은', '가'], '있어요 dùng 이/가; 시간 có patchim.'),
    ('«커피는 좋아요. 차___ 싫어요.» (đối lập)', '는', ['가', '이'], 'Đối lập dùng 은/는.'),
    ('«날씨___ 좋아요.»', '가', ['이', '는'], 'Tả sự vật dùng 이/가; 날씨 không patchim.'),
    ('«선생님___ 한국 사람이에요.» (chủ đề)', '은', ['는', '가'], '선생님 có patchim → 은.'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 14
{
 'no': 14, 'slug': 'so-dem', 'title': 'Số thuần Hàn và số Hán-Hàn', 'bg': '일이삼',
 'level': LV, 'goal': 'đếm hai hệ số', 'time': 'khoảng 55 phút',
 'lead': 'Tiếng Hàn có hai bộ số: số Hán-Hàn nghe gần như Hán-Việt “nhất, nhị, tam”, và số thuần Hàn «하나, 둘, 셋». Mỗi bộ dùng cho việc riêng. Người Việt có lợi thế lớn với bộ thứ nhất.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Số Hán-Hàn',
   'b': [
    ('tbl', ['Số', 'Tiếng Hàn', 'Hán-Việt'], [
      ['1', '«일» ‹il›', 'nhất'], ['2', '«이» ‹i›', 'nhị'], ['3', '«삼» ‹sam›', 'tam'],
      ['4', '«사» ‹sa›', 'tứ'], ['5', '«오» ‹o›', 'ngũ'], ['6', '«육» ‹yuk›', 'lục'],
      ['7', '«칠» ‹chil›', 'thất'], ['8', '«팔» ‹pal›', 'bát'], ['9', '«구» ‹gu›', 'cửu'],
      ['10', '«십» ‹sip›', 'thập'], ['100', '«백» ‹baek›', 'bách'], ['1.000', '«천» ‹cheon›', 'thiên'],
      ['10.000', '«만» ‹man›', 'vạn'],
    ], 1),
    ('p', 'Ghép như Hán-Việt: 11 = «십일» (thập nhất), 20 = «이십» (nhị thập), 365 = «삼백육십오». Số 1 đứng đầu thì bỏ: 10 là «십» chứ không phải «일십», 100 là «백».'),
    ('note', 'Tiếng Hàn đếm số lớn theo **vạn** (10.000), như tiếng Việt cổ, không theo nghìn như tiếng Anh. 50.000 là «오만» (5 vạn), 1.000.000 là «백만» (100 vạn), 100.000.000 là «일억» (1 ức). Người Việt nhớ được chữ “vạn” sẽ đổi tiền won rất nhanh.'),
   ]},
  {'k': 'Phần 2', 'h': 'Số thuần Hàn (1–99)',
   'b': [
    ('tbl', ['Số', 'Thuần Hàn', 'Trước lượng từ'], [
      ['1', '«하나» ‹ha-na›', '«한» ‹han›'], ['2', '«둘» ‹dul›', '«두» ‹du›'], ['3', '«셋» ‹set›', '«세» ‹se›'],
      ['4', '«넷» ‹net›', '«네» ‹ne›'], ['5', '«다섯» ‹da-seot›', ''], ['6', '«여섯» ‹yeo-seot›', ''],
      ['7', '«일곱» ‹il-gop›', ''], ['8', '«여덟» ‹yeo-deol›', ''], ['9', '«아홉» ‹a-hop›', ''],
      ['10', '«열» ‹yeol›', ''], ['20', '«스물» ‹seu-mul›', '«스무» ‹seu-mu›'], ['30', '«서른» ‹seo-reun›', ''],
      ['40', '«마흔» ‹ma-heun›', ''], ['50', '«쉰» ‹swin›', ''], ['60', '«예순» ‹ye-sun›', ''],
      ['70', '«일흔» ‹il-heun›', ''], ['80', '«여든» ‹yeo-deun›', ''], ['90', '«아흔» ‹a-heun›', ''],
    ], 1),
    ('p', 'Ghép: 11 = «열하나», 25 = «스물다섯». Khi đứng trước lượng từ, 1–4 và 20 rút gọn: «한 개» (một cái), «두 명» (hai người), «스무 살» (hai mươi tuổi).'),
   ]},
  {'k': 'Phần 3', 'h': 'Máy đọc số', 'id': 'may-doc-so',
   'b': [
    ('p', 'Gõ một số bất kỳ để xem cách đọc theo hai hệ, kèm cách nói giá tiền, đếm đồ vật và tuổi. Bấm loa để nghe.'),
    ('num', [25, 3, 16, 100, 1500, 15000, 50000, 1000000]),
   ]},
  {'k': 'Phần 4', 'h': 'Khi nào dùng hệ nào?',
   'b': [
    ('tbl', ['Hán-Hàn', 'Thuần Hàn'], [
      ['tiền: «오천 원» 5.000 won', 'đếm đồ vật: «사과 세 개» ba quả táo'],
      ['ngày tháng năm: «삼월 십오일»', 'tuổi: «스물다섯 살» 25 tuổi'],
      ['phút, giây: «십 분» 10 phút', 'giờ: «세 시» 3 giờ'],
      ['số điện thoại, số nhà, số tầng', 'đếm người: «두 명» hai người'],
      ['số lớn hơn 99', 'đếm lần: «한 번» một lần'],
    ], None),
    ('tip', 'Số điện thoại đọc từng chữ số Hán-Hàn, số 0 đọc «공» ‹gong› (空 không), gạch nối đọc «에» ‹e›: 010-1234-5678 → «공일공에 일이삼사에 오육칠팔».'),
   ]},
  {'k': 'Phần 5', 'h': 'Hỏi giá',
   'b': [
    ('dlg', 'Ở chợ', [
      ('Khách', '이거 얼마예요?', 'i-geo eol-ma-ye-yo?', 'Cái này bao nhiêu tiền ạ?'),
      ('Người bán', '만 오천 원이에요.', 'man o-cheon wo-ni-e-yo', '15.000 won ạ.'),
      ('Khách', '사과는 얼마예요?', 'sa-gwa-neun eol-ma-ye-yo?', 'Còn táo thì bao nhiêu?'),
      ('Người bán', '세 개에 오천 원이에요.', 'se gae-e o-cheon wo-ni-e-yo', 'Ba quả 5.000 won.'),
      ('Khách', '그럼 여섯 개 주세요.', 'geu-reom yeo-seot gae ju-se-yo', 'Vậy cho tôi sáu quả.'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Số đếm', 'items': [
    ('15.000 won đọc là?', '«만 오천 원»', ['«일만 오천 원»', '«십오천 원»'], '1 vạn 5 nghìn; 1 đứng đầu bỏ.'),
    ('“Ba quả táo” là?', '«사과 세 개»', ['«사과 삼 개»', '«사과 셋 개»'], 'Đếm đồ vật dùng thuần Hàn, 셋 → 세.'),
    ('“20 tuổi” là?', '«스무 살»', ['«스물 살»', '«이십 살»'], '스물 → 스무 trước lượng từ.'),
    ('«오만» là bao nhiêu?', '50.000', ['5.000', '500.000'], '5 vạn.'),
    ('Số 0 trong số điện thoại đọc là?', '«공»', ['«영»', '«십»'], '空.'),
    ('«육» ứng với Hán-Việt nào?', 'lục (6)', ['nhục', 'dục'], '六.'),
    ('“Hai người” là?', '«두 명»', ['«이 명»', '«둘 명»'], 'Đếm người dùng thuần Hàn.'),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Bạn nghe thấy số nào?', '25 (thuần Hàn)', ['35', '52'], '«스물다섯».', '스물다섯'),
    ('Bạn nghe thấy giá nào?', '7.000 won', ['17.000 won', '70.000 won'], '«칠천 원».', '칠천 원'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 15
{
 'no': 15, 'slug': 'day-la-gi', 'title': 'Đây là gì? 있어요 / 없어요', 'bg': '이거',
 'level': LV, 'goal': 'hỏi đồ vật, có và không có',
 'lead': 'Tiếng Hàn có bộ ba “này, đó, kia” y hệt tiếng Việt. Thêm hai động từ «있어요» (có) và «없어요» (không có), bạn đã hỏi được đồ vật, hỏi mua hàng và tìm đồ thất lạc.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Này, đó, kia',
   'b': [
    ('tbl', ['Từ', 'Tiếng Việt', 'Khi nào'], [
      ['«이» ‹i›', 'này', 'gần người nói'],
      ['«그» ‹geu›', 'đó', 'gần người nghe, hoặc điều vừa nhắc'],
      ['«저» ‹jeo›', 'kia', 'xa cả hai'],
    ], None),
    ('p', 'Ghép với «것» ‹geot› (cái, thứ) và «곳»/«기» (chỗ):'),
    ('tbl', ['', '+ cái', 'nói tắt', '+ chỗ'], [
      ['này', '«이것» ‹i-geot›', '«이거» ‹i-geo›', '«여기» ‹yeo-gi› ở đây'],
      ['đó', '«그것» ‹geu-geot›', '«그거» ‹geu-geo›', '«거기» ‹geo-gi› ở đó'],
      ['kia', '«저것» ‹jeo-geot›', '«저거» ‹jeo-geo›', '«저기» ‹jeo-gi› ở kia'],
    ], 2),
    ('p', 'Ghép với trợ từ thì rút gọn: «이것이» → **«이게»** ‹i-ge›, «이것은» → **«이건»** ‹i-geon›. Văn nói hầu như chỉ dùng dạng ngắn.'),
   ]},
  {'k': 'Phần 2', 'h': 'Đồ vật quanh bạn',
   'b': [
    ('words', [
      ('책', 'chaek', 'quyển sách'),
      ('책상', 'chaek-ssang', 'bàn học', 'Hán-Hàn 冊床 “sách sàng”.'),
      ('의자', 'ui-ja', 'cái ghế'),
      ('가방', 'ga-bang', 'cái túi, cặp'),
      ('지갑', 'ji-gap', 'cái ví'),
      ('우산', 'u-san', 'cái ô', 'Hán-Hàn 雨傘 “vũ tản”.'),
      ('휴대폰', 'hyu-dae-pon', 'điện thoại di động', '携帶 “huề đới” (mang theo) + phone.'),
      ('볼펜', 'bol-pen', 'bút bi'),
      ('시계', 'si-gye', 'đồng hồ'),
      ('물', 'mul', 'nước'),
      ('열쇠', 'yeol-soe', 'chìa khoá'),
      ('안경', 'an-gyeong', 'kính mắt', 'Hán-Hàn 眼鏡 “nhãn kính”.'),
    ]),
   ]},
  {'k': 'Phần 3', 'h': '«뭐예요?» và «있어요 / 없어요»',
   'b': [
    ('lines', [
      ('이게 뭐예요?', 'i-ge mwo-ye-yo?', 'Cái này là gì vậy?'),
      ('그건 우산이에요.', 'geu-geon u-sa-ni-e-yo', 'Cái đó là cái ô.'),
      ('저게 뭐예요?', 'jeo-ge mwo-ye-yo?', 'Cái kia là gì?'),
      ('누구 거예요?', 'nu-gu geo-ye-yo?', 'Của ai vậy?'),
      ('제 거예요.', 'je geo-ye-yo', 'Của tôi.'),
    ]),
    ('p', '«있어요» ‹i-sseo-yo› nghĩa là **có** hoặc **ở**, «없어요» ‹eop-sseo-yo› là **không có**. Danh từ đi trước dùng «이/가»:'),
    ('lines', [
      ('우산이 있어요?', 'u-sa-ni i-sseo-yo?', 'Bạn có ô không? (hoặc ở cửa hàng: Có bán ô không?)'),
      ('네, 있어요.', 'ne, i-sseo-yo', 'Vâng, có.'),
      ('아니요, 없어요.', 'a-ni-yo, eop-sseo-yo', 'Không, không có.'),
      ('화장실이 어디에 있어요?', 'hwa-jang-si-ri eo-di-e i-sseo-yo?', 'Nhà vệ sinh ở đâu ạ?'),
      ('저기에 있어요.', 'jeo-gi-e i-sseo-yo', 'Ở đằng kia.'),
    ]),
    ('tip', 'Hai câu siêu tiện dụng ở Hàn: «물 있어요?» (có nước không?) và «… 주세요» ‹ju-se-yo› (cho tôi …): «물 주세요» “cho tôi xin nước”. Chỉ cần chỉ tay và nói «이거 주세요» là mua được mọi thứ.'),
   ]},
  {'k': 'Phần 4', 'h': 'Hội thoại',
   'b': [
    ('dlg', 'Tìm đồ', [
      ('Minh', '지수 씨, 이거 지수 씨 가방이에요?', 'ji-su ssi, i-geo ji-su ssi ga-bang-i-e-yo?', 'Ji-su, cái này là túi của chị à?'),
      ('Ji-su', '아니요, 제 가방이 아니에요.', 'a-ni-yo, je ga-bang-i a-ni-e-yo', 'Không, không phải túi của tôi.'),
      ('Minh', '그럼 누구 거예요?', 'geu-reom nu-gu geo-ye-yo?', 'Vậy là của ai?'),
      ('Ji-su', '란 씨 거예요. 그런데 민 씨, 우산 있어요?', 'ran ssi geo-ye-yo. geu-reon-de min ssi, u-san i-sseo-yo?', 'Của chị Lan đó. Mà anh Minh có ô không?'),
      ('Minh', '아니요, 없어요. 비가 와요?', 'a-ni-yo, eop-sseo-yo. bi-ga wa-yo?', 'Không, tôi không có. Trời mưa à?'),
      ('Ji-su', '네, 많이 와요.', 'ne, ma-ni wa-yo', 'Vâng, mưa to lắm.'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('“Cái kia là gì?” là?', '«저게 뭐예요?»', ['«이게 뭐예요?»', '«그게 어디예요?»'], '저 = kia.'),
    ('«거기» nghĩa là?', 'ở đó', ['ở đây', 'ở kia'], '그 → 거기.'),
    ('«이것이» nói tắt là?', '«이게»', ['«이건»', '«이거가»'], '이것이 → 이게.'),
    ('“Tôi không có ví” là?', '«지갑이 없어요»', ['«지갑이 아니에요»', '«지갑은 있어요»'], '없어요 = không có. 아니에요 = không phải.'),
    ('«우산» ứng với Hán-Việt nào?', 'vũ tản (ô che mưa)', ['ưu sầu', 'vũ trụ'], '雨傘.'),
    ('“Cho tôi cái này” là?', '«이거 주세요»', ['«이거 있어요»', '«이거 뭐예요»'], '주세요 = xin cho tôi.'),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Bạn nghe thấy câu nào?', '«화장실이 어디에 있어요?»', ['«화장실이 없어요»', '«화장실이에요»'], 'Hỏi nhà vệ sinh ở đâu.', '화장실이 어디에 있어요?'),
    ('Bạn nghe thấy câu nào?', '«누구 거예요?»', ['«뭐예요?»', '«제 거예요»'], 'Của ai?', '누구 거예요?'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 16
{
 'no': 16, 'slug': 'duoi-hae-yo', 'title': 'Đuôi câu 해요체', 'bg': '해요',
 'level': LV, 'goal': 'chia động từ -아요/-어요', 'time': 'khoảng 60 phút',
 'lead': 'Đây là bài ngữ pháp quan trọng nhất Chặng 1. Đuôi «-아요/-어요» là cách nói lịch sự thông dụng nhất, dùng với người lạ, đồng nghiệp, người bán hàng. Nắm được nó là bạn nói được hàng nghìn câu.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Dạng từ điển và gốc động từ',
   'b': [
    ('p', 'Mọi động từ và tính từ tiếng Hàn trong từ điển đều tận cùng bằng «다» ‹da›: «가다» (đi), «먹다» (ăn), «좋다» (tốt). Bỏ «다» đi ta được **gốc**: «가», «먹», «좋». Mọi đuôi câu đều gắn vào gốc.'),
    ('note', 'Tiếng Hàn **chia tính từ giống hệt động từ**. “Đắt” «비싸다» chia thành «비싸요» “(nó) đắt”, không cần thêm “là”. Tiếng Việt cũng vậy: “cái này đắt”, không ai nói “cái này là đắt”.'),
   ]},
  {'k': 'Phần 2', 'h': 'Ba quy tắc', 'id': 'quy-tac',
   'b': [
    ('tbl', ['Gốc', 'Thêm', 'Ví dụ'], [
      ['tận cùng bằng «하»', '«하» → «해요»', '«공부하다» → «공부해요» học'],
      ['âm tiết cuối có nguyên âm «ㅏ» hoặc «ㅗ»', '«-아요»', '«좋다» → «좋아요», «살다» → «살아요»'],
      ['các trường hợp còn lại', '«-어요»', '«먹다» → «먹어요», «읽다» → «읽어요»'],
    ], None),
    ('p', 'Khi gốc **không có patchim**, nguyên âm gộp lại cho gọn:'),
    ('tbl', ['Gốc tận cùng', 'Gộp', 'Ví dụ'], [
      ['«ㅏ»', 'ㅏ + 아 → ㅏ', '«가다» → «가요», «자다» → «자요»'],
      ['«ㅗ»', 'ㅗ + 아 → ㅘ', '«오다» → «와요», «보다» → «봐요»'],
      ['«ㅜ»', 'ㅜ + 어 → ㅝ', '«주다» → «줘요», «배우다» → «배워요»'],
      ['«ㅣ»', 'ㅣ + 어 → ㅕ', '«마시다» → «마셔요», «기다리다» → «기다려요»'],
      ['«ㅓ», «ㅐ», «ㅔ», «ㅕ»', 'giữ nguyên', '«서다» → «서요», «보내다» → «보내요»'],
      ['«ㅚ»', 'ㅚ + 어 → ㅙ', '«되다» → «돼요»'],
      ['«ㅡ»', 'ㅡ rơi mất', '«쓰다» → «써요», «바쁘다» → «바빠요»'],
    ], None),
   ]},
  {'k': 'Phần 3', 'h': 'Máy chia động từ', 'id': 'may-chia',
   'b': [
    ('p', 'Bấm một từ mẫu hoặc gõ bất kỳ động từ, tính từ nào ở dạng từ điển. Máy cho biết dạng «-아요/-어요» và giải thích vì sao.'),
    ('conj', 'present', ['먹다', '가다', '오다', '보다', '마시다', '공부하다', '배우다', '쓰다', '바쁘다', '좋다', '읽다', '만나다', '듣다']),
    ('tip', 'Một số từ “bất quy tắc” như «듣다» → «들어요» (nghe), «덥다» → «더워요» (nóng). Máy đã biết những từ hay gặp nhất. Bài 32 sẽ học kỹ quy tắc của chúng.'),
   ]},
  {'k': 'Phần 4', 'h': 'Một đuôi, bốn nghĩa',
   'b': [
    ('p', 'Cùng một dạng «-아요/-어요» có thể là câu kể, câu hỏi, câu mời hoặc câu đề nghị. Nghĩa nằm ở **ngữ điệu** và ngữ cảnh:'),
    ('lines', [
      ('밥 먹어요.', 'bap meo-geo-yo', '(xuống giọng) Tôi ăn cơm.'),
      ('밥 먹어요?', 'bap meo-geo-yo?', '(lên giọng) Bạn ăn cơm không?'),
      ('같이 먹어요!', 'ga-chi meo-geo-yo!', 'Cùng ăn đi! (rủ rê)'),
      ('빨리 먹어요.', 'ppal-li meo-geo-yo', 'Ăn nhanh lên. (đề nghị)'),
    ]),
   ]},
  {'k': 'Phần 5', 'h': 'Động từ thông dụng',
   'b': [
    ('words', [
      ('가요', 'ga-yo', 'đi (가다)'),
      ('와요', 'wa-yo', 'đến (오다)'),
      ('먹어요', 'meo-geo-yo', 'ăn (먹다)'),
      ('마셔요', 'ma-syeo-yo', 'uống (마시다)'),
      ('자요', 'ja-yo', 'ngủ (자다)'),
      ('봐요', 'bwa-yo', 'xem, nhìn (보다)'),
      ('읽어요', 'il-geo-yo', 'đọc (읽다)'),
      ('공부해요', 'gong-bu-hae-yo', 'học (공부하다)'),
      ('일해요', 'il-hae-yo', 'làm việc (일하다)'),
      ('만나요', 'man-na-yo', 'gặp (만나다)'),
      ('좋아해요', 'jo-a-hae-yo', 'thích (좋아하다)'),
      ('바빠요', 'ba-ppa-yo', 'bận (바쁘다)'),
    ]),
    ('dlg', 'Đang làm gì đó?', [
      ('Lan', '지금 뭐 해요?', 'ji-geum mwo hae-yo?', 'Bây giờ bạn đang làm gì?'),
      ('Minh', '한국어 공부해요. 란 씨는요?', 'han-gu-geo gong-bu-hae-yo. ran ssi-neun-yo?', 'Tôi học tiếng Hàn. Còn chị Lan?'),
      ('Lan', '저는 커피 마셔요. 같이 마셔요!', 'jeo-neun keo-pi ma-syeo-yo. ga-chi ma-syeo-yo!', 'Tôi uống cà phê. Uống cùng đi!'),
      ('Minh', '좋아요!', 'jo-a-yo!', 'Được đó!'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Chia đúng', 'items': [
    ('«앉다» (ngồi) → ?', '«앉아요»', ['«앉어요»', '«안자요»'], 'Nguyên âm ㅏ → 아요. (Đọc [안자요] nhưng viết 앉아요.)'),
    ('«마시다» (uống) → ?', '«마셔요»', ['«마시어요»', '«마사요»'], 'ㅣ + 어 → ㅕ.'),
    ('«오다» (đến) → ?', '«와요»', ['«오요»', '«워요»'], 'ㅗ + 아 → ㅘ.'),
    ('«일하다» (làm việc) → ?', '«일해요»', ['«일하요»', '«일하아요»'], '하다 → 해요.'),
    ('«크다» (to) → ?', '«커요»', ['«크어요»', '«카요»'], 'ㅡ rơi, không có âm tiết trước → ㅓ.'),
    ('«배우다» (học) → ?', '«배워요»', ['«배우어요»', '«배와요»'], 'ㅜ + 어 → ㅝ.'),
    ('«바쁘다» (bận) → ?', '«바빠요»', ['«바뻐요»', '«바쁘어요»'], 'ㅡ rơi; âm tiết trước «바» có ㅏ → ㅏ.'),
    ('«같이 먹어요!» có nghĩa là?', 'Cùng ăn đi!', ['Tôi ăn một mình', 'Bạn đã ăn chưa?'], 'Câu rủ rê.'),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Bạn nghe thấy từ nào?', '«봐요»', ['«와요»', '«가요»'], '‹bwa-yo›: xem.', '봐요'),
    ('Bạn nghe thấy câu nào?', '«지금 뭐 해요?»', ['«지금 뭐 먹어요?»', '«지금 어디 가요?»'], 'Đang làm gì?', '지금 뭐 해요?'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 17
{
 'no': 17, 'slug': 'tro-tu-tan-ngu-noi-chon', 'title': 'Trợ từ 을/를, 에, 에서', 'bg': '에서',
 'level': LV, 'goal': 'nói làm gì ở đâu', 'time': 'khoảng 55 phút',
 'lead': 'Ba trợ từ trong bài này giúp bạn nói những câu đầy đủ: ăn **cái gì**, đi **đâu**, làm **ở đâu**. Cặp «에» và «에서» rất hay bị nhầm, nhưng có một mẹo đơn giản để phân biệt.',
 'secs': [
  {'k': 'Phần 1', 'h': '«을/를»: tân ngữ',
   'b': [
    ('p', '«을» (sau patchim) / «를» (sau nguyên âm) đánh dấu **tân ngữ**, thứ bị tác động bởi động từ:'),
    ('lines', [
      ('밥을 먹어요.', 'ba-beul meo-geo-yo', 'Tôi ăn cơm. (밥 có patchim → 을)'),
      ('커피를 마셔요.', 'keo-pi-reul ma-syeo-yo', 'Tôi uống cà phê. (커피 không patchim → 를)'),
      ('한국어를 배워요.', 'han-gu-geo-reul bae-wo-yo', 'Tôi học tiếng Hàn.'),
      ('영화를 봐요.', 'yeong-hwa-reul bwa-yo', 'Tôi xem phim. (映畫 ánh hoạ)'),
    ]),
    ('tip', 'Trật tự câu tiếng Hàn: **Chủ ngữ + Tân ngữ + Động từ**. Nhờ trợ từ, bạn có thể đảo chủ ngữ và tân ngữ mà nghĩa không đổi. Trong văn nói, «을/를» thường được lược bỏ: «밥 먹어요».'),
   ]},
  {'k': 'Phần 2', 'h': '«에»: đến đâu, ở đâu, lúc nào',
   'b': [
    ('p', '«에» gắn sau danh từ nơi chốn hoặc thời gian, có ba nghĩa chính:'),
    ('tbl', ['Nghĩa', 'Đi với', 'Ví dụ'], [
      ['hướng tới (đến)', '«가다», «오다»', '«학교에 가요» Tôi đi đến trường.'],
      ['vị trí tồn tại (ở)', '«있다», «없다»', '«집에 있어요» Tôi ở nhà.'],
      ['thời điểm (vào lúc)', 'thời gian', '«세 시에 만나요» Gặp lúc 3 giờ.'],
    ], None),
   ]},
  {'k': 'Phần 3', 'h': '«에서»: nơi diễn ra hành động',
   'b': [
    ('p', '«에서» gắn sau nơi chốn khi ở đó **có hành động** diễn ra (ăn, học, làm việc, gặp…). Nó cũng có nghĩa “từ” (nơi xuất phát).'),
    ('lines', [
      ('도서관에서 공부해요.', 'do-seo-gwa-ne-seo gong-bu-hae-yo', 'Tôi học ở thư viện.'),
      ('카페에서 친구를 만나요.', 'ka-pe-e-seo chin-gu-reul man-na-yo', 'Tôi gặp bạn ở quán cà phê. (親舊 thân cựu = bạn)'),
      ('회사에서 일해요.', 'hoe-sa-e-seo il-hae-yo', 'Tôi làm việc ở công ty.'),
      ('베트남에서 왔어요.', 'be-teu-na-me-seo wa-sseo-yo', 'Tôi đến từ Việt Nam. («왔어요» quá khứ, bài 20)'),
    ]),
    ('note', '**Mẹo phân biệt:** nhìn động từ. Động từ là «있다/없다» hoặc «가다/오다» → dùng **«에»**. Động từ là **một hành động** (ăn, học, làm, xem…) → dùng **«에서»**. So sánh: «집**에** 있어요» (tôi ở nhà) và «집**에서** 쉬어요» (tôi nghỉ ở nhà).'),
   ]},
  {'k': 'Phần 4', 'h': 'Nơi chốn',
   'b': [
    ('words', [
      ('집', 'jip', 'nhà'),
      ('학교', 'hak-kkyo', 'trường học'),
      ('회사', 'hoe-sa', 'công ty'),
      ('식당', 'sik-ttang', 'nhà hàng'),
      ('시장', 'si-jang', 'chợ', 'Hán-Hàn 市場 “thị trường”.'),
      ('백화점', 'bae-kwa-jeom', 'trung tâm thương mại', 'Hán-Hàn 百貨店 “bách hoá điếm”.'),
      ('공원', 'gong-won', 'công viên', 'Hán-Hàn 公園 “công viên”.'),
      ('영화관', 'yeong-hwa-gwan', 'rạp chiếu phim', 'Hán-Hàn 映畫館 “ánh hoạ quán”.'),
      ('도서관', 'do-seo-gwan', 'thư viện'),
      ('은행', 'eun-haeng', 'ngân hàng'),
    ]),
   ]},
  {'k': 'Phần 5', 'h': 'Hội thoại',
   'b': [
    ('dlg', 'Cuối tuần làm gì?', [
      ('Ji-su', '민 씨, 주말에 뭐 해요?', 'min ssi, ju-ma-re mwo hae-yo?', 'Anh Minh, cuối tuần anh làm gì? (週末 chu mạt)'),
      ('Minh', '토요일에 시장에 가요. 시장에서 과일을 사요.', 'to-yo-i-re si-jang-e ga-yo. si-jang-e-seo gwa-i-reul sa-yo', 'Thứ bảy tôi đi chợ. Tôi mua hoa quả ở chợ.'),
      ('Ji-su', '일요일에는요?', 'i-ryo-i-re-neun-yo?', 'Còn chủ nhật?'),
      ('Minh', '집에 있어요. 집에서 영화를 봐요.', 'ji-be i-sseo-yo. ji-be-seo yeong-hwa-reul bwa-yo', 'Tôi ở nhà. Tôi xem phim ở nhà.'),
      ('Ji-su', '그럼 일요일에 같이 영화관에 가요!', 'geu-reom i-ryo-i-re ga-chi yeong-hwa-gwa-ne ga-yo!', 'Vậy chủ nhật cùng đi rạp đi!'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Chọn trợ từ', 'items': [
    ('«물___ 마셔요.»', '을', ['를', '에'], '물 có patchim → 을.'),
    ('«영화___ 봐요.»', '를', ['을', '에서'], '영화 không patchim → 를.'),
    ('«학교___ 가요.»', '에', ['에서', '를'], 'Hướng tới + 가다 → 에.'),
    ('«도서관___ 공부해요.»', '에서', ['에', '을'], 'Hành động học → 에서.'),
    ('«집___ 있어요.»', '에', ['에서', '를'], 'Tồn tại + 있다 → 에.'),
    ('«세 시___ 만나요.»', '에', ['에서', '를'], 'Thời điểm → 에.'),
    ('«회사___ 일해요.»', '에서', ['에', '를'], 'Hành động làm việc → 에서.'),
    ('«시장» ứng với Hán-Việt nào, nghĩa là gì?', 'thị trường, nghĩa là chợ', ['thị trưởng', 'thị xã'], '市場.'),
  ]},
 ],
},
]
