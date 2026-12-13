# Chặng 2 · Sơ cấp 2 (TOPIK 2) · Bài 32–38
LV = 'Sơ cấp 2'

LESSONS = [
# ---------------------------------------------------------------- Bài 32
{
 'no': 32, 'slug': 'bat-quy-tac', 'title': 'Động từ bất quy tắc', 'bg': '더워요',
 'level': LV, 'goal': 'chia ㅂ, ㄷ, ㅅ, 르, ㅎ, ㄹ', 'time': 'khoảng 60 phút',
 'lead': 'Vì sao «덥다» thành «더워요» mà không phải «덥어요»? Tiếng Hàn có sáu nhóm bất quy tắc. Tin vui: mỗi nhóm đều theo một quy luật riêng, và chỉ xảy ra khi đuôi bắt đầu bằng nguyên âm.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Nguyên tắc chung',
   'b': [
    ('p', 'Bất quy tắc chỉ xảy ra khi đuôi phía sau **bắt đầu bằng nguyên âm** (như «-아요/-어요», «-았어요», «-(으)세요», «-(으)ㄹ 거예요»). Với đuôi bắt đầu bằng phụ âm («-고», «-지만», «-습니다») thì gốc **giữ nguyên**: «덥고», «덥지만», «덥습니다».'),
   ]},
  {'k': 'Phần 2', 'h': 'Sáu nhóm', 'id': 'sau-nhom',
   'b': [
    ('tbl', ['Nhóm', 'Quy luật', 'Ví dụ', 'Nhưng (quy tắc)'], [
      ['«ㅂ»', 'ㅂ → 우 (돕다, 곱다 → 오)', '«덥다» → «더워요», «쉽다» → «쉬워요», «돕다» → «도와요»', '«입다» → «입어요», «좁다» → «좁아요»'],
      ['«ㄷ»', 'ㄷ → ㄹ', '«듣다» → «들어요», «걷다» → «걸어요», «묻다» (hỏi) → «물어요»', '«받다» → «받아요», «닫다» → «닫아요»'],
      ['«ㅅ»', 'ㅅ rơi mất, không gộp nguyên âm', '«낫다» → «나아요», «짓다» → «지어요»', '«웃다» → «웃어요», «씻다» → «씻어요»'],
      ['«르»', '르 → ㄹ + 라/러', '«모르다» → «몰라요», «부르다» → «불러요», «빠르다» → «빨라요»', '(gần như mọi từ 르)'],
      ['«ㅎ»', 'ㅎ rơi, nguyên âm thành ㅐ', '«빨갛다» → «빨개요», «그렇다» → «그래요», «어떻다» → «어때요»', '«좋다» → «좋아요», «놓다» → «놓아요»'],
      ['«ㄹ»', 'ㄹ rơi trước ㄴ, ㅂ, ㅅ', '«살다» → «사세요», «삽니다», «사는»; «만들다» → «만드세요»', '«살아요» (trước 아/어 vẫn giữ)'],
    ], None),
    ('note', 'Không có cách nào nhìn mặt chữ để biết «-ㅂ», «-ㄷ», «-ㅅ» nào là bất quy tắc. Mẹo: hầu hết **tính từ** tận cùng «-ㅂ» đều bất quy tắc (덥다, 춥다, 쉽다, 어렵다, 맵다, 귀엽다, 가깝다…), còn động từ «-ㅂ» thì phần lớn là quy tắc (입다, 잡다, 씹다).'),
   ]},
  {'k': 'Phần 3', 'h': 'Máy chia động từ', 'id': 'may-chia',
   'b': [
    ('p', 'Máy đã biết khoảng 40 từ bất quy tắc thông dụng nhất. Thử gõ cả từ quy tắc lẫn bất quy tắc để so sánh:'),
    ('conj', 'both', ['덥다', '춥다', '돕다', '입다', '듣다', '받다', '낫다', '웃다', '모르다', '부르다', '빨갛다', '좋다', '어렵다', '가깝다']),
   ]},
  {'k': 'Phần 4', 'h': 'Dùng trong câu',
   'b': [
    ('lines', [
      ('오늘 너무 더워요.', 'o-neul neo-mu deo-wo-yo', 'Hôm nay nóng quá.'),
      ('한국어 시험이 어려웠어요.', 'han-gu-geo si-heo-mi eo-ryeo-wo-sseo-yo', 'Bài thi tiếng Hàn khó. (試驗 thí nghiệm = bài thi)'),
      ('음악을 들어요.', 'eu-ma-geul deu-reo-yo', 'Tôi nghe nhạc.'),
      ('감기가 다 나았어요.', 'gam-gi-ga da na-a-sseo-yo', 'Khỏi cảm hẳn rồi.'),
      ('그 사람 이름을 몰라요.', 'geu sa-ram i-reu-meul mol-la-yo', 'Tôi không biết tên người đó.'),
      ('하늘이 파래요.', 'ha-neu-ri pa-rae-yo', 'Bầu trời xanh.'),
      ('어디에 사세요?', 'eo-di-e sa-se-yo?', 'Anh/chị sống ở đâu ạ?'),
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Chia đúng', 'items': [
    ('«춥다» → 해요체?', '«추워요»', ['«춥어요»', '«추와요»'], 'ㅂ → 우 + 어 → 워.'),
    ('«걷다» (đi bộ) → 해요체?', '«걸어요»', ['«걷어요»', '«거어요»'], 'ㄷ → ㄹ.'),
    ('«받다» (nhận) → 해요체?', '«받아요»', ['«발아요»', '«바다요»'], 'Quy tắc.'),
    ('«모르다» → quá khứ?', '«몰랐어요»', ['«모르었어요»', '«모랐어요»'], ''),
    ('«그렇다» → 해요체?', '«그래요»', ['«그렇어요»', '«그러요»'], 'ㅎ rơi, thành ㅐ.'),
    ('«만들다» + -(으)세요?', '«만드세요»', ['«만들으세요»', '«만들세요»'], 'ㄹ rơi trước ㅅ.'),
    ('«덥다» + -지만?', '«덥지만»', ['«더워지만»', '«더우지만»'], 'Đuôi phụ âm → giữ nguyên gốc.'),
    ('«돕다» → 해요체?', '«도와요»', ['«도워요»', '«돕아요»'], '돕다, 곱다 → 와.'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 33
{
 'no': 33, 'slug': 'dinh-ngu', 'title': 'Định ngữ -(으)ㄴ/는/(으)ㄹ', 'bg': '맛있는',
 'level': LV, 'goal': 'nói “cái mà…”, “người mà…”', 'time': 'khoảng 55 phút',
 'lead': 'Tiếng Việt nói “món ăn ngon”, “người tôi gặp hôm qua”. Tiếng Hàn đảo ngược: phần bổ nghĩa đứng **trước** danh từ, và đuôi của nó cho biết thì: «맛있는 음식», «어제 만난 사람».',
 'secs': [
  {'k': 'Phần 1', 'h': 'Tính từ + danh từ',
   'b': [
    ('tbl', ['Gốc tính từ', 'Gắn', 'Ví dụ'], [
      ['không patchim', '«-ㄴ»', '«예쁘다» → «예쁜 꽃» bông hoa đẹp'],
      ['có patchim', '«-은»', '«작다» → «작은 집» căn nhà nhỏ'],
      ['«있다/없다»', '«-는»', '«맛있는 음식» món ngon, «재미없는 영화» phim chán'],
      ['patchim ㄹ', 'ㄹ rơi + «-ㄴ»', '«길다» → «긴 머리» tóc dài'],
      ['bất quy tắc ㅂ', 'ㅂ → 운', '«춥다» → «추운 날» ngày lạnh'],
    ], None),
   ]},
  {'k': 'Phần 2', 'h': 'Động từ + danh từ: ba thì',
   'b': [
    ('tbl', ['Thì', 'Gắn vào gốc', 'Ví dụ'], [
      ['hiện tại', '«-는»', '«먹는 사람» người đang ăn'],
      ['quá khứ', '«-(으)ㄴ»', '«먹은 음식» món đã ăn, «간 곳» nơi đã đến'],
      ['tương lai', '«-(으)ㄹ»', '«먹을 음식» món sẽ ăn, «할 일» việc phải làm'],
    ], None),
    ('lines', [
      ('지금 공부하는 학생', 'ji-geum gong-bu-ha-neun hak-ssaeng', 'học sinh đang học bây giờ'),
      ('어제 만난 사람', 'eo-je man-nan sa-ram', 'người tôi đã gặp hôm qua'),
      ('내일 볼 영화', 'nae-il bol yeong-hwa', 'bộ phim sẽ xem ngày mai'),
      ('제가 좋아하는 음식은 쌀국수예요.', 'je-ga jo-a-ha-neun eum-si-geun ssal-guk-su-ye-yo', 'Món tôi thích là phở.'),
      ('한국에서 사는 베트남 사람이 많아요.', 'han-gu-ge-seo sa-neun be-teu-nam sa-ra-mi ma-na-yo', 'Có nhiều người Việt sống ở Hàn. («살다» → «사는»)'),
    ]),
    ('tip', 'Đọc câu tiếng Hàn có định ngữ dài: tìm **danh từ cuối cùng** trước, rồi đọc ngược ra. «제가 어제 시장에서 산 사과» → “quả táo” ← “mà tôi mua” ← “ở chợ hôm qua”.'),
   ]},
  {'k': 'Phần 3', 'h': '«N인 N»: danh từ làm định ngữ',
   'b': [
    ('p', '«이다» thành «인»: «의사인 언니» (chị gái là bác sĩ), «학생인 동생» (em đang là học sinh).'),
   ]},
  {'k': 'Phần 4', 'h': 'Hội thoại',
   'b': [
    ('dlg', 'Tìm người', [
      ('Minh', '저 사람 누구예요?', 'jeo sa-ram nu-gu-ye-yo?', 'Người kia là ai vậy?'),
      ('Ji-su', '어느 사람이요? 안경 쓴 사람이요?', 'eo-neu sa-ra-mi-yo? an-gyeong sseun sa-ra-mi-yo?', 'Người nào cơ? Người đeo kính à?'),
      ('Minh', '아니요, 빨간 옷을 입은 사람이요.', 'a-ni-yo, ppal-gan o-seul i-beun sa-ra-mi-yo', 'Không, người mặc áo đỏ ấy.'),
      ('Ji-su', '아, 우리 회사에 새로 온 디자이너예요.', 'a, u-ri hoe-sa-e sae-ro on di-ja-i-neo-ye-yo', 'À, đó là nhà thiết kế mới vào công ty mình.'),
    ]),
    ('note', 'Đeo kính, đội mũ, đi giày, mặc áo: mỗi thứ một động từ khác nhau! «안경을 **쓰다**», «모자를 **쓰다**», «옷을 **입다**», «신발을 **신다**», «시계를 **차다**».'),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('“Căn nhà to” là?', '«큰 집»', ['«크는 집»', '«큰은 집»'], '크다 → 큰.'),
    ('“Món ngon” là?', '«맛있는 음식»', ['«맛있은 음식»', '«맛있 음식»'], '있다 → 는.'),
    ('“Người tôi gặp hôm qua” là?', '«어제 만난 사람»', ['«어제 만나는 사람»', '«어제 만날 사람»'], 'Quá khứ → -ㄴ.'),
    ('“Việc phải làm” là?', '«할 일»', ['«한 일»', '«하는 일»'], 'Tương lai → -ㄹ.'),
    ('«살다» + -는 → ?', '«사는»', ['«살는»', '«살은»'], 'ㄹ rơi trước ㄴ.'),
    ('«춥다» + định ngữ → ?', '«추운»', ['«춥은»', '«추은»'], 'ㅂ → 운.'),
    ('“Đeo kính” là?', '«안경을 쓰다»', ['«안경을 입다»', '«안경을 신다»'], ''),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 34
{
 'no': 34, 'slug': 'duong-di-giao-thong', 'title': 'Đường đi và giao thông', 'bg': '지하철',
 'level': LV, 'goal': 'đi tàu điện ngầm, xe buýt',
 'lead': 'Seoul có một trong những hệ thống tàu điện ngầm tốt nhất thế giới. Bài này giúp bạn hỏi đường, đổi tàu, đi xe buýt, và hiểu thông báo trên tàu.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Từ mới',
   'b': [
    ('words', [
      ('타다', 'ta-da', 'lên (xe), đi (phương tiện)', 'Dùng với 을/를: «버스를 타요».'),
      ('내리다', 'nae-ri-da', 'xuống xe'),
      ('갈아타다', 'ga-ra-ta-da', 'đổi tàu, đổi xe'),
      ('호선', 'ho-seon', 'tuyến (tàu điện)', 'Hán-Hàn 號線 “hiệu tuyến”: «2호선» tuyến số 2.'),
      ('정류장', 'jeong-nyu-jang', 'trạm xe buýt', 'Hán-Hàn 停留場 “đình lưu trường”.'),
      ('출구', 'chul-gu', 'lối ra (số …)'),
      ('교통카드', 'gyo-tong-ka-deu', 'thẻ giao thông', '交通 “giao thông”.'),
      ('오른쪽 / 왼쪽', 'o-reun-jjok / oen-jjok', 'bên phải / bên trái'),
      ('똑바로 / 쭉', 'ttok-ppa-ro / jjuk', 'thẳng'),
      ('건너다', 'geon-neo-da', 'băng qua (đường)'),
      ('걸리다', 'geol-li-da', 'mất (thời gian)'),
      ('걸어서', 'geo-reo-seo', 'đi bộ'),
    ]),
   ]},
  {'k': 'Phần 2', 'h': 'Ngữ pháp: «(으)로» và «에서 … 까지»',
   'b': [
    ('p', '«(으)로» gắn sau danh từ: **bằng** (phương tiện) và **về phía** (hướng). Sau patchim dùng «으로», sau nguyên âm và sau «ㄹ» dùng «로».'),
    ('lines', [
      ('지하철로 가요.', 'ji-ha-cheol-lo ga-yo', 'Tôi đi bằng tàu điện ngầm.'),
      ('버스로 30분 걸려요.', 'beo-seu-ro sam-sip-ppun geol-lyeo-yo', 'Đi xe buýt mất 30 phút.'),
      ('오른쪽으로 가세요.', 'o-reun-jjo-geu-ro ga-se-yo', 'Đi về phía bên phải.'),
      ('집에서 회사까지 얼마나 걸려요?', 'ji-be-seo hoe-sa-kka-ji eol-ma-na geol-lyeo-yo?', 'Từ nhà đến công ty mất bao lâu?'),
    ]),
   ]},
  {'k': 'Phần 3', 'h': 'Hỏi đường',
   'b': [
    ('dlg', 'Trên phố', [
      ('Lan', '실례합니다. 경복궁에 어떻게 가요?', 'sil-lye-ham-ni-da. gyeong-bok-kkung-e eo-tteo-ke ga-yo?', 'Xin lỗi, đến cung Gyeongbok đi thế nào ạ?'),
      ('Người đi đường', '지하철 3호선을 타세요. 경복궁역에서 내리세요.', 'ji-ha-cheol sam-ho-seo-neul ta-se-yo. gyeong-bok-kkung-nyeo-ge-seo nae-ri-se-yo', 'Chị đi tàu tuyến 3, xuống ở ga Gyeongbokgung.'),
      ('Lan', '여기에서 가까워요?', 'yeo-gi-e-seo ga-kka-wo-yo?', 'Từ đây có gần không ạ?'),
      ('Người đi đường', '네, 두 정거장이에요. 5번 출구로 나가세요.', 'ne, du jeong-geo-jang-i-e-yo. o-beon chul-gu-ro na-ga-se-yo', 'Gần, hai ga thôi. Chị ra cửa số 5.'),
      ('Lan', '감사합니다!', 'gam-sa-ham-ni-da!', 'Cảm ơn ạ!'),
    ]),
    ('lines', [
      ('똑바로 가다가 오른쪽으로 도세요.', 'ttok-ppa-ro ga-da-ga o-reun-jjo-geu-ro do-se-yo', 'Đi thẳng rồi rẽ phải. («-다가» = đang … thì)'),
      ('횡단보도를 건너세요.', 'hoeng-dan-bo-do-reul geon-neo-se-yo', 'Hãy băng qua vạch sang đường. (橫斷步道 hoành đoạn bộ đạo)'),
      ('다음 역에서 2호선으로 갈아타세요.', 'da-eum yeo-ge-seo i-ho-seo-neu-ro ga-ra-ta-se-yo', 'Đổi sang tuyến 2 ở ga tiếp theo.'),
    ]),
   ]},
  {'k': 'Phần 4', 'h': 'Thông báo trên tàu',
   'b': [
    ('read', '이번 역은 시청, 시청역입니다. 내리실 문은 오른쪽입니다. 1호선으로 갈아타실 고객께서는 이번 역에서 내리시기 바랍니다.',
     'i-beon yeo-geun si-cheong, si-cheong-yeo-gim-ni-da. nae-ri-sil mu-neun o-reun-jjo-gim-ni-da. i-ro-seo-neu-ro ga-ra-ta-sil go-gaek-kke-seo-neun i-beon yeo-ge-seo nae-ri-si-gi ba-ram-ni-da.',
     'Ga này là ga Toà thị chính (市廳 thị sảnh). Cửa xuống ở bên phải. Quý khách (顧客 cố khách) muốn đổi sang tuyến 1 xin vui lòng xuống ở ga này.'),
    ('tip', 'Ở Seoul, thẻ giao thông (T-money) mua ở cửa hàng tiện lợi, dùng cho cả tàu điện, xe buýt và taxi. Nhớ **quẹt thẻ cả khi xuống xe buýt** để được giảm giá khi đổi xe.'),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('“Đi bằng taxi” là?', '«택시로 가요»', ['«택시에 가요»', '«택시를 가요»'], '(으)로 = bằng.'),
    ('“Lên xe buýt” dùng trợ từ nào?', '«버스를 타요»', ['«버스에 타요» là duy nhất đúng', '«버스로 타요»'], 'Thường dùng 을/를 타다.'),
    ('«갈아타다» nghĩa là?', 'đổi tàu, đổi xe', ['xuống xe', 'đi bộ'], ''),
    ('“Mất bao lâu?” là?', '«얼마나 걸려요?»', ['«얼마예요?»', '«몇 시예요?»'], ''),
    ('«정류장» là?', 'trạm xe buýt', ['bãi đỗ xe', 'nhà ga'], '停留場.'),
    ('“Rẽ trái” là?', '«왼쪽으로 도세요»', ['«오른쪽으로 도세요»', '«똑바로 가세요»'], ''),
  ]},
  {'title': 'Nghe và chọn', 'hint': 'Bấm loa để nghe.', 'items': [
    ('Cửa xuống ở bên nào?', 'bên phải', ['bên trái', 'không nói'], '«오른쪽».', '내리실 문은 오른쪽입니다'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 35
{
 'no': 35, 'slug': 'suc-khoe', 'title': 'Sức khoẻ, đi khám', 'bg': '아파요',
 'level': LV, 'goal': 'tả triệu chứng, mua thuốc',
 'lead': 'Ốm ở nước ngoài là lúc cần ngôn ngữ nhất. Bài này cho bạn từ vựng cơ thể, cách tả triệu chứng, đọc hướng dẫn dùng thuốc, cùng hai mẫu ngữ pháp “phải làm” và “đừng làm”.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Cơ thể và triệu chứng',
   'b': [
    ('words', [
      ('머리', 'meo-ri', 'đầu'), ('목', 'mok', 'cổ, họng'), ('배', 'bae', 'bụng'),
      ('이', 'i', 'răng'), ('허리', 'heo-ri', 'lưng (eo)'), ('다리', 'da-ri', 'chân'),
      ('감기', 'gam-gi', 'cảm cúm', 'Hán-Hàn 感氣 “cảm khí”.'),
      ('열', 'yeol', 'sốt', 'Hán-Hàn 熱 “nhiệt”.'),
      ('기침', 'gi-chim', 'ho'),
      ('콧물', 'kon-mul', 'nước mũi'),
      ('약', 'yak', 'thuốc', 'Hán-Hàn 藥 “dược”.'),
      ('처방전', 'cheo-bang-jeon', 'đơn thuốc', 'Hán-Hàn 處方箋 “xử phương tiên”.'),
    ]),
    ('lines', [
      ('머리가 아파요.', 'meo-ri-ga a-pa-yo', 'Tôi đau đầu. («아프다» → «아파요»)'),
      ('감기에 걸렸어요.', 'gam-gi-e geol-lyeo-sseo-yo', 'Tôi bị cảm.'),
      ('열이 나요.', 'yeo-ri na-yo', 'Tôi bị sốt.'),
      ('기침을 해요. 콧물이 나요.', 'gi-chi-meul hae-yo. kon-mu-ri na-yo', 'Tôi ho. Tôi sổ mũi.'),
      ('배탈이 났어요.', 'bae-ta-ri na-sseo-yo', 'Tôi bị đau bụng, đi ngoài.'),
      ('어제부터 아팠어요.', 'eo-je-bu-teo a-pa-sseo-yo', 'Tôi ốm từ hôm qua.'),
    ]),
   ]},
  {'k': 'Phần 2', 'h': '«-아/어야 해요»: phải',
   'b': [
    ('p', 'Chia như «-아요/-어요», thay «요» bằng **«야 해요»** (hoặc «야 돼요», thân mật hơn):'),
    ('lines', [
      ('약을 먹어야 해요.', 'ya-geul meo-geo-ya hae-yo', 'Phải uống thuốc. (Người Hàn nói “ăn thuốc” 먹다)'),
      ('푹 쉬어야 돼요.', 'puk swi-eo-ya dwae-yo', 'Phải nghỉ ngơi cho đẫy.'),
      ('병원에 가야 해요.', 'byeong-wo-ne ga-ya hae-yo', 'Phải đi bệnh viện.'),
    ]),
   ]},
  {'k': 'Phần 3', 'h': '«-지 마세요»: đừng',
   'b': [
    ('p', 'Gắn **«-지 마세요»** vào gốc để nói “đừng”:'),
    ('lines', [
      ('술을 마시지 마세요.', 'su-reul ma-si-ji ma-se-yo', 'Đừng uống rượu.'),
      ('찬 음식을 먹지 마세요.', 'chan eum-si-geul meok-jji ma-se-yo', 'Đừng ăn đồ lạnh.'),
      ('걱정하지 마세요.', 'geok-jjeong-ha-ji ma-se-yo', 'Đừng lo lắng.'),
    ]),
   ]},
  {'k': 'Phần 4', 'h': 'Ở phòng khám và nhà thuốc',
   'b': [
    ('dlg', 'Khám bệnh', [
      ('Bác sĩ', '어디가 아프세요?', 'eo-di-ga a-peu-se-yo?', 'Anh đau ở đâu?'),
      ('Minh', '목이 아프고 열이 나요.', 'mo-gi a-peu-go yeo-ri na-yo', 'Tôi đau họng và sốt.'),
      ('Bác sĩ', '언제부터 아프셨어요?', 'eon-je-bu-teo a-peu-syeo-sseo-yo?', 'Anh đau từ khi nào?'),
      ('Minh', '그저께부터요.', 'geu-jeo-kke-bu-teo-yo', 'Từ hôm kia ạ.'),
      ('Bác sĩ', '감기예요. 약을 드시고 푹 쉬세요. 찬 물은 마시지 마세요.', 'gam-gi-ye-yo. ya-geul deu-si-go puk swi-se-yo. chan mu-reun ma-si-ji ma-se-yo', 'Anh bị cảm. Uống thuốc và nghỉ ngơi cho khoẻ. Đừng uống nước lạnh.'),
    ]),
    ('read', '하루에 세 번, 식후 30분에 드세요. 이 약을 먹고 운전하지 마세요.',
     'ha-ru-e se beon, si-ku sam-sip-ppu-ne deu-se-yo. i ya-geul meok-kko un-jeon-ha-ji ma-se-yo.',
     'Ngày uống ba lần, 30 phút sau khi ăn (食後 thực hậu). Sau khi uống thuốc này không được lái xe.'),
    ('note', 'Số khẩn cấp ở Hàn Quốc: **119** (cấp cứu, cứu hoả), **112** (cảnh sát), **1345** (tổng đài cho người nước ngoài, có tiếng Việt). Ở Hàn, phải có đơn của bác sĩ mới mua được nhiều loại thuốc; thuốc cảm, hạ sốt thông thường thì mua được ở nhà thuốc hoặc cửa hàng tiện lợi.'),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('“Tôi bị cảm” là?', '«감기에 걸렸어요»', ['«감기가 있어요» là duy nhất đúng', '«감기를 했어요»'], 'Thành ngữ: 감기에 걸리다.'),
    ('“Phải uống thuốc” là?', '«약을 먹어야 해요»', ['«약을 먹지 마세요»', '«약을 먹고 싶어요»'], ''),
    ('“Đừng lo” là?', '«걱정하지 마세요»', ['«걱정해야 해요»', '«걱정 안 했어요»'], ''),
    ('«식후» nghĩa là?', 'sau bữa ăn', ['trước bữa ăn', 'trong bữa ăn'], '食後.'),
    ('Gọi cấp cứu ở Hàn bấm số?', '119', ['115', '113'], ''),
    ('«열이 나요» nghĩa là?', 'Tôi bị sốt', ['Tôi bị ho', 'Tôi bị đau đầu'], '熱.'),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 36
{
 'no': 36, 'slug': 'dien-thoai-nhan-tin', 'title': 'Điện thoại và nhắn tin', 'bg': 'ㅋㅋ',
 'level': LV, 'goal': 'đọc, viết tin nhắn KakaoTalk',
 'lead': 'Hầu như mọi người Hàn dùng KakaoTalk. Bài này dạy cách nghe gọi điện thoại, cách nhắn tin, và giải mã những tin nhắn toàn phụ âm như «ㅋㅋㅋ», «ㅇㅇ», «ㄱㅅ».',
 'secs': [
  {'k': 'Phần 1', 'h': 'Gọi điện',
   'b': [
    ('lines', [
      ('여보세요?', 'yeo-bo-se-yo?', 'A lô?'),
      ('거기 김민수 씨 댁이죠?', 'geo-gi gim-min-su ssi dae-gi-jyo?', 'Đó là nhà anh Kim Min-su phải không ạ? («-죠» = phải không)'),
      ('지수 씨 좀 바꿔 주세요.', 'ji-su ssi jom ba-kkwo ju-se-yo', 'Cho tôi gặp chị Ji-su. (nghĩa đen: đổi máy cho Ji-su)'),
      ('잠깐만 기다리세요.', 'jam-kkan-man gi-da-ri-se-yo', 'Xin đợi một chút.'),
      ('지금 안 계세요.', 'ji-geum an gye-se-yo', 'Bây giờ không có ở đây ạ.'),
      ('전화 잘못 거셨어요.', 'jeon-hwa jal-mot geo-syeo-sseo-yo', 'Anh gọi nhầm số rồi.'),
      ('이따가 다시 전화할게요.', 'i-tta-ga da-si jeon-hwa-hal-kke-yo', 'Lát nữa tôi gọi lại.'),
      ('메시지 남겨 주세요.', 'me-si-ji nam-gyeo ju-se-yo', 'Xin để lại tin nhắn.'),
    ]),
   ]},
  {'k': 'Phần 2', 'h': 'Viết tắt trong tin nhắn',
   'b': [
    ('tbl', ['Viết', 'Từ gốc', 'Nghĩa'], [
      ['«ㅋㅋㅋ»', 'tiếng cười “khà khà”', 'haha (càng nhiều ㅋ càng buồn cười)'],
      ['«ㅎㅎ»', 'tiếng cười “hì hì”', 'hihi, nhẹ nhàng hơn'],
      ['«ㅠㅠ», «ㅜㅜ»', 'hình mắt khóc', 'huhu'],
      ['«ㅇㅇ»', '«응응»', 'ừ ừ'],
      ['«ㄱㅅ»', '«감사»', 'cảm ơn'],
      ['«ㅈㅅ»', '«죄송»', 'xin lỗi'],
      ['«ㄴㄴ»', '«노노» (no no)', 'không không'],
      ['«ㅊㅋ»', '«축하»', 'chúc mừng'],
      ['«넵»', '«네»', 'vâng (vui vẻ, nhanh nhẹn)'],
    ], None),
    ('note', 'Viết tắt bằng phụ âm chỉ dùng với **bạn bè**. Nhắn cho sếp, giáo viên, khách hàng thì viết đầy đủ và dùng đuôi lịch sự. «넵» thì dùng được với đồng nghiệp, nghe tươi tắn hơn «네».'),
   ]},
  {'k': 'Phần 3', 'h': 'Một đoạn chat',
   'b': [
    ('dlg', 'KakaoTalk', [
      ('Ji-su', '란 씨! 내일 시간 있어요?', 'ran ssi! nae-il si-gan i-sseo-yo?', 'Lan ơi! Mai chị rảnh không?'),
      ('Lan', '네 있어요 ㅎㅎ 왜요?', 'ne i-sseo-yo. wae-yo?', 'Có ạ hihi. Sao thế?'),
      ('Ji-su', '제 생일 파티 해요! 저녁 7시 홍대에서요', 'je saeng-il pa-ti hae-yo! jeo-nyeok il-gop-ssi hong-dae-e-seo-yo', 'Em tổ chức tiệc sinh nhật! 7 giờ tối ở Hongdae.'),
      ('Lan', '와 ㅊㅋㅊㅋ!! 꼭 갈게요', 'wa chu-ka chu-ka!! kkok gal-kke-yo', 'Ồ chúc mừng chúc mừng!! Chị nhất định sẽ đến.'),
      ('Ji-su', 'ㅋㅋㅋ 고마워요. 이따 주소 보낼게요', 'go-ma-wo-yo. i-tta ju-so bo-nael-kke-yo', 'Hahaha cảm ơn chị. Lát em gửi địa chỉ.'),
      ('Lan', '넵 ㄱㅅ!', 'nep gam-sa!', 'Vâng, cảm ơn!'),
    ]),
    ('tip', 'Tin nhắn tiếng Hàn thường bỏ dấu câu, và người ta đọc «ㅋㅋㅋ», «ㅊㅋ» thành tiếng như thật: «크크», «축하». Máy đọc trong bài sẽ bỏ qua các phụ âm đứng riêng.'),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('Nghe máy, người Hàn nói?', '«여보세요?»', ['«안녕히 계세요»', '«실례합니다»'], ''),
    ('«잠깐만 기다리세요» nghĩa là?', 'Xin đợi một chút', ['Gọi lại sau', 'Gọi nhầm số'], ''),
    ('«ㅋㅋㅋ» nghĩa là?', 'haha', ['huhu', 'cảm ơn'], ''),
    ('«ㄱㅅ» viết tắt của?', '«감사»', ['«가세요»', '«괜찮아요»'], ''),
    ('Nhắn cho giáo viên nên viết?', 'đầy đủ, đuôi lịch sự', ['«ㅇㅇ»', '«ㄱㅅㄱㅅ»'], ''),
    ('“Cho tôi gặp anh Min-su” là?', '«민수 씨 좀 바꿔 주세요»', ['«민수 씨 좀 보내 주세요»', '«민수 씨 계세요»'], ''),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 37
{
 'no': 37, 'slug': 'ban-mal-xung-ho', 'title': 'Nói trống không 반말 và xưng hô', 'bg': '반말',
 'level': LV, 'goal': 'gọi 오빠, 언니, 선배 đúng chỗ',
 'lead': 'Người Việt xưng hô anh, chị, em theo tuổi, và người Hàn cũng thế. Bài này dạy «반말» (lối nói thân mật) và cách gọi người khác cho đúng, điều mà phim Hàn dùng liên tục.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Từ 해요체 sang 반말',
   'b': [
    ('p', '«반말» ‹ban-mal› (半말: “nửa lời”) dùng với bạn thân cùng tuổi, người nhỏ tuổi hơn, người trong gia đình. Cách chuyển rất dễ:'),
    ('tbl', ['해요체', '반말', 'Quy tắc'], [
      ['«먹어요»', '«먹어»', 'bỏ «요»'],
      ['«갔어요»', '«갔어»', 'bỏ «요»'],
      ['«학생이에요»', '«학생이야»', '«이에요» → «이야»'],
      ['«의사예요»', '«의사야»', '«예요» → «야»'],
      ['«네» / «아니요»', '«응» / «아니»', ''],
      ['«저», «제가»', '«나», «내가»', ''],
      ['«갈까요?»', '«갈까?»', 'bỏ «요»'],
      ['«가세요»', '«가»', 'mệnh lệnh'],
      ['«갑시다»', '«가자»', 'rủ rê: «-자»'],
    ], None),
    ('lines', [
      ('밥 먹었어?', 'bap meo-geo-sseo?', 'Ăn cơm chưa?'),
      ('응, 먹었어. 너는?', 'eung, meo-geo-sseo. neo-neun?', 'Ừ, ăn rồi. Còn cậu?'),
      ('같이 영화 보자!', 'ga-chi yeong-hwa bo-ja!', 'Cùng xem phim đi!'),
    ]),
    ('note', 'Đừng tự ý dùng 반말 với người mới quen, dù họ nhỏ tuổi hơn. Đợi đến khi ai đó đề nghị: «말 놓을까요?» ‹mal no-eul-kka-yo› “Mình nói chuyện thoải mái nhé?” hoặc «말 편하게 하세요» “Cứ nói thoải mái đi”.'),
   ]},
  {'k': 'Phần 2', 'h': 'Gọi anh, chị',
   'b': [
    ('p', 'Cách gọi anh chị **phụ thuộc giới tính của người gọi**, điều người Việt hay nhầm:'),
    ('tbl', ['', 'Người gọi là nam', 'Người gọi là nữ'], [
      ['anh (lớn tuổi hơn, nam)', '«형» ‹hyeong›', '«오빠» ‹o-ppa›'],
      ['chị (lớn tuổi hơn, nữ)', '«누나» ‹nu-na›', '«언니» ‹eon-ni›'],
      ['em (nhỏ tuổi hơn)', '«동생» hoặc gọi tên', '«동생» hoặc gọi tên'],
    ], None),
    ('p', 'Những từ này dùng cả với người không cùng huyết thống, như tiếng Việt: cô gái gọi anh khoá trên là «오빠», chàng trai gọi chị đồng nghiệp thân là «누나».'),
   ]},
  {'k': 'Phần 3', 'h': 'Gọi người ngoài gia đình',
   'b': [
    ('tbl', ['Từ', 'Gọi ai'], [
      ['«선배» ‹seon-bae›', 'đàn anh, đàn chị khoá trên (先輩 tiền bối)'],
      ['«후배» ‹hu-bae›', 'đàn em khoá dưới (後輩 hậu bối)'],
      ['«선생님» ‹seon-saeng-nim›', 'giáo viên, bác sĩ, và người lớn tuổi bạn muốn tôn trọng'],
      ['«사장님» ‹sa-jang-nim›', 'giám đốc; cũng dùng để gọi chủ quán, chủ cửa hàng'],
      ['«아저씨» ‹a-jeo-ssi›', 'chú, bác (đàn ông trung niên)'],
      ['«아주머니», «이모»', 'cô, dì (phụ nữ trung niên); «이모» hay dùng gọi cô chủ quán ăn'],
      ['«할아버지», «할머니»', 'ông, bà (người cao tuổi)'],
      ['«손님» ‹son-nim›', 'quý khách'],
    ], None),
    ('tip', 'Trong công ty, người Hàn gọi nhau bằng **chức vụ + 님**: «부장님» (trưởng phòng), «과장님» (trưởng nhóm), không gọi tên. Đại từ «당신» (“anh, em, bạn”) có trong sách nhưng hầu như **không dùng** để gọi người đối diện, vì dễ nghe như gây gổ; vợ chồng thì dùng được.'),
   ]},
  {'k': 'Phần 4', 'h': 'Hỏi tuổi',
   'b': [
    ('p', 'Người Hàn hỏi tuổi ngay khi quen để biết cách xưng hô, thường hỏi **năm sinh**:'),
    ('lines', [
      ('몇 년생이에요?', 'myeon nyeon-saeng-i-e-yo?', 'Bạn sinh năm bao nhiêu?'),
      ('저는 2000년생이에요.', 'jeo-neun i-cheon-nyeon-saeng-i-e-yo', 'Tôi sinh năm 2000.'),
      ('아, 그럼 제가 언니네요! 말 편하게 해.', 'a, geu-reom je-ga eon-ni-ne-yo! mal pyeon-ha-ge hae', 'À, vậy chị là chị rồi! Em cứ nói chuyện thoải mái đi.'),
    ]),
    ('note', 'Từ tháng 6/2023, Hàn Quốc chính thức dùng **tuổi quốc tế** (tính theo ngày sinh) trong luật và giấy tờ, bỏ cách “tuổi Hàn” cộng thêm 1–2 tuổi. Nhưng khi xưng hô, người ta vẫn quen so **năm sinh**.'),
   ]},
 ],
 'quiz': [
  {'title': 'Ôn tập', 'items': [
    ('Một cô gái gọi anh trai lớn hơn là?', '«오빠»', ['«형»', '«누나»'], ''),
    ('Một chàng trai gọi chị lớn hơn là?', '«누나»', ['«언니»', '«오빠»'], ''),
    ('«학생이에요» → 반말?', '«학생이야»', ['«학생이에»', '«학생야»'], 'Sau patchim → 이야.'),
    ('“Cùng đi nào!” (반말)', '«가자!»', ['«가요!»', '«갑시다!»'], ''),
    ('«선배» nghĩa là?', 'đàn anh, đàn chị khoá trên', ['bạn cùng lớp', 'giáo viên'], '先輩.'),
    ('Gọi cô chủ quán ăn thân mật bằng?', '«이모»', ['«언니» là duy nhất đúng', '«당신»'], ''),
    ('Nên dùng 반말 với người mới quen nhỏ tuổi hơn không?', 'chưa nên, chờ họ đề nghị', ['có, luôn luôn', 'chỉ khi họ là nữ'], ''),
  ]},
 ],
},
# ---------------------------------------------------------------- Bài 38
{
 'no': 38, 'slug': 'tong-ket-a2', 'title': 'Tổng kết sơ cấp 2', 'bg': '여행',
 'level': LV, 'goal': 'xử lý tình huống du lịch', 'time': 'khoảng 60 phút',
 'lead': 'Bạn đã đi hết Chặng 2, tương đương TOPIK cấp 2. Bài tổng kết đặt bạn vào một chuyến du lịch Hàn Quốc: khách sạn, tàu điện, quán ăn, nhà thuốc, kèm bài đọc dài và bài kiểm tra tổng hợp.',
 'secs': [
  {'k': 'Phần 1', 'h': 'Ở khách sạn',
   'b': [
    ('dlg', 'Nhận phòng', [
      ('Lễ tân', '어서 오십시오. 예약하셨습니까?', 'eo-seo o-sip-ssi-o. ye-ya-ka-syeot-sseum-ni-kka?', 'Kính chào quý khách. Quý khách đã đặt phòng chưa ạ?'),
      ('Minh', '네, 팜 민 이름으로 예약했어요.', 'ne, pam min i-reu-meu-ro ye-ya-kae-sseo-yo', 'Vâng, tôi đặt dưới tên Phạm Minh.'),
      ('Lễ tân', '여권 좀 보여 주시겠어요?', 'yeo-kkwon jom bo-yeo ju-si-ge-sseo-yo?', 'Quý khách cho xem hộ chiếu được không ạ? (旅券 lữ khoán)'),
      ('Minh', '여기 있어요. 체크아웃은 몇 시예요?', 'yeo-gi i-sseo-yo. che-keu-a-u-seun myeot-ssi-ye-yo?', 'Đây ạ. Mấy giờ trả phòng?'),
      ('Lễ tân', '11시입니다. 아침 식사는 7시부터 10시까지 1층에서 하실 수 있습니다.', 'yeol-han-si-im-ni-da. a-chim sik-ssa-neun il-gop-ssi-bu-teo yeol-si-kka-ji il-cheung-e-seo ha-sil ssu it-sseum-ni-da', '11 giờ ạ. Bữa sáng phục vụ từ 7 đến 10 giờ ở tầng 1 (層 tầng).'),
      ('Minh', '와이파이 비밀번호가 뭐예요?', 'wa-i-pa-i bi-mil-beon-ho-ga mwo-ye-yo?', 'Mật khẩu wifi là gì ạ? (秘密番號 bí mật phiên hiệu)'),
    ]),
   ]},
  {'k': 'Phần 2', 'h': 'Bài đọc: Chuyến đi Gyeongju',
   'b': [
    ('read', '지난 주말에 경주에 다녀왔어요. 경주는 신라의 수도였어요. 그래서 오래된 절과 왕릉이 많아요. 서울에서 KTX를 타고 두 시간쯤 걸렸어요. 첫날은 자전거를 빌려서 시내를 구경했어요. 날씨가 좀 추웠지만 경치가 정말 아름다웠어요. 저녁에는 한옥 게스트하우스에서 잤어요. 다음 날 불국사에 갔어요. 사람이 많아서 사진을 찍기 어려웠어요. 경주에서 먹은 한정식이 제일 기억에 남아요. 다음에는 부모님하고 같이 오고 싶어요.',
     'ji-nan ju-ma-re gyeong-ju-e da-nyeo-wa-sseo-yo. gyeong-ju-neun sil-la-ui su-do-yeo-sseo-yo. geu-rae-seo o-rae-doen jeol-gwa wang-neung-i ma-na-yo. seo-u-re-seo ke-i-ti-ek-seu-reul ta-go du si-gan-jjeum geol-lyeo-sseo-yo. cheon-na-reun ja-jeon-geo-reul bil-lyeo-seo si-nae-reul gu-gyeong-hae-sseo-yo. nal-ssi-ga jom chu-wot-jji-man gyeong-chi-ga jeong-mal a-reum-da-wo-sseo-yo. jeo-nyeo-ge-neun ha-nok ge-seu-teu-ha-u-seu-e-seo ja-sseo-yo. da-eum na-ri bul-guk-sa-e ga-sseo-yo. sa-ra-mi ma-na-seo sa-ji-neul jjik-kki eo-ryeo-wo-sseo-yo. gyeong-ju-e-seo meo-geun han-jeong-si-gi je-il gi-eo-ge na-ma-yo. da-eu-me-neun bu-mo-nim-ha-go ga-chi o-go si-peo-yo.',
     'Cuối tuần trước tôi đã đi Gyeongju về. Gyeongju từng là kinh đô của Silla. Vì vậy có nhiều chùa cổ và lăng vua (王陵 vương lăng). Từ Seoul đi KTX mất khoảng hai tiếng. Ngày đầu tôi thuê xe đạp (自轉車 tự chuyển xa) đi ngắm phố. Thời tiết hơi lạnh nhưng phong cảnh (景致 cảnh trí) đẹp thật sự. Buổi tối tôi ngủ ở nhà khách kiểu nhà truyền thống hanok. Ngày hôm sau tôi đến chùa Bulguksa (佛國寺 Phật Quốc tự). Đông người nên khó chụp ảnh. Bữa cơm truyền thống (韓定食 Hàn định thực) ăn ở Gyeongju là điều tôi nhớ nhất. Lần sau tôi muốn đến cùng bố mẹ.'),
   ]},
  {'k': 'Phần 3', 'h': 'Tự đánh giá Chặng 2',
   'b': [
    ('list', [
      'Nói dự định, mong muốn, rủ rê, hứa hẹn (bài 25, 26).',
      'Nối câu bằng «-고, -지만, -아서/어서» (bài 27).',
      'Nói khả năng, nhờ người khác (bài 28).',
      'Dùng kính ngữ «-(으)시-» và các từ kính trọng chính (bài 30).',
      'Nghe hiểu 합니다체 trong thông báo, tự giới thiệu trang trọng (bài 31).',
      'Chia sáu nhóm bất quy tắc (bài 32).',
      'Dùng định ngữ ba thì (bài 33).',
      'Hỏi đường, đi tàu, đi khám, gọi điện, nhắn tin (bài 34–36).',
      'Xưng hô đúng, biết khi nào dùng 반말 (bài 37).',
    ]),
   ]},
 ],
 'quiz': [
  {'title': 'Đọc hiểu', 'hint': 'Dựa vào bài đọc “Chuyến đi Gyeongju”.', 'items': [
    ('Gyeongju từng là kinh đô của?', 'Silla', ['Joseon', 'Goryeo'], '«신라의 수도».'),
    ('Ngày đầu người viết làm gì?', 'thuê xe đạp ngắm phố', ['đi chùa Bulguksa', 'ăn cơm truyền thống'], ''),
    ('Vì sao khó chụp ảnh ở Bulguksa?', 'vì đông người', ['vì trời mưa', 'vì cấm chụp'], '«사람이 많아서».'),
    ('Lần sau người viết muốn đi với ai?', 'bố mẹ', ['bạn bè', 'một mình'], ''),
  ]},
  {'title': 'Tổng hợp', 'items': [
    ('«여권» nghĩa là?', 'hộ chiếu', ['vé tàu', 'chìa khoá phòng'], '旅券.'),
    ('«아름답다» + -았어요 → ?', '«아름다웠어요»', ['«아름답았어요»', '«아름다왔어요»'], 'Bất quy tắc ㅂ.'),
    ('“Món đã ăn ở Gyeongju” là?', '«경주에서 먹은 음식»', ['«경주에서 먹는 음식»', '«경주에서 먹을 음식»'], 'Định ngữ quá khứ.'),
    ('Kính ngữ của “đã đặt phòng chưa?” là?', '«예약하셨습니까?»', ['«예약했어?»', '«예약하습니까?»'], ''),
    ('«다녀왔어요» nghĩa là?', 'đã đi (rồi) về', ['sắp đi', 'đang đi'], ''),
    ('“Mất khoảng hai tiếng” là?', '«두 시간쯤 걸렸어요»', ['«두 시쯤 걸렸어요»', '«이 시간 걸렸어요»'], 'Số giờ (thời lượng) dùng thuần Hàn + 시간.'),
  ]},
 ],
},
]
