# Chặng 2 · A2 · Đời sống (bài 11–20)
A2 = 'A2 · Đời sống'

LESSONS = [
# ------------------------------------------------------------------ 11
dict(no=11, slug='an-uong', title='Ăn uống ở warung', bg='Nasi', level=A2, goal='gọi món, dặn ít cay, tính tiền',
lead='«Warung» là quán ăn bình dân, như quán cơm vỉa hè ở Việt Nam. Tên món ăn Indonesia thường chỉ là nguyên liệu cộng cách nấu, nên học vài chục từ là đọc được cả thực đơn.',
secs=[
 dict(h='Nguyên liệu + cách nấu = tên món', b=[
  ('p', 'Giống tiếng Việt nói “gà nướng”, “cá chiên”, tiếng Indonesia đặt cách nấu **sau** nguyên liệu: «ayam goreng» là gà chiên, «ikan bakar» là cá nướng.'),
  ('words', [('nasi', 'cơm'), ('mi / mie', 'mì'), ('ayam', 'gà'), ('ikan', 'cá'), ('daging sapi', 'thịt bò'),
             ('udang', 'tôm'), ('telur', 'trứng'), ('sayur', 'rau'), ('tahu', 'đậu phụ'), ('sambal', 'tương ớt giã', 'linh hồn của bữa ăn Indonesia')]),
  ('tbl', ['Cách nấu', 'Nghĩa', 'Món'], [
   ['goreng', 'chiên, xào', '«nasi goreng» cơm chiên, «mie goreng» mì xào'],
   ['bakar', 'nướng', '«ikan bakar» cá nướng, «jagung bakar» bắp nướng'],
   ['rebus', 'luộc', '«telur rebus» trứng luộc'],
   ['kuah', 'có nước dùng', '«mie kuah» mì nước'],
   ['penyet', 'đập dập', '«ayam penyet» gà chiên đập dập ăn với sambal'],
  ]),
 ]),
 dict(h='Vị và đồ uống', b=[
  ('words', [('enak', 'ngon'), ('pedas', 'cay'), ('manis', 'ngọt'), ('asin', 'mặn'), ('asam', 'chua'), ('pahit', 'đắng'), ('gurih', 'đậm đà, béo ngậy')]),
  ('tbl', ['Đồ uống', 'Nghĩa', 'Ghi chú'], [
   ['air putih', 'nước lọc', 'nghĩa đen: nước trắng'],
   ['es teh manis', 'trà đá ngọt', 'đồ uống quốc dân, mặc định có đường'],
   ['teh tawar', 'trà không đường', '«tawar» = nhạt'],
   ['kopi susu', 'cà phê sữa', ''],
   ['jus alpukat', 'sinh tố bơ', 'hay có sô-cô-la rưới lên'],
   ['es kelapa muda', 'nước dừa non', ''],
  ]),
  ('tip', 'Ở Indonesia, trà gần như luôn được pha sẵn đường. Muốn uống không đường phải nói rõ «teh tawar» hoặc «tanpa gula» (không đường).'),
 ]),
 dict(h='Gọi món và tính tiền', b=[
  ('tbl', ['Câu', 'Nghĩa', 'Ai nói'], [
   ['Mau pesan apa?', 'Anh/chị muốn gọi gì?', 'người bán'],
   ['Saya pesan nasi goreng satu.', 'Cho tôi một cơm chiên.', 'khách'],
   ['Minta es teh manis dua.', 'Cho xin hai trà đá ngọt.', 'khách'],
   ['Jangan terlalu pedas, ya.', 'Đừng cay quá nhé.', 'khách'],
   ['Tidak pakai sambal.', 'Không cho tương ớt.', '«pakai» = dùng, có'],
   ['Makan di sini atau dibungkus?', 'Ăn ở đây hay gói mang về?', 'người bán'],
   ['Berapa semuanya?', 'Tất cả bao nhiêu?', 'khách'],
  ]),
  ('tip', 'Giống người Việt gọi “một cơm chiên”, người Indonesia hay đặt số **sau** tên món: «nasi goreng satu», «es teh dua». Đặt trước cũng đúng.'),
  ('note', '**Halal:** phần lớn người Indonesia theo đạo Hồi, nên quán bình dân thường không có thịt lợn («babi»). Ở Bali hay khu người Hoa thì có. Biển «halal» nghĩa là món ăn hợp với luật Hồi giáo.'),
 ]),
 dict(k='Hội thoại', h='Ở quán warung', b=[
  ('dlg', [
   ('Ibu warung', 'Mau pesan apa, Mbak?', 'Cô muốn gọi gì?'),
   ('Lan', 'Ada apa saja, Bu?', 'Có những món gì cô?'),
   ('Ibu warung', 'Ada nasi goreng, mie ayam, sama soto ayam.', 'Có cơm chiên, mì gà và súp gà.'),
   ('Lan', 'Saya pesan soto ayam satu. Pedas, nggak?', 'Cho cháu một súp gà. Có cay không cô?'),
   ('Ibu warung', 'Nggak pedas. Sambalnya terpisah.', 'Không cay. Tương ớt để riêng.'),
   ('Lan', 'Bagus. Minumnya teh tawar, ya.', 'Tốt quá. Đồ uống thì trà không đường nhé.'),
   ('Lan', 'Bu, berapa semuanya?', 'Cô ơi, tất cả bao nhiêu ạ?'),
   ('Ibu warung', 'Dua puluh dua ribu.', 'Hai mươi hai nghìn.'),
  ]),
 ]),
],
quiz=[
 dict(title='Tên món này là gì?', items=[
  ('«ikan bakar»', 'cá nướng', ['cá chiên', 'cá luộc'], '«bakar» = nướng.'),
  ('«mie kuah»', 'mì nước', ['mì xào', 'mì trứng'], '«kuah» = nước dùng.'),
  ('«telur rebus»', 'trứng luộc', ['trứng chiên', 'trứng nướng'], '«rebus» = luộc.'),
  ('«teh tawar»', 'trà không đường', ['trà đá ngọt', 'trà sữa'], '«tawar» = nhạt, không đường.'),
  ('«air putih»', 'nước lọc', ['sữa', 'nước dừa'], 'Nghĩa đen là “nước trắng”.'),
 ]),
 dict(title='Nói thế nào?', idw=True, items=[
  ('“Đừng cay quá nhé.”', 'Jangan terlalu pedas, ya.', ['Tidak terlalu manis, ya.', 'Jangan pakai pedas.'], '«jangan» = đừng, «terlalu» = quá.'),
  ('“Tất cả bao nhiêu?”', 'Berapa semuanya?', ['Apa semuanya?', 'Berapa orang?'], '«semua» = tất cả.'),
  ('“cà phê sữa”', 'kopi susu', ['susu kopi', 'kopi manis'], 'Thứ chính đứng trước: cà phê (có) sữa.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người bán hỏi gì?', 'Ăn ở đây hay mang về?', ['Muốn gọi gì?', 'Có cay không?'], '«dibungkus» = được gói lại.', 'Makan di sini atau dibungkus?'),
  ('Vị gì?', 'chua', ['ngọt', 'đắng'], '«asam» = chua.', 'asam'),
 ]),
]),

# ------------------------------------------------------------------ 12
dict(no=12, slug='mua-sam', title='Mua sắm và trả giá', bg='Rp', level=A2, goal='hỏi giá, mặc cả, chọn màu và cỡ',
lead='Ở chợ truyền thống Indonesia, trả giá là chuyện bình thường, giống chợ Bến Thành. Bài này cho bạn những câu cần thiết để mặc cả vui vẻ.',
secs=[
 dict(h='Đi đâu mua gì?', b=[
  ('words', [('pasar', 'chợ'), ('toko', 'cửa hàng'), ('mal', 'trung tâm thương mại'), ('minimarket', 'cửa hàng tiện lợi', 'như Indomaret, Alfamart'),
             ('baju', 'áo, quần áo'), ('celana', 'quần'), ('sepatu', 'giày'), ('sandal', 'dép'), ('tas', 'túi, cặp'), ('oleh-oleh', 'quà mang về', 'quà đặc sản sau chuyến đi')]),
 ]),
 dict(h='Màu sắc và kích cỡ', b=[
  ('p', 'Màu đứng **sau** danh từ, như tiếng Việt: «baju merah» là áo đỏ.'),
  ('words', [('merah', 'đỏ'), ('putih', 'trắng'), ('hitam', 'đen'), ('biru', 'xanh dương'), ('hijau', 'xanh lá'),
             ('kuning', 'vàng'), ('cokelat', 'nâu', 'cũng là “sô-cô-la”'), ('abu-abu', 'xám', 'nghĩa đen: tro tro'), ('ungu', 'tím'), ('merah muda', 'hồng', 'đỏ non')]),
  ('tbl', ['Câu', 'Nghĩa', ''], [
   ['Ada ukuran lain?', 'Có cỡ khác không?', '«ukuran» = cỡ'],
   ['Ada warna lain?', 'Có màu khác không?', '«warna» = màu'],
   ['Boleh saya coba?', 'Tôi thử được không?', ''],
   ['Terlalu besar.', 'To quá.', ''],
   ['Agak kecil.', 'Hơi chật.', '«agak» = hơi'],
   ['Pas!', 'Vừa khít!', ''],
  ]),
 ]),
 dict(h='Mặc cả', b=[
  ('tbl', ['Câu', 'Nghĩa', 'Ghi chú'], [
   ['Ini berapa?', 'Cái này bao nhiêu?', ''],
   ['Mahal banget!', 'Đắt quá!', '«banget» = quá, khẩu ngữ'],
   ['Boleh kurang?', 'Bớt được không?', 'câu mặc cả cơ bản nhất'],
   ['Kalau lima puluh ribu, boleh?', 'Năm mươi nghìn được không?', '«kalau» = nếu'],
   ['Harga pas.', 'Giá cố định, không bớt.', 'người bán nói'],
   ['Ya sudah, saya ambil.', 'Thôi được, tôi lấy.', ''],
   ['Nggak jadi, terima kasih.', 'Thôi, không mua nữa, cảm ơn.', '«jadi» = thành'],
  ]),
  ('tip', 'Cách mặc cả ở Indonesia rất giống Việt Nam: trả khoảng một nửa, rồi gặp nhau ở giữa. Mỉm cười và nói «Boleh kurang, Bu?» luôn hiệu quả hơn là chê đắt.'),
  ('h3', 'Thanh toán'),
  ('lines', [('Bisa bayar pakai kartu?', 'Trả bằng thẻ được không?'), ('Bisa pakai QRIS?', 'Quét mã QR được không?'), ('Ada uang kecil?', 'Có tiền lẻ không?'), ('Ini kembaliannya.', 'Đây là tiền thối lại.')]),
 ]),
 dict(k='Hội thoại', h='Mua áo batik ở chợ', b=[
  ('dlg', [
   ('Lan', 'Permisi, Pak. Batik ini berapa?', 'Xin hỏi, áo batik này bao nhiêu ạ?'),
   ('Penjual', 'Itu seratus lima puluh ribu, Mbak.', 'Cái đó một trăm năm mươi nghìn.'),
   ('Lan', 'Wah, mahal banget. Boleh kurang?', 'Ôi, đắt quá. Bớt được không ạ?'),
   ('Penjual', 'Seratus tiga puluh, deh.', 'Thôi một trăm ba mươi.'),
   ('Lan', 'Kalau delapan puluh ribu, boleh?', 'Tám mươi nghìn được không ạ?'),
   ('Penjual', 'Aduh, belum bisa. Seratus ribu, ya?', 'Ôi, chưa được. Một trăm nghìn nhé?'),
   ('Lan', 'Ada warna biru? Kalau ada, saya ambil.', 'Có màu xanh không? Nếu có thì cháu lấy.'),
   ('Penjual', 'Ada. Ini, Mbak. Terima kasih!', 'Có. Đây ạ. Cảm ơn nhé!'),
  ]),
 ]),
],
quiz=[
 dict(title='Màu gì?', items=[
  ('«baju hitam»', 'áo đen', ['áo trắng', 'áo xanh'], '«hitam» = đen.'),
  ('«tas hijau»', 'túi xanh lá', ['túi vàng', 'túi xanh dương'], '«hijau» = xanh lá.'),
  ('«abu-abu»', 'xám', ['nâu', 'tím'], 'Nghĩa đen là “tro tro”.'),
  ('«merah muda»', 'hồng', ['đỏ đậm', 'cam'], '“Đỏ non” chính là màu hồng.'),
 ]),
 dict(title='Câu nào hợp?', idw=True, items=[
  ('Bạn muốn xin bớt giá:', 'Boleh kurang?', ['Boleh coba?', 'Harga pas.'], '«kurang» = bớt, thiếu.'),
  ('Áo hơi chật:', 'Agak kecil.', ['Terlalu besar.', 'Pas!'], '«agak» = hơi, «kecil» = nhỏ.'),
  ('Bạn muốn thử áo:', 'Boleh saya coba?', ['Ada uang kecil?', 'Saya ambil.'], '«coba» = thử.'),
  ('Bạn quyết định không mua:', 'Nggak jadi, terima kasih.', ['Ya sudah, saya ambil.', 'Mahal banget!'], '«nggak jadi» = thôi không nữa.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người bán nói gì?', 'Giá cố định.', ['Bớt được.', 'Hết hàng rồi.'], '«Harga pas» = giá cố định.', 'Maaf, harga pas.'),
  ('Người bán hỏi gì?', 'Có tiền lẻ không?', ['Trả bằng thẻ à?', 'Muốn cỡ nào?'], '«uang kecil» = tiền lẻ.', 'Ada uang kecil?'),
 ]),
]),

# ------------------------------------------------------------------ 13
dict(no=13, slug='hoi-duong', title='Hỏi đường và đi lại', bg='Ojek', level=A2, goal='hỏi đường, đi xe ôm, bắt tàu',
lead='Từ «ojek» (xe ôm) tới «kereta» (tàu hoả), bài này dạy bạn cách hỏi đường, nghe chỉ đường và nói với tài xế “cho tôi xuống đây”.',
secs=[
 dict(h='Phương hướng', b=[
  ('words', [('kiri', 'trái'), ('kanan', 'phải'), ('lurus', 'thẳng'), ('belok', 'rẽ'), ('depan', 'phía trước'), ('belakang', 'phía sau'),
             ('dekat', 'gần'), ('jauh', 'xa'), ('perempatan', 'ngã tư'), ('lampu merah', 'đèn đỏ', 'cũng chỉ ngã tư có đèn'), ('jembatan', 'cây cầu'), ('seberang', 'phía bên kia đường')]),
  ('tbl', ['Câu', 'Nghĩa', ''], [
   ['Permisi, stasiun di mana?', 'Xin lỗi, nhà ga ở đâu ạ?', ''],
   ['Jalan lurus saja.', 'Cứ đi thẳng.', '«saja» = thôi, cứ'],
   ['Belok kiri di lampu merah.', 'Rẽ trái ở chỗ đèn đỏ.', ''],
   ['Di sebelah kanan.', 'Ở bên tay phải.', ''],
   ['Jauh dari sini?', 'Có xa đây không?', ''],
   ['Kira-kira lima menit jalan kaki.', 'Khoảng năm phút đi bộ.', '«jalan kaki» = đi bộ'],
  ]),
 ]),
 dict(h='Phương tiện: naik và turun', b=[
  ('p', '«naik» nghĩa là “lên”, dùng cho mọi phương tiện: «naik bus», «naik pesawat». «turun» là “xuống”. Rất giống cách ta nói “lên xe”, “xuống xe”.'),
  ('tbl', ['Từ', 'Nghĩa', 'Ghi chú'], [
   ['naik ojek', 'đi xe ôm', 'thường gọi qua ứng dụng Gojek, Grab'],
   ['naik taksi', 'đi taxi', ''],
   ['naik bus', 'đi xe buýt', 'ở Jakarta có TransJakarta'],
   ['naik kereta', 'đi tàu hoả', '«KRL» là tàu điện ngoại ô'],
   ['naik angkot', 'đi xe khách nhỏ', 'xe van chở khách theo tuyến'],
   ['naik pesawat', 'đi máy bay', ''],
   ['naik kapal', 'đi tàu thuỷ', ''],
  ]),
  ('lines', [('Berhenti di sini, Pak.', 'Dừng ở đây, anh ơi.'), ('Saya turun di depan.', 'Tôi xuống ở phía trước.'), ('Ke Bandara Soekarno-Hatta berapa?', 'Đi sân bay Soekarno-Hatta bao nhiêu tiền?'), ('Tolong pelan-pelan.', 'Làm ơn đi chậm thôi.')]),
  ('tip', 'Trên xe «angkot», khách hô «Kiri, Pak!» (bên trái, anh ơi!) để xin xuống, vì xe sẽ tấp vào lề trái. Indonesia đi bên **trái** đường.'),
 ]),
 dict(k='Hội thoại', h='Hỏi đường tới nhà ga', b=[
  ('dlg', [
   ('Lan', 'Permisi, Bu. Stasiun Gambir jauh dari sini?', 'Xin lỗi cô, ga Gambir có xa đây không ạ?'),
   ('Ibu', 'Tidak terlalu jauh. Kira-kira satu kilometer.', 'Không xa lắm. Khoảng một cây số.'),
   ('Lan', 'Saya jalan ke arah mana?', 'Cháu đi hướng nào ạ?'),
   ('Ibu', 'Jalan lurus, lalu belok kanan di perempatan.', 'Đi thẳng, rồi rẽ phải ở ngã tư.'),
   ('Ibu', 'Stasiunnya di seberang masjid besar.', 'Nhà ga ở đối diện nhà thờ Hồi giáo lớn.'),
   ('Lan', 'Kalau naik ojek, berapa?', 'Nếu đi xe ôm thì bao nhiêu ạ?'),
   ('Ibu', 'Mungkin sepuluh ribu. Pakai aplikasi saja.', 'Chắc mười nghìn. Cứ dùng ứng dụng.'),
   ('Lan', 'Baik. Terima kasih banyak, Bu!', 'Dạ. Cảm ơn cô nhiều!'),
  ]),
 ]),
],
quiz=[
 dict(title='Chọn nghĩa', items=[
  ('«belok kiri»', 'rẽ trái', ['rẽ phải', 'đi thẳng'], '«kiri» = trái.'),
  ('«di seberang»', 'ở bên kia đường', ['ở bên cạnh', 'ở phía sau'], '«seberang» = phía đối diện.'),
  ('«jalan kaki»', 'đi bộ', ['đường chân', 'chạy'], 'Nghĩa đen: đi bằng chân.'),
  ('«perempatan»', 'ngã tư', ['cây cầu', 'đèn đỏ'], '«empat» = bốn.'),
 ]),
 dict(title='Nói với tài xế', idw=True, items=[
  ('“Dừng ở đây.”', 'Berhenti di sini.', ['Turun di sana.', 'Naik di sini.'], '«berhenti» = dừng.'),
  ('“Tôi đi máy bay.”', 'Saya naik pesawat.', ['Saya turun pesawat.', 'Saya jalan pesawat.'], 'Dùng «naik» cho mọi phương tiện.'),
  ('“Làm ơn đi chậm thôi.”', 'Tolong pelan-pelan.', ['Tolong cepat-cepat.', 'Tolong lurus saja.'], '«pelan-pelan» = chậm rãi.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Chỉ đường thế nào?', 'đi thẳng rồi rẽ phải', ['rẽ trái rồi đi thẳng', 'quay lại'], '«lurus, lalu belok kanan».', 'Jalan lurus, lalu belok kanan.'),
  ('Bao xa?', 'khoảng 10 phút', ['khoảng 1 cây số', 'rất xa'], '«sepuluh menit».', 'Kira-kira sepuluh menit.'),
 ]),
]),

# ------------------------------------------------------------------ 14
dict(no=14, slug='nha-cua-va-gioi-tu', title='Nhà cửa và giới từ di, ke, dari', bg='Di', level=A2, goal='tả vị trí đồ vật trong nhà',
lead='Ba chữ nhỏ «di», «ke», «dari» (ở, đến, từ) ghép với từ chỉ vị trí là tả được mọi chỗ trong nhà. Bài này cũng chỉ ra một lỗi chính tả mà chính người Indonesia hay mắc.',
secs=[
 dict(h='di, ke, dari', b=[
  ('tbl', ['Giới từ', 'Nghĩa', 'Ví dụ'], [
   ['di', 'ở, tại', '«Saya di rumah.» Tôi ở nhà.'],
   ['ke', 'đến, tới', '«Saya ke kantor.» Tôi đến văn phòng.'],
   ['dari', 'từ', '«Saya dari pasar.» Tôi từ chợ về.'],
  ]),
  ('tip', 'Giống “Tôi lên Hà Nội” không cần động từ “đi”, câu «Saya ke kantor» cũng không cần động từ. «ke» đã mang nghĩa “đi tới”.'),
 ]),
 dict(h='Từ chỉ vị trí', b=[
  ('p', 'Ghép «di» với từ chỉ vị trí, rồi thêm danh từ phía sau:'),
  ('tbl', ['Cụm từ', 'Nghĩa', 'Ví dụ'], [
   ['di atas', 'ở trên', '«di atas meja» trên bàn'],
   ['di bawah', 'ở dưới', '«di bawah kursi» dưới ghế'],
   ['di dalam', 'ở trong', '«di dalam lemari» trong tủ'],
   ['di luar', 'ở ngoài', '«di luar rumah» ngoài nhà'],
   ['di depan', 'ở trước', '«di depan pintu» trước cửa'],
   ['di belakang', 'ở sau', '«di belakang rumah» sau nhà'],
   ['di samping / di sebelah', 'ở bên cạnh', '«di sebelah jendela» cạnh cửa sổ'],
   ['di antara', 'ở giữa', '«di antara dua kursi» giữa hai cái ghế'],
  ]),
 ]),
 dict(h='Các phòng và đồ đạc', b=[
  ('words', [('kamar tidur', 'phòng ngủ'), ('kamar mandi', 'phòng tắm', 'cũng là nhà vệ sinh'), ('dapur', 'bếp'), ('ruang tamu', 'phòng khách', 'nghĩa đen: phòng khách khứa'),
             ('meja', 'cái bàn'), ('kursi', 'cái ghế'), ('tempat tidur', 'cái giường', 'nghĩa đen: chỗ ngủ'), ('lemari', 'tủ'),
             ('pintu', 'cửa'), ('jendela', 'cửa sổ'), ('lantai', 'sàn nhà; tầng'), ('kunci', 'chìa khoá')]),
  ('lines', [('Kunci saya di mana?', 'Chìa khoá của tôi đâu rồi?'), ('Ada di atas meja, di samping tas.', 'Ở trên bàn, bên cạnh cái túi.'), ('Kamar mandi di lantai dua.', 'Nhà vệ sinh ở tầng hai.')]),
 ]),
 dict(h='Chính tả: “di rumah” tách, “dimakan” liền', b=[
  ('p', 'Chữ «di» có hai vai trò, và cách viết khác nhau:'),
  ('list', [
   '**Giới từ** “ở” thì **viết tách**: «di rumah», «di Jakarta», «di atas».',
   '**Tiền tố bị động** (sẽ học ở Bài 26) thì **viết liền** với động từ: «dimakan» (bị ăn), «dibuka» (được mở).',
  ]),
  ('tip', 'Mẹo kiểm tra: sau «di» là **nơi chốn** (nhà, Jakarta, trên, dưới) thì viết tách. Sau «di» là **động từ** (ăn, mở, mua) thì viết liền.'),
 ]),
],
quiz=[
 dict(title='Chọn di, ke hay dari', idw=True, items=[
  ('Saya tinggal ___ Jakarta. (Tôi sống ở Jakarta)', 'di', ['ke', 'dari'], '«di» = ở.'),
  ('Besok kami ___ Bali. (Mai chúng tôi đi Bali)', 'ke', ['di', 'dari'], '«ke» = đến.'),
  ('Dia baru pulang ___ kantor. (Anh ấy vừa từ văn phòng về)', 'dari', ['di', 'ke'], '«dari» = từ.'),
 ]),
 dict(title='Ở đâu?', items=[
  ('«di bawah meja»', 'dưới bàn', ['trên bàn', 'cạnh bàn'], '«bawah» = dưới.'),
  ('«di dalam lemari»', 'trong tủ', ['ngoài tủ', 'sau tủ'], '«dalam» = trong.'),
  ('«di antara»', 'ở giữa', ['ở cạnh', 'ở trước'], '«antara» = giữa.'),
  ('«tempat tidur»', 'cái giường', ['phòng ngủ', 'gối'], 'Nghĩa đen: chỗ ngủ.'),
 ]),
 dict(title='Viết đúng chính tả', idw=True, items=[
  ('“ở trường”', 'di sekolah', ['disekolah', 'ke sekolah'], 'Giới từ viết tách.'),
  ('“được mở”', 'dibuka', ['di buka', 'di-buka'], 'Tiền tố bị động viết liền, không cách, không gạch nối.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Chìa khoá ở đâu?', 'trên bàn', ['dưới ghế', 'trong túi'], '«di atas meja».', 'Kuncinya di atas meja.'),
 ]),
]),

# ------------------------------------------------------------------ 15
dict(no=15, slug='co-the-va-suc-khoe', title='Cơ thể và sức khoẻ', bg='Sakit', level=A2, goal='nói chỗ đau, mua thuốc, đi khám',
lead='Người Indonesia cũng “cảm gió” («masuk angin») và cũng “cạo gió” («kerokan») như người Việt. Bài này giúp bạn nói chuyện ở hiệu thuốc và phòng khám.',
secs=[
 dict(h='Các bộ phận cơ thể', b=[
  ('words', [('kepala', 'đầu'), ('rambut', 'tóc'), ('mata', 'mắt'), ('telinga', 'tai'), ('hidung', 'mũi'), ('mulut', 'miệng'),
             ('gigi', 'răng'), ('leher', 'cổ'), ('tangan', 'tay'), ('kaki', 'chân'), ('perut', 'bụng'), ('punggung', 'lưng'), ('dada', 'ngực'), ('badan', 'cơ thể, người')]),
 ]),
 dict(h='“sakit” + bộ phận = đau ở đó', b=[
  ('p', '«sakit» vừa là “ốm”, vừa là “đau”. Ghép với bộ phận cơ thể: «sakit kepala» (đau đầu), «sakit perut» (đau bụng), «sakit gigi» (đau răng).'),
  ('tbl', ['Triệu chứng', 'Nghĩa', 'Ghi chú'], [
   ['demam', 'sốt', ''],
   ['batuk', 'ho', ''],
   ['pilek', 'sổ mũi', ''],
   ['pusing', 'chóng mặt, nhức đầu', 'cũng dùng nghĩa bóng: “rối cả đầu”'],
   ['mual', 'buồn nôn', ''],
   ['masuk angin', 'cảm gió', 'nghĩa đen: gió vào người'],
   ['diare', 'tiêu chảy', ''],
   ['alergi', 'dị ứng', ''],
  ]),
  ('lines', [('Saya kurang enak badan.', 'Tôi thấy trong người không khoẻ.'), ('Kepala saya sakit sejak kemarin.', 'Tôi đau đầu từ hôm qua.'), ('Saya alergi udang.', 'Tôi dị ứng tôm.')]),
  ('tip', 'Giống người Việt, người Indonesia tin vào “cảm gió” và chữa bằng cách cạo gió với đồng xu, gọi là «kerokan». Nói «Saya masuk angin» là ai cũng hiểu ngay.'),
 ]),
 dict(h='Ở hiệu thuốc và phòng khám', b=[
  ('words', [('apotek', 'hiệu thuốc'), ('rumah sakit', 'bệnh viện', 'nghĩa đen: nhà (của người) ốm'), ('klinik', 'phòng khám'), ('dokter', 'bác sĩ'), ('obat', 'thuốc'), ('resep', 'đơn thuốc')]),
  ('tbl', ['Câu', 'Nghĩa', ''], [
   ['Ada obat sakit kepala?', 'Có thuốc đau đầu không?', ''],
   ['Diminum tiga kali sehari.', 'Uống ba lần một ngày.', '«sehari» = một ngày'],
   ['Sesudah makan.', 'Sau khi ăn.', '«sebelum makan» = trước khi ăn'],
   ['Apa keluhannya?', 'Anh/chị thấy khó chịu ở đâu?', 'bác sĩ hỏi'],
   ['Sudah berapa hari?', 'Bị mấy ngày rồi?', ''],
   ['Istirahat yang cukup, ya.', 'Nghỉ ngơi cho đủ nhé.', ''],
  ]),
 ]),
 dict(k='Hội thoại', h='Ở phòng khám', b=[
  ('dlg', [
   ('Dokter', 'Selamat siang. Apa keluhannya?', 'Chào chị. Chị thấy khó chịu ở đâu?'),
   ('Lan', 'Saya demam dan batuk, Dok.', 'Tôi bị sốt và ho, thưa bác sĩ.'),
   ('Dokter', 'Sudah berapa hari?', 'Bị mấy ngày rồi?'),
   ('Lan', 'Sudah dua hari. Kepala saya juga pusing.', 'Hai ngày rồi. Đầu tôi cũng choáng.'),
   ('Dokter', 'Ada alergi obat?', 'Chị có dị ứng thuốc không?'),
   ('Lan', 'Tidak ada.', 'Không có.'),
   ('Dokter', 'Ini resepnya. Diminum tiga kali sehari sesudah makan.', 'Đây là đơn thuốc. Uống ba lần một ngày sau khi ăn.'),
   ('Dokter', 'Banyak minum air putih dan istirahat, ya.', 'Uống nhiều nước và nghỉ ngơi nhé.'),
  ]),
  ('tip', '«Dok» là cách gọi tắt của «Dokter», giống ta gọi “bác sĩ ơi”.'),
 ]),
],
quiz=[
 dict(title='Bộ phận nào?', items=[
  ('«telinga»', 'tai', ['mũi', 'cổ'], '«telinga» = tai.'),
  ('«perut»', 'bụng', ['lưng', 'ngực'], '«perut» = bụng.'),
  ('«punggung»', 'lưng', ['vai', 'bụng'], '«punggung» = lưng.'),
  ('«hidung»', 'mũi', ['miệng', 'mắt'], '«hidung» = mũi.'),
 ]),
 dict(title='Triệu chứng', items=[
  ('«masuk angin»', 'cảm gió', ['đi hóng gió', 'gió vào nhà'], 'Nghĩa đen: gió vào người.'),
  ('«batuk»', 'ho', ['sốt', 'buồn nôn'], '«batuk» = ho.'),
  ('«rumah sakit»', 'bệnh viện', ['nhà có người ốm', 'hiệu thuốc'], 'Nghĩa đen: nhà của người ốm.'),
  ('«sesudah makan»', 'sau khi ăn', ['trước khi ăn', 'trong khi ăn'], '«sesudah» = sau khi.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này bị gì?', 'đau răng', ['đau đầu', 'đau bụng'], '«sakit gigi».', 'Saya sakit gigi.'),
  ('Uống thuốc thế nào?', 'hai lần một ngày', ['ba lần một ngày', 'một lần một ngày'], '«dua kali sehari».', 'Diminum dua kali sehari.'),
 ]),
]),

# ------------------------------------------------------------------ 16
dict(no=16, slug='thoi-tiet', title='Thời tiết và thiên nhiên', bg='Hujan', level=A2, goal='nói về thời tiết, mùa, cảnh vật',
lead='Indonesia nằm trên đường xích đạo, chỉ có hai mùa: mùa mưa và mùa khô, giống miền Nam Việt Nam. Đây cũng là đất nước của mười bảy nghìn hòn đảo và hơn một trăm núi lửa.',
secs=[
 dict(h='Thời tiết', b=[
  ('words', [('cuaca', 'thời tiết'), ('panas', 'nóng'), ('dingin', 'lạnh'), ('sejuk', 'mát mẻ'), ('lembap', 'ẩm'),
             ('hujan', 'mưa'), ('cerah', 'nắng ráo, quang đãng'), ('mendung', 'âm u'), ('berawan', 'nhiều mây'), ('angin', 'gió'), ('petir', 'sấm sét'), ('banjir', 'lũ lụt, ngập')]),
  ('lines', [('Bagaimana cuacanya hari ini?', 'Hôm nay thời tiết thế nào?'), ('Panas sekali!', 'Nóng quá!'), ('Sepertinya mau hujan.', 'Hình như sắp mưa.'),
             ('Jangan lupa bawa payung.', 'Đừng quên mang ô.'), ('Jakarta sering banjir.', 'Jakarta hay bị ngập.')]),
 ]),
 dict(h='Hai mùa', b=[
  ('tbl', ['Từ', 'Nghĩa', 'Thời gian (đại khái)'], [
   ['musim hujan', 'mùa mưa', 'tháng 11 đến tháng 3'],
   ['musim kemarau', 'mùa khô', 'tháng 4 đến tháng 10'],
  ]),
  ('p', '«musim» là “mùa”. Người Indonesia biết bốn mùa qua sách vở: «musim semi» (xuân), «musim panas» (hè), «musim gugur» (thu, nghĩa đen: mùa rụng), «musim dingin» (đông).'),
 ]),
 dict(h='Thiên nhiên', b=[
  ('words', [('gunung', 'núi'), ('gunung berapi', 'núi lửa', 'nghĩa đen: núi có lửa'), ('laut', 'biển'), ('pantai', 'bãi biển'), ('pulau', 'đảo'), ('sungai', 'sông'),
             ('danau', 'hồ'), ('hutan', 'rừng'), ('sawah', 'ruộng lúa'), ('langit', 'bầu trời'), ('matahari', 'mặt trời', 'nghĩa đen: mắt của ngày'), ('bintang', 'ngôi sao')]),
  ('tip', '«matahari» = «mata» (mắt) + «hari» (ngày): mặt trời là “con mắt của ban ngày”. Tiếng Việt cũng gọi là “mặt trời”, cũng là một bộ phận trên gương mặt!'),
  ('note', 'Từ «hutan» (rừng) ta có «orang hutan», tức con đười ươi: “người rừng”. Tên tiếng Anh “orangutan” mượn từ đây.'),
 ]),
 dict(k='Bài đọc', h='Cuaca di Bandung', b=[
  ('read', 'Bandung adalah kota di pegunungan, jadi cuacanya lebih sejuk daripada Jakarta. Pada musim kemarau, pagi hari biasanya cerah dan dingin. Siang hari tidak terlalu panas. Pada musim hujan, hampir setiap sore turun hujan deras. Orang Bandung selalu bawa payung atau jas hujan. Di sekitar kota ada banyak gunung, sawah, dan kebun teh yang hijau.',
   'Bandung là thành phố trên vùng núi, nên thời tiết mát hơn Jakarta. Vào mùa khô, buổi sáng thường quang đãng và lạnh. Buổi trưa không quá nóng. Vào mùa mưa, hầu như chiều nào cũng mưa to. Người Bandung lúc nào cũng mang ô hoặc áo mưa. Quanh thành phố có nhiều núi, ruộng lúa và đồi chè xanh mướt.'),
 ]),
],
quiz=[
 dict(title='Chọn nghĩa', items=[
  ('«sejuk»', 'mát mẻ', ['nóng', 'ẩm'], '«sejuk» = mát.'),
  ('«mendung»', 'âm u', ['nắng ráo', 'có gió'], '«mendung» = âm u, trời sắp mưa.'),
  ('«musim kemarau»', 'mùa khô', ['mùa mưa', 'mùa đông'], '«kemarau» = khô hạn.'),
  ('«gunung berapi»', 'núi lửa', ['núi cao', 'cháy rừng'], 'Núi có lửa.'),
  ('«sawah»', 'ruộng lúa', ['vườn', 'rừng'], '«sawah» = ruộng lúa nước.'),
 ]),
 dict(title='Theo bài đọc', items=[
  ('Vì sao Bandung mát hơn Jakarta?', 'vì nằm trên vùng núi', ['vì gần biển', 'vì hay mưa'], '«kota di pegunungan».'),
  ('Mùa mưa ở Bandung thế nào?', 'chiều nào cũng mưa to', ['sáng nào cũng mưa', 'hiếm khi mưa'], '«hampir setiap sore turun hujan deras».'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này nói gì?', 'Hình như sắp mưa.', ['Hôm nay nắng đẹp.', 'Trời lạnh quá.'], '«Sepertinya mau hujan».', 'Sepertinya mau hujan.'),
  ('Người này dặn gì?', 'Đừng quên mang ô.', ['Đừng ra ngoài.', 'Nhớ mặc áo ấm.'], '«payung» = ô.', 'Jangan lupa bawa payung.'),
 ]),
]),

# ------------------------------------------------------------------ 17
dict(no=17, slug='tinh-tu-va-so-sanh', title='Tính từ và so sánh', bg='Lebih', level=A2, goal='nói hơn, kém, bằng, nhất',
lead='So sánh trong tiếng Indonesia đi theo đúng logic tiếng Việt: “to hơn” là «lebih besar», “to nhất” là «paling besar». Chỉ có trật tự hơi khác: «lebih» đứng trước tính từ.',
secs=[
 dict(h='Các cặp tính từ trái nghĩa', b=[
  ('tbl', ['Tính từ', 'Nghĩa', 'Trái nghĩa'], [
   ['besar', 'to', '«kecil» nhỏ'], ['panjang', 'dài', '«pendek» ngắn, thấp (người)'], ['tinggi', 'cao', '«rendah» thấp (vật)'],
   ['baru', 'mới', '«lama» cũ, lâu; «tua» già'], ['mahal', 'đắt', '«murah» rẻ'], ['cepat', 'nhanh', '«lambat» chậm'],
   ['mudah', 'dễ', '«sulit / susah» khó'], ['bersih', 'sạch', '«kotor» bẩn'], ['ramai', 'đông vui, náo nhiệt', '«sepi» vắng vẻ'],
   ['cantik', 'đẹp (người)', '«jelek» xấu'], ['indah', 'đẹp (cảnh)', ''], ['pintar', 'giỏi, thông minh', '«bodoh» ngốc'],
  ]),
 ]),
 dict(h='Mức độ: rất, quá, hơi', b=[
  ('tbl', ['Cách nói', 'Nghĩa', 'Ví dụ'], [
   ['sangat + tính từ', 'rất', '«sangat mahal» rất đắt'],
   ['tính từ + sekali', 'lắm, quá', '«mahal sekali» đắt quá'],
   ['tính từ + banget', 'quá (khẩu ngữ)', '«mahal banget»'],
   ['terlalu + tính từ', 'quá (mức)', '«terlalu mahal» đắt quá mức'],
   ['agak + tính từ', 'hơi', '«agak mahal» hơi đắt'],
   ['cukup + tính từ', 'khá', '«cukup mahal» khá đắt'],
   ['kurang + tính từ', 'không… lắm', '«kurang mahal» không đắt lắm'],
  ]),
  ('tip', '«sekali» và «banget» đứng **sau** tính từ, giống “đắt quá” của tiếng Việt. Còn «sangat» đứng **trước**, giống “rất đắt”.'),
 ]),
 dict(h='Hơn, kém, bằng, nhất', b=[
  ('tbl', ['Mẫu câu', 'Nghĩa', 'Ví dụ'], [
   ['A lebih + tính từ + daripada B', 'A … hơn B', '«Jakarta lebih besar daripada Bandung.»'],
   ['A kurang + tính từ + daripada B', 'A kém … hơn B', '«Bus kurang cepat daripada kereta.»'],
   ['A sama + tính từ + dengan B', 'A … bằng B', '«Dia sama tinggi dengan saya.»'],
   ['A se + tính từ + B', 'A … bằng B (gọn)', '«Dia setinggi saya.»'],
   ['paling + tính từ', '… nhất', '«Ini yang paling enak.»'],
   ['ter + tính từ', '… nhất (văn viết)', '«gunung tertinggi» ngọn núi cao nhất'],
  ]),
  ('lines', [('Kopi Vietnam lebih kuat daripada kopi Indonesia?', 'Cà phê Việt Nam đậm hơn cà phê Indonesia à?'), ('Bali paling ramai pada bulan Agustus.', 'Bali đông nhất vào tháng Tám.'), ('Kamar ini sebesar kamar saya.', 'Phòng này to bằng phòng tôi.')]),
  ('note', 'Khi nói, người ta hay bỏ «daripada» hoặc thay bằng «dari»: «Jakarta lebih besar dari Bandung».'),
 ]),
],
quiz=[
 dict(title='Dịch sang tiếng Indonesia', idw=True, items=[
  ('“đắt hơn”', 'lebih mahal', ['mahal lebih', 'paling mahal'], '«lebih» đứng trước tính từ.'),
  ('“rẻ nhất”', 'paling murah', ['murah paling', 'lebih murah'], '«paling» = nhất.'),
  ('“hơi khó”', 'agak sulit', ['sulit agak', 'terlalu sulit'], '«agak» = hơi.'),
  ('“cao bằng tôi”', 'setinggi saya', ['tinggi se saya', 'lebih tinggi saya'], '«se-» + tính từ = bằng.'),
  ('“ngon quá” (khẩu ngữ)', 'enak banget', ['banget enak', 'sangat banget'], '«banget» đứng sau tính từ.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«kurang bersih»', 'không sạch lắm', ['bẩn quá', 'sạch hơn'], '«kurang» + tính từ = không … lắm.'),
  ('«terlalu panas»', 'nóng quá mức', ['hơi nóng', 'nóng nhất'], '«terlalu» = quá mức.'),
  ('«tertinggi»', 'cao nhất', ['cao hơn', 'rất cao'], '«ter-» + tính từ = nhất.'),
  ('Trái nghĩa của «ramai»:', 'sepi', ['kotor', 'pendek'], '«ramai» đông vui, «sepi» vắng vẻ.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Câu này so sánh gì?', 'tàu hoả nhanh hơn xe buýt', ['xe buýt nhanh hơn tàu hoả', 'hai cái nhanh bằng nhau'], '«Kereta lebih cepat daripada bus».', 'Kereta lebih cepat daripada bus.'),
 ]),
]),

# ------------------------------------------------------------------ 18
dict(no=18, slug='lap-tu', title='Lặp từ: anak-anak, jalan-jalan', bg='2', level=A2, goal='hiểu năm nghĩa của từ lặp',
lead='Tiếng Việt có từ láy, tiếng Indonesia có từ lặp. Lặp một từ có thể biến nó thành số nhiều, làm nghĩa nhẹ đi, hoặc tạo ra một từ hoàn toàn mới.',
secs=[
 dict(h='1. Số nhiều', b=[
  ('p', 'Danh từ không đổi hình theo số. Muốn nhấn mạnh “nhiều”, ta lặp nó:'),
  ('tbl', ['Từ lặp', 'Nghĩa', ''], [['anak-anak', 'những đứa trẻ', ''], ['buku-buku', 'những quyển sách', ''], ['rumah-rumah', 'những ngôi nhà', '']]),
  ('note', '**Không** lặp khi đã có số đếm hoặc từ chỉ lượng: «dua anak», «banyak buku», không phải «dua anak-anak».'),
  ('tip', 'Trong tin nhắn và ghi chú, người Indonesia viết tắt từ lặp bằng số 2: «anak2», «jalan2». Cách viết này không dùng trong văn bản chính thức.'),
 ]),
 dict(h='2. Làm cho thong thả, nhẹ nhàng', b=[
  ('p', 'Lặp động từ cho ra nghĩa “làm cho vui”, “làm loanh quanh”, không có mục đích cụ thể, giống “đi đi lại lại”, “xem xem” của tiếng Việt:'),
  ('words', [('jalan-jalan', 'đi dạo, đi chơi', '«jalan» = đi'), ('lihat-lihat', 'xem qua, ngắm nghía', 'câu quen thuộc ở cửa hàng: «Lihat-lihat saja»'),
             ('duduk-duduk', 'ngồi chơi'), ('baca-baca', 'đọc lướt'), ('makan-makan', 'ăn uống, liên hoan')]),
  ('lines', [('Mau ke mana? Jalan-jalan saja.', 'Đi đâu đấy? Đi chơi thôi.'), ('Lihat-lihat dulu, ya, Bu.', 'Cháu xem qua trước đã nhé cô.')]),
 ]),
 dict(h='3. Biến tính từ thành trạng từ', b=[
  ('words', [('pelan-pelan', 'chầm chậm'), ('cepat-cepat', 'nhanh nhanh, vội vàng'), ('baik-baik', 'cẩn thận, tử tế', '«Baik-baik, ya!» Bảo trọng nhé!'), ('diam-diam', 'lặng lẽ, lén lút')]),
 ]),
 dict(h='4. Đa dạng, đủ loại', b=[
  ('p', 'Một số từ lặp có biến âm, mang nghĩa “đủ thứ”, giống từ láy “cây cối”, “nhà cửa”:'),
  ('words', [('sayur-mayur', 'rau cỏ các loại'), ('warna-warni', 'đủ màu sắc, sặc sỡ'), ('bolak-balik', 'đi đi lại lại, lật qua lật lại'), ('lauk-pauk', 'thức ăn kèm cơm')]),
 ]),
 dict(h='5. Từ lặp là một từ mới', b=[
  ('p', 'Có những từ chỉ tồn tại ở dạng lặp, hoặc mang nghĩa khác hẳn từ gốc:'),
  ('tbl', ['Từ lặp', 'Nghĩa', 'Từ gốc'], [
   ['kupu-kupu', 'con bướm', 'không dùng «kupu» một mình'],
   ['kura-kura', 'con rùa', ''],
   ['laba-laba', 'con nhện', '«laba» = lời lãi, không liên quan'],
   ['mata-mata', 'gián điệp', '«mata» = mắt: người có nhiều “con mắt”'],
   ['langit-langit', 'trần nhà', '«langit» = bầu trời: bầu trời trong nhà'],
   ['hati-hati', 'cẩn thận', '«hati» = lá gan, tấm lòng'],
  ]),
  ('lines', [('Hati-hati di jalan!', 'Đi đường cẩn thận nhé!')]),
 ]),
],
quiz=[
 dict(title='Chọn nghĩa', items=[
  ('«jalan-jalan»', 'đi dạo, đi chơi', ['những con đường', 'đi rất nhanh'], 'Lặp động từ: làm cho vui.'),
  ('«anak-anak»', 'những đứa trẻ', ['đứa trẻ nhỏ', 'cháu chắt'], 'Lặp danh từ: số nhiều.'),
  ('«mata-mata»', 'gián điệp', ['nhiều con mắt', 'kính mắt'], 'Từ lặp mang nghĩa mới.'),
  ('«warna-warni»', 'sặc sỡ, đủ màu', ['màu nhạt', 'một màu'], 'Lặp có biến âm: đủ loại.'),
  ('«hati-hati»', 'cẩn thận', ['tấm lòng', 'buồn bã'], '«Hati-hati!» = Cẩn thận!'),
 ]),
 dict(title='Câu nào đúng?', idw=True, items=[
  ('“ba đứa trẻ”', 'tiga anak', ['tiga anak-anak', 'anak-anak tiga'], 'Có số đếm thì không lặp.'),
  ('“nhiều quyển sách”', 'banyak buku', ['banyak buku-buku', 'buku banyak-banyak'], 'Có «banyak» thì không lặp.'),
  ('“Lái chầm chậm thôi.”', 'Pelan-pelan saja.', ['Pelan saja-saja.', 'Cepat-cepat saja.'], '«pelan-pelan» = chầm chậm.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Con gì?', 'con bướm', ['con nhện', 'con rùa'], '«kupu-kupu».', 'kupu-kupu'),
  ('Người này nói gì?', 'Tôi chỉ xem qua thôi.', ['Tôi muốn mua cái này.', 'Tôi đi dạo.'], '«Lihat-lihat saja».', 'Lihat-lihat saja.'),
 ]),
]),

# ------------------------------------------------------------------ 19
dict(no=19, slug='so-thich-va-dong-tu', title='Sở thích và động từ thường dùng', bg='Suka', level=A2, goal='nói thích gì, biết làm gì, thường làm gì',
lead='Bạn đã gặp nhiều động từ từ đầu khoá. Bài này gom 30 động từ hay dùng nhất, cùng các từ “muốn”, “có thể”, “phải” và “thường”, “thỉnh thoảng”.',
secs=[
 dict(h='30 động từ hằng ngày', b=[
  ('p', 'Một số động từ có tiền tố «me-» hoặc «ber-» ở đầu. Tạm thời hãy học thuộc nguyên dạng; chặng 3 sẽ giải thích quy luật.'),
  ('tbl', ['Động từ', 'Nghĩa', 'Ghi chú'], [
   ['makan / minum', 'ăn / uống', ''], ['tidur / bangun', 'ngủ / thức dậy', ''], ['mandi', 'tắm', ''],
   ['pergi / datang / pulang', 'đi / đến / về nhà', ''], ['duduk / berdiri', 'ngồi / đứng', ''],
   ['masak', 'nấu ăn', ''], ['main', 'chơi', '«main bola» đá bóng'],
   ['membaca', 'đọc', 'gốc «baca»'], ['menulis', 'viết', 'gốc «tulis»'], ['melihat', 'nhìn, xem', 'gốc «lihat»'],
   ['mendengar', 'nghe', 'gốc «dengar»'], ['membeli', 'mua', 'gốc «beli»'], ['menonton', 'xem (phim, TV)', 'khẩu ngữ «nonton»'],
   ['belajar', 'học', ''], ['bekerja', 'làm việc', 'khẩu ngữ «kerja»'], ['berenang', 'bơi', ''], ['berolahraga', 'tập thể thao', 'khẩu ngữ «olahraga»'],
   ['bermain', 'chơi', 'dạng chuẩn của «main»'], ['bertemu', 'gặp', 'khẩu ngữ «ketemu»'], ['tahu', 'biết', ''], ['ingat / lupa', 'nhớ / quên', ''],
  ]),
 ]),
 dict(h='Thích, muốn, có thể, phải', b=[
  ('tbl', ['Từ', 'Nghĩa', 'Ví dụ'], [
   ['suka', 'thích', '«Saya suka berenang.»'], ['senang', 'vui, thích', '«Saya senang membaca.»'],
   ['mau', 'muốn', '«Saya mau pulang.»'], ['ingin', 'muốn (trang trọng hơn)', '«Saya ingin ke Bali.»'],
   ['bisa', 'có thể, biết (làm)', '«Kamu bisa berenang?» Bạn biết bơi không?'], ['boleh', 'được phép', '«Boleh saya masuk?» Tôi vào được không?'],
   ['harus', 'phải', '«Saya harus kerja.»'], ['perlu', 'cần', '«Kamu perlu istirahat.»'],
  ]),
  ('tip', '«bisa» và «boleh» khác nhau như “có thể” và “được phép”. Hỏi xin phép thì luôn dùng «boleh».'),
  ('lines', [('Hobi saya main badminton.', 'Sở thích của tôi là chơi cầu lông.'), ('Kamu suka nonton film apa?', 'Bạn thích xem phim gì?')]),
  ('note', 'Cầu lông («badminton», hay gọi «bulu tangkis») là môn thể thao được yêu thích nhất ở Indonesia, giống bóng đá ở Việt Nam.'),
 ]),
 dict(h='Thường, thỉnh thoảng, chưa bao giờ', b=[
  ('words', [('selalu', 'luôn luôn'), ('biasanya', 'thường thường'), ('sering', 'hay, thường xuyên'), ('kadang-kadang', 'thỉnh thoảng'), ('jarang', 'hiếm khi'), ('tidak pernah', 'không bao giờ')]),
  ('lines', [('Saya sering minum kopi pagi-pagi.', 'Tôi hay uống cà phê vào sáng sớm.'), ('Dia jarang masak.', 'Cô ấy hiếm khi nấu ăn.'), ('Saya tidak pernah makan durian!', 'Tôi chưa bao giờ ăn sầu riêng!')]),
 ]),
 dict(k='Hội thoại', h='Cuối tuần làm gì?', b=[
  ('dlg', [
   ('Rina', 'Lan, biasanya kamu ngapain hari Minggu?', 'Lan ơi, Chủ nhật bạn thường làm gì?'),
   ('Lan', 'Aku sering berenang pagi-pagi. Kadang-kadang masak.', 'Mình hay đi bơi buổi sáng. Thỉnh thoảng thì nấu ăn.'),
   ('Rina', 'Kamu bisa masak makanan Indonesia?', 'Bạn biết nấu món Indonesia à?'),
   ('Lan', 'Belum bisa. Aku mau belajar masak rendang.', 'Chưa biết. Mình muốn học nấu rendang.'),
   ('Rina', 'Ibuku jago masak rendang! Kamu mau datang?', 'Mẹ mình nấu rendang giỏi lắm! Bạn muốn đến không?'),
   ('Lan', 'Mau banget! Boleh aku bawa kopi Vietnam?', 'Muốn lắm! Mình mang cà phê Việt Nam đến được không?'),
  ]),
  ('tip', '«ngapain» là khẩu ngữ của «mengapa» hay «melakukan apa», nghĩa là “làm gì”. «jago» là “giỏi, cừ”.'),
 ]),
],
quiz=[
 dict(title='Chọn từ đúng', idw=True, items=[
  ('___ saya duduk di sini? (Tôi ngồi đây được không?)', 'Boleh', ['Bisa', 'Harus'], 'Xin phép dùng «boleh».'),
  ('Kamu ___ berenang? (Bạn biết bơi không?)', 'bisa', ['boleh', 'perlu'], '«bisa» = có khả năng.'),
  ('Saya ___ kerja besok. (Mai tôi phải làm việc)', 'harus', ['suka', 'boleh'], '«harus» = phải.'),
  ('Dia ___ makan daging. (Cô ấy không bao giờ ăn thịt)', 'tidak pernah', ['jarang', 'belum'], '«tidak pernah» = không bao giờ.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«menulis»', 'viết', ['đọc', 'nghe'], 'Gốc «tulis».'),
  ('«membeli»', 'mua', ['bán', 'mang'], 'Gốc «beli».'),
  ('«kadang-kadang»', 'thỉnh thoảng', ['luôn luôn', 'hiếm khi'], ''),
  ('«pulang»', 'về nhà', ['đi chơi', 'đến'], '«pulang» là về nơi mình ở.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Sở thích của người này?', 'chơi cầu lông', ['bơi', 'xem phim'], '«main badminton».', 'Hobi saya main badminton.'),
  ('Người này hay làm gì?', 'uống cà phê buổi sáng', ['nấu ăn buổi tối', 'chạy bộ buổi sáng'], '«sering minum kopi pagi-pagi».', 'Saya sering minum kopi pagi-pagi.'),
 ]),
]),

# ------------------------------------------------------------------ 20
dict(no=20, slug='on-tap-doan-van', title='Ôn tập: đọc đoạn văn đầu tiên', bg='Baca', level=A2, goal='đọc hiểu một đoạn văn 150 chữ',
lead='Kết thúc chặng 2, bạn sẽ đọc một nhật ký du lịch và một tin nhắn mời đi chơi. Trước khi đọc, hãy học các từ nối câu: rồi, sau đó, nhưng, vì, nên.',
secs=[
 dict(h='Từ nối câu', b=[
  ('tbl', ['Từ', 'Nghĩa', 'Ví dụ'], [
   ['dan', 'và', '«nasi dan ayam»'], ['atau', 'hoặc, hay', '«teh atau kopi?»'], ['tapi / tetapi', 'nhưng', '«Murah, tapi enak.»'],
   ['lalu / kemudian', 'rồi, sau đó', '«Saya mandi, lalu makan.»'], ['setelah itu', 'sau đó', ''], ['sebelum', 'trước khi', '«sebelum tidur»'],
   ['karena', 'vì', '«karena hujan»'], ['jadi', 'nên, vì vậy', '«Hujan, jadi saya di rumah.»'], ['waktu / ketika', 'khi, lúc', '«waktu saya kecil» hồi tôi còn nhỏ'],
  ]),
 ]),
 dict(k='Bài đọc 1', h='Liburan ke Bali', b=[
  ('read', 'Bulan lalu saya liburan ke Bali bersama dua teman. Kami naik pesawat dari Jakarta. Penerbangannya hanya dua jam. Hari pertama, kami jalan-jalan di Ubud. Di sana ada banyak sawah yang hijau dan indah. Lalu kami makan bebek goreng di sebuah warung kecil. Rasanya enak sekali! Hari kedua, kami pergi ke Pantai Kuta. Cuacanya cerah, tapi panas banget. Teman saya belajar berselancar, tapi saya hanya duduk-duduk di pantai karena saya tidak bisa berenang. Sore harinya kami melihat matahari terbenam. Itu pemandangan paling indah yang pernah saya lihat. Liburan ini singkat, tapi saya senang sekali.',
   'Tháng trước tôi đi nghỉ ở Bali cùng hai người bạn. Chúng tôi đi máy bay từ Jakarta. Chuyến bay chỉ mất hai tiếng. Ngày đầu tiên, chúng tôi dạo chơi ở Ubud. Ở đó có nhiều ruộng lúa xanh và đẹp. Rồi chúng tôi ăn vịt chiên ở một quán nhỏ. Ngon tuyệt! Ngày thứ hai, chúng tôi đi biển Kuta. Trời nắng đẹp nhưng nóng quá. Bạn tôi học lướt sóng, còn tôi chỉ ngồi chơi trên bãi biển vì tôi không biết bơi. Chiều hôm đó chúng tôi ngắm hoàng hôn. Đó là cảnh đẹp nhất tôi từng thấy. Kỳ nghỉ ngắn nhưng tôi rất vui.'),
  ('words', [('liburan', 'kỳ nghỉ'), ('penerbangan', 'chuyến bay'), ('bebek', 'vịt'), ('berselancar', 'lướt sóng'), ('matahari terbenam', 'hoàng hôn', 'mặt trời lặn'), ('pemandangan', 'phong cảnh'), ('singkat', 'ngắn ngủi')]),
 ]),
 dict(k='Bài đọc 2', h='Tin nhắn mời đi chơi', b=[
  ('read', 'Hai Lan! Sabtu ini kamu ada acara? Aku dan Dewi mau ke Kebun Raya Bogor. Kita berangkat jam tujuh pagi naik kereta dari Stasiun Manggarai. Setelah itu kita makan siang di Bogor, lalu pulang sebelum jam lima. Kalau kamu mau ikut, kabari aku, ya. Jangan lupa bawa payung, karena di Bogor sering hujan!',
   'Chào Lan! Thứ Bảy này bạn có bận gì không? Mình và Dewi định đi Vườn Bách thảo Bogor. Chúng ta xuất phát lúc bảy giờ sáng, đi tàu từ ga Manggarai. Sau đó chúng ta ăn trưa ở Bogor, rồi về trước năm giờ. Nếu bạn muốn đi cùng thì báo mình nhé. Đừng quên mang ô, vì ở Bogor hay mưa lắm!'),
  ('tip', 'Bogor có biệt danh «Kota Hujan», “Thành phố Mưa”. Tin nhắn trên dùng «aku», «kamu», «kita»: giọng thân mật giữa bạn bè.'),
 ]),
],
quiz=[
 dict(title='Bài đọc 1: Liburan ke Bali', items=[
  ('Người viết đi Bali với ai?', 'hai người bạn', ['gia đình', 'một mình'], '«bersama dua teman».'),
  ('Chuyến bay mất bao lâu?', 'hai tiếng', ['hai ngày', 'mười hai tiếng'], '«hanya dua jam».'),
  ('Ở Ubud có gì?', 'nhiều ruộng lúa xanh', ['bãi biển đẹp', 'nhiều núi lửa'], '«banyak sawah yang hijau».'),
  ('Vì sao người viết chỉ ngồi trên bãi biển?', 'vì không biết bơi', ['vì trời mưa', 'vì mệt'], '«karena saya tidak bisa berenang».'),
  ('Cảnh đẹp nhất người viết từng thấy là gì?', 'hoàng hôn ở biển Kuta', ['ruộng lúa Ubud', 'cảnh từ máy bay'], '«matahari terbenam».'),
 ]),
 dict(title='Bài đọc 2: Tin nhắn', items=[
  ('Họ đi Bogor bằng gì?', 'tàu hoả', ['xe buýt', 'xe máy'], '«naik kereta».'),
  ('Mấy giờ xuất phát?', '7 giờ sáng', ['5 giờ chiều', '7 giờ tối'], '«jam tujuh pagi».'),
  ('Vì sao phải mang ô?', 'vì Bogor hay mưa', ['vì trời nắng', 'vì đi rừng'], '«karena di Bogor sering hujan».'),
 ]),
 dict(title='Chọn từ nối', idw=True, items=[
  ('Murah, ___ enak. (Rẻ mà ngon)', 'tapi', ['karena', 'atau'], '«tapi» = nhưng.'),
  ('Hujan, ___ saya di rumah. (Mưa nên tôi ở nhà)', 'jadi', ['tapi', 'sebelum'], '«jadi» = nên.'),
  ('Saya mandi, ___ makan. (Tôi tắm rồi ăn)', 'lalu', ['karena', 'atau'], '«lalu» = rồi.'),
 ]),
]),
]
