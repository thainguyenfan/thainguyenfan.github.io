# Chặng 3 · B1 · Phụ tố (bài 21–32)
B1 = 'B1 · Phụ tố'

LESSONS = [
# ------------------------------------------------------------------ 21
dict(no=21, slug='can-tu-va-phu-to', title='Căn từ và phụ tố', bg='-an', level=B1, goal='nhận ra căn từ trong một từ dài',
lead='Tiếng Việt ghép từ bằng cách đặt các tiếng cạnh nhau. Tiếng Indonesia thì gắn thêm “đầu” và “đuôi” vào một căn từ. Nắm được cách làm này, vốn từ của bạn sẽ tăng gấp năm lần.',
secs=[
 dict(h='Một căn từ, cả một gia đình từ', b=[
  ('p', 'Mỗi từ dài trong tiếng Indonesia thường gồm một **căn từ** («kata dasar») và một hoặc nhiều **phụ tố** («imbuhan»). Ví dụ với căn từ «ajar» (dạy, chỉ bảo):'),
  ('tbl', ['Từ', 'Nghĩa', 'Cấu tạo'], [
   ['belajar', 'học', 'bel- + ajar'],
   ['mengajar', 'dạy', 'meng- + ajar'],
   ['pelajar', 'học sinh', 'pe- + ajar'],
   ['pelajaran', 'bài học, môn học', 'pe- + ajar + -an'],
   ['pengajar', 'người dạy', 'peng- + ajar'],
   ['ajaran', 'lời dạy, giáo lý', 'ajar + -an'],
  ]),
  ('p', 'Thêm một ví dụ với «tulis» (viết):'),
  ('tbl', ['Từ', 'Nghĩa', 'Cấu tạo'], [
   ['menulis', 'viết', 'men- + tulis (rụng t)'],
   ['ditulis', 'được viết', 'di- + tulis'],
   ['tulisan', 'bài viết, chữ viết', 'tulis + -an'],
   ['penulis', 'nhà văn, người viết', 'pen- + tulis (rụng t)'],
   ['tertulis', 'đã được ghi, bằng văn bản', 'ter- + tulis'],
  ]),
 ]),
 dict(h='Bản đồ phụ tố', b=[
  ('p', 'Đây là toàn bộ những phụ tố bạn sẽ học trong chặng 3. Chưa cần nhớ, chỉ cần biết chúng tồn tại:'),
  ('tbl', ['Phụ tố', 'Vai trò chính', 'Ví dụ'], [
   ['ber-', 'động từ không cần tân ngữ; “có”, “mặc”', '«bermain» chơi, «berbaju» mặc áo'],
   ['me-', 'động từ chủ động, thường có tân ngữ', '«membaca buku» đọc sách'],
   ['-kan', 'làm cho; làm giúp ai', '«membersihkan» làm sạch'],
   ['-i', 'hướng vào nơi chốn, người nhận', '«mendatangi» đến thăm'],
   ['di-', 'bị động', '«dibaca» được đọc'],
   ['ter-', 'nhất; vô ý; ở trạng thái', '«terbesar», «tertidur», «terbuka»'],
   ['-an', 'kết quả, đồ vật', '«makanan» thức ăn'],
   ['pe-', 'người làm, dụng cụ', '«pembaca» người đọc'],
   ['pe-…-an / per-…-an', 'quá trình, nơi chốn', '«perjalanan» chuyến đi'],
   ['ke-…-an', 'danh từ trừu tượng; bị ảnh hưởng', '«kesehatan» sức khoẻ, «kehujanan» bị mắc mưa'],
  ]),
 ]),
 dict(h='Tra từ điển theo căn từ', b=[
  ('p', 'Từ điển tiếng Indonesia, kể cả từ điển chuẩn quốc gia KBBI, xếp từ theo **căn từ**. Muốn tra «pelajaran», bạn phải tìm ở mục «ajar». Vì vậy kỹ năng “bóc” phụ tố để tìm căn từ là kỹ năng quan trọng nhất của chặng này.'),
  ('list', [
   'Bước 1: bỏ đuôi «-an», «-kan», «-i», «-nya».',
   'Bước 2: bỏ đầu «di-», «ter-», «ber-», «ke-», «se-».',
   'Bước 3: nếu đầu là «me-», «pe-», nhớ rằng có thể có một chữ cái đã **rụng** (k, t, s, p). Bài 23 sẽ dạy cách khôi phục nó.',
  ]),
  ('tip', 'Nhiều ứng dụng từ điển hiện nay tự bóc phụ tố cho bạn. Nhưng tự làm được bằng tay thì bạn sẽ đọc nhanh hơn nhiều.'),
 ]),
 dict(h='Bạn đã biết nhiều từ có phụ tố', b=[
  ('p', 'Nhìn lại các bài trước, bạn sẽ thấy rất nhiều từ có phụ tố mà bạn đã thuộc:'),
  ('tbl', ['Từ', 'Căn từ', 'Bài'], [
   ['makanan', 'makan (ăn)', 'Bài 11'], ['dibungkus', 'bungkus (gói)', 'Bài 11'], ['kembalian', 'kembali (trở lại)', 'Bài 12'],
   ['penerbangan', 'terbang (bay)', 'Bài 20'], ['pemandangan', 'pandang (nhìn)', 'Bài 20'], ['bekerja', 'kerja (làm việc)', 'Bài 19'],
  ]),
 ]),
],
quiz=[
 dict(title='Căn từ là gì?', idw=True, items=[
  ('«pelajaran»', 'ajar', ['lajar', 'pelajar'], 'pe- + ajar + -an.'),
  ('«tulisan»', 'tulis', ['tulisa', 'ulis'], 'tulis + -an.'),
  ('«ditulis»', 'tulis', ['ditul', 'itulis'], 'di- + tulis.'),
  ('«makanan»', 'makan', ['maka', 'akan'], 'makan + -an.'),
  ('«penerbangan»', 'terbang', ['nerbang', 'erbang'], 'pe(n)- + terbang + -an, chữ t bị rụng.'),
 ]),
 dict(title='Đoán nghĩa', items=[
  ('«pelajar» (căn «ajar»)', 'học sinh', ['bài học', 'dạy'], 'pe- chỉ người.'),
  ('«penulis» (căn «tulis»)', 'người viết, nhà văn', ['bài viết', 'được viết'], 'pe- chỉ người làm.'),
  ('«ajaran»', 'lời dạy, giáo lý', ['người dạy', 'học'], '-an chỉ kết quả.'),
 ]),
]),

# ------------------------------------------------------------------ 22
dict(no=22, slug='tien-to-ber', title='Tiền tố ber-', bg='Ber', level=B1, goal='dùng ber- với năm nghĩa',
lead='«ber-» là tiền tố hiền lành nhất: không làm rụng chữ nào, và động từ có «ber-» thường không cần tân ngữ. Nó biến danh từ thành “có…”, “mặc…”, “đi bằng…”.',
secs=[
 dict(h='Hình thức: ber-, be-, bel-', b=[
  ('tbl', ['Dạng', 'Khi nào', 'Ví dụ'], [
   ['ber-', 'hầu hết các trường hợp', '«ber + main» → «bermain»'],
   ['be-', 'căn từ bắt đầu bằng r', '«ber + renang» → «berenang»'],
   ['be-', 'âm tiết đầu của căn từ có đuôi -er', '«ber + kerja» → «bekerja», «ber + ternak» → «beternak»'],
   ['bel-', 'chỉ một từ duy nhất', '«ber + ajar» → «belajar»'],
  ]),
  ('tip', 'Bạn sẽ không bao giờ thấy hai chữ r đứng cạnh nhau: «ber + renang» thành «berenang», không phải «berrenang».'),
 ]),
 dict(h='Năm nghĩa của ber-', b=[
  ('h3', '1. Làm một hoạt động (không cần tân ngữ)'),
  ('words', [('berjalan', 'đi bộ', 'jalan'), ('berdiri', 'đứng', 'diri'), ('berbicara', 'nói chuyện', 'bicara'), ('berangkat', 'khởi hành', 'angkat'),
             ('berbelanja', 'đi mua sắm', 'belanja'), ('berlibur', 'đi nghỉ', 'libur'), ('bertanya', 'hỏi', 'tanya')]),
  ('h3', '2. Có, sở hữu'),
  ('words', [('beristri', 'có vợ', 'istri'), ('beranak', 'có con, sinh con', 'anak'), ('bernama', 'có tên là', '«Dia bernama Sari.» Cô ấy tên là Sari.'), ('berumur', 'có tuổi là', '«berumur 20 tahun»')]),
  ('h3', '3. Mặc, mang, đeo'),
  ('words', [('berbaju merah', 'mặc áo đỏ'), ('berkacamata', 'đeo kính', 'kacamata'), ('bertopi', 'đội mũ', 'topi'), ('bersepatu', 'đi giày', 'sepatu')]),
  ('h3', '4. Đi bằng, dùng'),
  ('words', [('bersepeda', 'đi xe đạp', 'sepeda'), ('bermobil', 'đi ô tô', 'mobil'), ('berbahasa Indonesia', 'nói tiếng Indonesia', 'bahasa')]),
  ('h3', '5. Cùng nhau, qua lại'),
  ('words', [('bertemu', 'gặp nhau', 'temu'), ('berkenalan', 'làm quen với nhau', 'kenal'), ('berdua', 'hai người cùng nhau', '«Kami pergi berdua.»'), ('bertiga', 'ba người cùng nhau')]),
 ]),
 dict(h='ber- không có tân ngữ, me- thì có', b=[
  ('p', 'Đây là điểm khác lớn nhất giữa «ber-» và «me-». So sánh:'),
  ('tbl', ['Câu', 'Nghĩa', 'Vì sao'], [
   ['Anak-anak bermain di taman.', 'Bọn trẻ chơi ở công viên.', 'không có tân ngữ'],
   ['Anak-anak memainkan gitar.', 'Bọn trẻ chơi đàn ghi-ta.', 'có tân ngữ «gitar»'],
   ['Saya belajar bahasa Indonesia.', 'Tôi học tiếng Indonesia.', '«belajar» là ngoại lệ, có thể có tân ngữ'],
   ['Dia mengajar bahasa Indonesia.', 'Cô ấy dạy tiếng Indonesia.', ''],
  ]),
  ('note', 'Trong khẩu ngữ, nhiều động từ «ber-» bị bỏ tiền tố: «kerja», «jalan», «main», «renang». Khi viết thì nên giữ.'),
 ]),
],
quiz=[
 dict(title='Ghép đúng hình thức', idw=True, items=[
  ('ber + renang', 'berenang', ['berrenang', 'bererenang'], 'Căn từ bắt đầu bằng r thì dùng be-.'),
  ('ber + kerja', 'bekerja', ['berkerja', 'belkerja'], 'Âm tiết đầu «ker» có đuôi -er nên dùng be-.'),
  ('ber + ajar', 'belajar', ['berajar', 'beajar'], 'Ngoại lệ duy nhất: bel-.'),
  ('ber + main', 'bermain', ['bemain', 'bemmain'], 'Trường hợp thường: ber-.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«berkacamata»', 'đeo kính', ['bán kính', 'lau kính'], 'ber- + đồ vật = mang, đeo.'),
  ('«bersepeda»', 'đi xe đạp', ['sửa xe đạp', 'bán xe đạp'], 'ber- + phương tiện = đi bằng.'),
  ('«bernama»', 'có tên là', ['gọi tên', 'nổi tiếng'], 'ber- = có.'),
  ('«berdua»', 'hai người cùng nhau', ['thứ hai', 'chia đôi'], 'ber- + số = cùng nhau.'),
  ('«berangkat»', 'khởi hành', ['nâng lên', 'trở về'], 'Căn «angkat» = nâng, nhưng «berangkat» là khởi hành.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này nói gì?', 'Tôi đi làm bằng xe đạp.', ['Tôi sửa xe đạp.', 'Tôi mua xe đạp.'], '«bersepeda ke kantor».', 'Saya bersepeda ke kantor.'),
 ]),
]),

# ------------------------------------------------------------------ 23
dict(no=23, slug='tien-to-me-bien-am', title='Tiền tố me-: quy tắc biến âm', bg='Me', level=B1, goal='ghép đúng me- với mọi căn từ',
lead='«me-» là tiền tố hay gặp nhất, và cũng là cửa ải khó nhất: nó đổi hình theo chữ cái đầu của căn từ, và có bốn chữ cái bị “nuốt” mất. Học xong bài này, bạn đã qua được phần khó nhất của ngữ pháp Indonesia.',
secs=[
 dict(h='Sáu hình thức của me-', b=[
  ('p', 'Âm cuối của tiền tố biến đổi để dễ đọc liền với chữ đầu của căn từ.'),
  ('tbl', ['Hình thức', 'Căn từ bắt đầu bằng', 'Ví dụ'], [
   ['me-', 'l, m, n, r, w, y, ng, ny', '«lihat» → «melihat», «masak» → «memasak», «rasa» → «merasa», «nyanyi» → «menyanyi»'],
   ['mem-', 'b, **p**, f, v', '«baca» → «membaca», «pakai» → «memakai»'],
   ['men-', 'd, **t**, c, j, z', '«dengar» → «mendengar», «tulis» → «menulis», «cari» → «mencari», «jual» → «menjual»'],
   ['meng-', 'nguyên âm, g, h, **k**, kh', '«ambil» → «mengambil», «ganggu» → «mengganggu», «hitung» → «menghitung», «kirim» → «mengirim»'],
   ['meny-', '**s**', '«sapu» → «menyapu», «simpan» → «menyimpan»'],
   ['menge-', 'căn từ một âm tiết', '«cat» → «mengecat», «tik» → «mengetik», «bom» → «mengebom»'],
  ]),
 ]),
 dict(h='Bốn chữ bị rụng: K, T, S, P', b=[
  ('p', 'Khi căn từ bắt đầu bằng **k, t, s, p**, chữ cái đó **rụng mất** và được thay bằng âm mũi tương ứng:'),
  ('tbl', ['Căn từ', 'Kết quả', 'Biến đổi'], [
   ['kirim (gửi)', 'mengirim', 'k → ng'],
   ['kenal (biết)', 'mengenal', 'k → ng'],
   ['tulis (viết)', 'menulis', 't → n'],
   ['tanam (trồng)', 'menanam', 't → n'],
   ['sapu (cái chổi)', 'menyapu (quét)', 's → ny'],
   ['sewa (thuê)', 'menyewa', 's → ny'],
   ['pakai (dùng)', 'memakai', 'p → m'],
   ['pukul (đánh)', 'memukul', 'p → m'],
  ]),
  ('tip', 'Mẹo nhớ bốn chữ rụng: **K**opi, **T**eh, **S**usu, **P**isang (cà phê, trà, sữa, chuối). Bốn món ăn sáng, ăn xong là “mất”!'),
  ('note', '**Ngoại lệ:** nếu sau k, t, s, p là một phụ âm khác (cụm phụ âm, thường ở từ mượn), chữ đó **không** rụng: «kritik» → «mengkritik», «protes» → «memprotes», «traktir» → «mentraktir».'),
 ]),
 dict(h='Đi ngược: từ dạng me- tìm căn từ', b=[
  ('p', 'Khi đọc, bạn cần làm ngược lại. Gặp «mem-», «men-», «meng-», «meny-» + nguyên âm thì phải thử thêm chữ đã rụng:'),
  ('tbl', ['Gặp', 'Thử khôi phục', 'Ví dụ'], [
   ['meny + nguyên âm', 's', '«menyimpan» → «simpan»'],
   ['mem + nguyên âm', 'p', '«memotong» → «potong» (cắt)'],
   ['men + nguyên âm', 't', '«menolong» → «tolong» (giúp)'],
   ['meng + nguyên âm', 'k, hoặc giữ nguyên nguyên âm', '«mengopi» → «kopi»; «mengajar» → «ajar»'],
  ]),
  ('tip', 'Với «meng-» + nguyên âm, có hai khả năng: căn từ bắt đầu bằng k, hoặc bằng chính nguyên âm đó. Thử cả hai trong từ điển. «mengenal» là «kenal», còn «mengajar» là «ajar».'),
 ]),
],
quiz=[
 dict(title='Ghép me- với căn từ', idw=True, items=[
  ('me + baca', 'membaca', ['mebaca', 'menbaca'], 'b → mem-.'),
  ('me + tulis', 'menulis', ['mentulis', 'metulis'], 't rụng, thay bằng n.'),
  ('me + sapu', 'menyapu', ['mensapu', 'mesapu'], 's rụng, thay bằng ny.'),
  ('me + kirim', 'mengirim', ['mengkirim', 'mekirim'], 'k rụng, thay bằng ng.'),
  ('me + pakai', 'memakai', ['mempakai', 'mepakai'], 'p rụng, thay bằng m.'),
  ('me + ambil', 'mengambil', ['menambil', 'meambil'], 'Nguyên âm → meng-.'),
  ('me + cari', 'mencari', ['menyari', 'mecari'], 'c → men-, không rụng.'),
  ('me + lihat', 'melihat', ['menlihat', 'mellihat'], 'l → me-.'),
  ('me + cat', 'mengecat', ['mencat', 'mecat'], 'Căn từ một âm tiết → menge-.'),
  ('me + protes', 'memprotes', ['memrotes', 'menprotes'], 'Cụm phụ âm pr: p không rụng.'),
 ]),
 dict(title='Tìm căn từ', idw=True, items=[
  ('«menyimpan» (cất giữ)', 'simpan', ['nyimpan', 'impan'], 'meny + nguyên âm → khôi phục s.'),
  ('«memotong» (cắt)', 'potong', ['motong', 'botong'], 'mem + nguyên âm → khôi phục p.'),
  ('«menolong» (giúp đỡ)', 'tolong', ['nolong', 'olong'], 'men + nguyên âm → khôi phục t.'),
  ('«mengenal» (quen biết)', 'kenal', ['enal', 'genal'], 'Thử k: «kenal» có trong từ điển.'),
  ('«mendengar» (nghe)', 'dengar', ['tengar', 'engar'], 'd không bao giờ rụng.'),
 ]),
]),

# ------------------------------------------------------------------ 24
dict(no=24, slug='tien-to-me-luyen-tap', title='Tiền tố me-: nghĩa và khẩu ngữ', bg='Ng', level=B1, goal='hiểu nghĩa của me- và dạng nói tắt',
lead='Biết cách ghép rồi, giờ là lúc hiểu «me-» làm gì với nghĩa của từ, và vì sao người Jakarta nói «nulis», «nyari», «ngopi».',
secs=[
 dict(h='me- + động từ: làm việc đó (chủ động)', b=[
  ('p', 'Phần lớn động từ «me-» là động từ chủ động có tân ngữ: ai đó làm gì với cái gì.'),
  ('lines', [('Ibu memasak nasi.', 'Mẹ nấu cơm.'), ('Saya mencari kunci saya.', 'Tôi đang tìm chìa khoá.'), ('Dia menjual mobilnya.', 'Anh ấy bán chiếc ô tô của mình.')]),
  ('p', 'Một số ít động từ «me-» không cần tân ngữ: «menangis» (khóc), «menari» (múa), «menunggu» (chờ), «meninggal» (qua đời).'),
 ]),
 dict(h='me- + danh từ: làm việc liên quan tới vật đó', b=[
  ('tbl', ['Danh từ', 'Động từ', 'Nghĩa'], [
   ['telepon (điện thoại)', 'menelepon', 'gọi điện'],
   ['sapu (cái chổi)', 'menyapu', 'quét nhà'],
   ['gunting (cái kéo)', 'menggunting', 'cắt bằng kéo'],
   ['cat (sơn)', 'mengecat', 'sơn'],
   ['kopi (cà phê)', 'mengopi', 'uống cà phê'],
   ['jahit (đường may)', 'menjahit', 'may vá'],
  ]),
 ]),
 dict(h='me- + tính từ: trở nên…', b=[
  ('tbl', ['Tính từ', 'Động từ', 'Nghĩa'], [
   ['kuning (vàng)', 'menguning', 'ngả vàng, chín vàng'],
   ['besar (to)', 'membesar', 'to ra'],
   ['tinggi (cao)', 'meninggi', 'cao lên'],
   ['panas (nóng)', 'memanas', 'nóng lên'],
   ['merah (đỏ)', 'memerah', 'đỏ lên'],
  ]),
  ('lines', [('Padi mulai menguning.', 'Lúa bắt đầu chín vàng.'), ('Wajahnya memerah.', 'Mặt cô ấy đỏ lên.')]),
 ]),
 dict(h='Khẩu ngữ: bỏ me-, giữ âm mũi', b=[
  ('p', 'Khi nói chuyện thân mật, người Jakarta bỏ «me-» nhưng giữ lại âm mũi đã thay cho chữ rụng. Với các chữ không rụng, họ chỉ dùng căn từ trơn:'),
  ('tbl', ['Văn viết', 'Khẩu ngữ', 'Nghĩa'], [
   ['menulis', 'nulis', 'viết'],
   ['mengambil', 'ngambil', 'lấy'],
   ['menyapu', 'nyapu', 'quét'],
   ['memakai', 'makai', 'dùng, mặc'],
   ['mencari', 'nyari', 'tìm (c → ny)'],
   ['menonton', 'nonton', 'xem phim'],
   ['mengopi', 'ngopi', 'đi uống cà phê'],
   ['membeli', 'beli', 'mua (căn từ trơn)'],
   ['membaca', 'baca', 'đọc (căn từ trơn)'],
  ]),
  ('tip', 'Giờ bạn đã hiểu vì sao «ngopi» (Bài 1) bắt đầu bằng «ng»: đó là «mengopi» bị bỏ «me-».'),
 ]),
 dict(k='Bài đọc', h='Pagi di rumah Rina', b=[
  ('read', 'Setiap pagi Rina bangun jam lima. Dia menyapu lantai, lalu memasak nasi goreng untuk keluarganya. Ayahnya membaca koran sambil minum kopi. Adiknya mencari sepatu yang hilang. Ibunya menelepon nenek di kampung. Jam tujuh, Rina mengambil tasnya dan berangkat ke kantor. Di kereta, dia mendengarkan musik dan menulis rencana hari itu.',
   'Mỗi sáng Rina dậy lúc năm giờ. Cô quét nhà, rồi nấu cơm chiên cho gia đình. Bố cô đọc báo trong khi uống cà phê. Em cô đi tìm chiếc giày bị mất. Mẹ cô gọi điện cho bà ở quê. Bảy giờ, Rina lấy túi và đi làm. Trên tàu, cô nghe nhạc và viết kế hoạch cho ngày hôm đó.'),
 ]),
],
quiz=[
 dict(title='Theo bài đọc', items=[
  ('Ai đọc báo?', 'bố của Rina', ['mẹ của Rina', 'em của Rina'], '«Ayahnya membaca koran».'),
  ('Em của Rina đang làm gì?', 'tìm chiếc giày bị mất', ['quét nhà', 'gọi điện'], '«mencari sepatu yang hilang».'),
  ('Căn từ của «menelepon» là gì?', 'telepon', ['nelepon', 'lepon'], 'men + telepon, chữ t rụng.'),
 ]),
 dict(title='Khẩu ngữ ra sao?', idw=True, items=[
  ('menulis', 'nulis', ['tulis-tulis', 'menulis'], 'Bỏ me-, giữ âm n.'),
  ('mencari', 'nyari', ['cari-in', 'ncari'], 'c đổi thành ny trong khẩu ngữ.'),
  ('mengambil', 'ngambil', ['ambil-ambil', 'gambil'], 'Bỏ me-, giữ ng.'),
  ('membeli', 'beli', ['mbeli', 'meli'], 'b không rụng, dùng căn từ trơn.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«menguning»', 'ngả vàng', ['sơn vàng', 'màu vàng'], 'me- + tính từ = trở nên.'),
  ('«menggunting»', 'cắt bằng kéo', ['cái kéo', 'mài kéo'], 'me- + dụng cụ = dùng nó.'),
  ('«menangis»', 'khóc', ['cười', 'hát'], 'Động từ me- không cần tân ngữ.'),
 ]),
]),

# ------------------------------------------------------------------ 25
dict(no=25, slug='hau-to-kan-va-i', title='Hậu tố -kan và -i', bg='-kan', level=B1, goal='phân biệt -kan và -i',
lead='Hai cái đuôi «-kan» và «-i» làm động từ có thêm tân ngữ. Chúng giống nhau ở hình thức nhưng khác nhau ở điểm nhìn: «-kan» nhìn vào vật được chuyển đi, «-i» nhìn vào nơi hoặc người nhận.',
secs=[
 dict(h='-kan: làm cho…', b=[
  ('p', '«-kan» thường mang nghĩa **làm cho** cái gì đó ở trạng thái nào đó, hoặc làm cho nó di chuyển:'),
  ('tbl', ['Căn từ', 'Động từ', 'Nghĩa'], [
   ['bersih (sạch)', 'membersihkan', 'làm sạch, dọn dẹp'],
   ['naik (lên)', 'menaikkan', 'nâng lên, tăng'],
   ['panas (nóng)', 'memanaskan', 'hâm nóng'],
   ['masuk (vào)', 'memasukkan', 'cho vào, bỏ vào'],
   ['jelas (rõ)', 'menjelaskan', 'giải thích (làm cho rõ)'],
   ['sama (giống)', 'menyamakan', 'làm cho giống nhau'],
  ]),
  ('lines', [('Tolong panaskan sup ini.', 'Làm ơn hâm nóng bát súp này.'), ('Guru menjelaskan pelajaran.', 'Thầy giáo giải thích bài học.')]),
 ]),
 dict(h='-kan: làm giùm ai', b=[
  ('p', 'Nghĩa thứ hai của «-kan»: làm việc gì đó **cho** người khác.'),
  ('tbl', ['Câu', 'Nghĩa', ''], [
   ['Saya membeli kue.', 'Tôi mua bánh.', ''],
   ['Saya membelikan ibu kue.', 'Tôi mua bánh cho mẹ.', 'người nhận đứng ngay sau động từ'],
   ['Dia membukakan saya pintu.', 'Anh ấy mở cửa giùm tôi.', ''],
  ]),
 ]),
 dict(h='-i: hướng vào nơi chốn hoặc người', b=[
  ('tbl', ['Căn từ', 'Động từ', 'Nghĩa'], [
   ['datang (đến)', 'mendatangi', 'đến thăm (một nơi, một người)'],
   ['duduk (ngồi)', 'menduduki', 'ngồi lên; chiếm đóng'],
   ['dekat (gần)', 'mendekati', 'tiến lại gần'],
   ['jauh (xa)', 'menjauhi', 'tránh xa'],
   ['cinta (yêu)', 'mencintai', 'yêu (ai đó)'],
   ['suka (thích)', 'menyukai', 'thích (cái gì)'],
   ['hormat (kính)', 'menghormati', 'tôn trọng'],
  ]),
  ('p', '«-i» cũng có thể mang nghĩa **làm nhiều lần**: «memukuli» là đánh liên tục.'),
 ]),
 dict(h='Cặp kinh điển: kirimkan và kirimi', b=[
  ('p', 'Cùng một hành động gửi, nhưng tân ngữ khác nhau:'),
  ('tbl', ['Câu', 'Nghĩa', 'Tân ngữ là'], [
   ['Saya mengirimkan surat kepada ibu.', 'Tôi gửi thư cho mẹ.', '«surat»: vật được gửi đi'],
   ['Saya mengirimi ibu surat.', 'Tôi gửi cho mẹ một lá thư.', '«ibu»: người nhận'],
   ['Petani menanamkan padi di sawah.', 'Nông dân trồng lúa xuống ruộng.', '«padi»: vật được trồng'],
   ['Petani menanami sawah dengan padi.', 'Nông dân trồng lúa kín ruộng.', '«sawah»: nơi được trồng'],
  ]),
  ('tip', 'Hỏi: tân ngữ là **thứ di chuyển** hay **chỗ nhận**? Thứ di chuyển → «-kan». Chỗ nhận → «-i».'),
  ('note', 'Câu mệnh lệnh bỏ «me-» nhưng giữ đuôi: «Bersihkan kamarmu!» (Dọn phòng đi!), «Tolong matikan lampu.» (Làm ơn tắt đèn.)'),
 ]),
],
quiz=[
 dict(title='-kan hay -i?', idw=True, items=[
  ('Guru men-jelas-___ pelajaran. (giải thích bài)', 'menjelaskan', ['menjelasi', 'menjelas'], 'Làm cho rõ → -kan.'),
  ('Dia men-dekat-___ saya. (tiến lại gần tôi)', 'mendekati', ['mendekatkan', 'mendekat-kan'], 'Hướng tới người → -i.'),
  ('Saya meng-kirim-___ ibu surat. (gửi cho mẹ một lá thư)', 'mengirimi', ['mengirimkan', 'mengirim'], 'Tân ngữ đầu là người nhận → -i.'),
  ('Saya meng-kirim-___ surat ke ibu. (gửi thư cho mẹ)', 'mengirimkan', ['mengirimi', 'mengiriman'], 'Tân ngữ là vật gửi đi → -kan.'),
  ('Tolong ___ lampu. (Làm ơn tắt đèn)', 'matikan', ['mematikan', 'matii'], 'Mệnh lệnh bỏ me-, giữ -kan.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«membersihkan»', 'làm sạch', ['sạch sẽ', 'người dọn dẹp'], 'bersih + -kan.'),
  ('«menjauhi»', 'tránh xa', ['đi xa', 'làm cho xa'], 'jauh + -i.'),
  ('«membelikan ibu kue»', 'mua bánh cho mẹ', ['mua bánh của mẹ', 'mẹ mua bánh'], '-kan: làm giùm ai.'),
  ('«menghormati»', 'tôn trọng', ['danh dự', 'chào hỏi'], 'hormat + -i.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này nhờ gì?', 'hâm nóng súp', ['nấu súp', 'ăn súp'], '«panaskan».', 'Tolong panaskan sup ini.'),
 ]),
]),

# ------------------------------------------------------------------ 26
dict(no=26, slug='bi-dong-di', title='Câu bị động với di-', bg='Di-', level=B1, goal='đổi câu chủ động sang bị động',
lead='Người Indonesia dùng câu bị động nhiều hơn hẳn người Việt hay người Anh. Báo chí, biển báo, công thức nấu ăn đều đầy «di-». Tin vui: cách đổi rất máy móc.',
secs=[
 dict(h='Từ me- sang di-', b=[
  ('p', 'Ba bước: đưa tân ngữ lên đầu, đổi «me-» thành «di-» (gắn thẳng vào căn từ), người làm đứng sau, có thể thêm «oleh» (bởi).'),
  ('tbl', ['Chủ động', 'Bị động', 'Nghĩa bị động'], [
   ['Ibu memasak nasi.', 'Nasi dimasak (oleh) ibu.', 'Cơm được mẹ nấu.'],
   ['Polisi menangkap pencuri itu.', 'Pencuri itu ditangkap polisi.', 'Tên trộm bị cảnh sát bắt.'],
   ['Andi membersihkan kamar.', 'Kamar dibersihkan oleh Andi.', 'Căn phòng được Andi dọn.'],
   ['Mereka mengirimi saya hadiah.', 'Saya dikirimi hadiah.', 'Tôi được gửi quà.'],
  ]),
  ('tip', '«di-» gắn vào **căn từ**, nên không có biến âm: «menulis» → «ditulis», «memakai» → «dipakai», «menyapu» → «disapu». Đây là cách nhanh nhất để tìm căn từ!'),
  ('p', 'Tiếng Việt phân biệt “được” (tốt) và “bị” (xấu). Tiếng Indonesia chỉ có một «di-» cho cả hai.'),
 ]),
 dict(h='Khi người làm là “tôi”, “bạn”', b=[
  ('p', 'Nếu người làm là ngôi thứ nhất hoặc thứ hai, không dùng «di-». Thay vào đó: tân ngữ + người làm + căn từ:'),
  ('tbl', ['Câu', 'Nghĩa', 'Ghi chú'], [
   ['Buku itu sudah saya baca.', 'Quyển sách đó tôi đã đọc rồi.', 'không phải «dibaca oleh saya»'],
   ['Kue ini kamu beli di mana?', 'Bánh này bạn mua ở đâu?', ''],
   ['Surat itu akan kami kirim besok.', 'Lá thư đó chúng tôi sẽ gửi ngày mai.', 'trợ từ đứng trước người làm'],
   ['Kopinya sudah kuminum.', 'Cà phê tớ uống rồi.', '«ku-» gắn liền với động từ'],
  ]),
  ('tip', 'Cấu trúc này rất giống câu tiếng Việt kiểu “Sách đó tôi đọc rồi”: đưa vật lên đầu, phần còn lại giữ nguyên.'),
 ]),
 dict(h='di- trên biển báo', b=[
  ('p', 'Biển báo ở Indonesia hầu như đều dùng bị động. Thuộc mấy biển này là đi đâu cũng hiểu:'),
  ('tbl', ['Biển báo', 'Nghĩa', 'Căn từ'], [
   ['Dilarang merokok', 'Cấm hút thuốc', 'larang (cấm)'],
   ['Dilarang masuk', 'Cấm vào', ''],
   ['Dijual', 'Cần bán', 'jual (bán)'],
   ['Disewakan', 'Cho thuê', 'sewa (thuê) + -kan'],
   ['Dicari', 'Cần tìm, tuyển', 'cari (tìm)'],
   ['Dorong / Tarik', 'Đẩy / Kéo', 'trên cửa'],
   ['Harap tenang', 'Xin giữ trật tự', 'không phải bị động, nhưng hay gặp'],
  ]),
 ]),
],
quiz=[
 dict(title='Đổi sang bị động', idw=True, items=[
  ('Ibu menulis surat. → Surat ___ ibu.', 'ditulis', ['dimenulis', 'ditulisi'], 'me- → di-, gắn vào căn «tulis».'),
  ('Dia memakai baju baru. → Baju baru ___ olehnya.', 'dipakai', ['dimakai', 'dimemakai'], 'Căn từ là «pakai».'),
  ('Saya membaca buku itu. → Buku itu ___.', 'saya baca', ['dibaca saya', 'disaya baca'], 'Ngôi thứ nhất: tân ngữ + saya + căn từ.'),
  ('Andi menyapu lantai. → Lantai ___ Andi.', 'disapu', ['dinyapu', 'disyapu'], 'Căn từ là «sapu».'),
 ]),
 dict(title='Biển báo nói gì?', items=[
  ('«Dilarang merokok»', 'Cấm hút thuốc', ['Khu hút thuốc', 'Bán thuốc lá'], '«larang» = cấm.'),
  ('«Disewakan»', 'Cho thuê', ['Cần thuê', 'Đã thuê'], 'sewa + -kan, dạng bị động.'),
  ('«Dijual»', 'Cần bán', ['Đã bán', 'Cần mua'], '«jual» = bán.'),
  ('«Tarik»', 'Kéo', ['Đẩy', 'Lối ra'], '«dorong» là đẩy.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Câu này nghĩa là gì?', 'Tên trộm bị cảnh sát bắt.', ['Cảnh sát bị trộm.', 'Cảnh sát tìm tên trộm.'], '«ditangkap polisi».', 'Pencuri itu ditangkap polisi.'),
 ]),
]),

# ------------------------------------------------------------------ 27
dict(no=27, slug='tien-to-ter', title='Tiền tố ter-', bg='Ter', level=B1, goal='hiểu bốn nghĩa của ter-',
lead='«ter-» là tiền tố đa nghĩa: “nhất”, “lỡ tay”, “đang ở trạng thái”, và “có thể”. Ngữ cảnh sẽ cho bạn biết nghĩa nào.',
secs=[
 dict(h='1. Nhất (với tính từ)', b=[
  ('p', 'Bạn đã gặp ở Bài 17. «ter-» + tính từ = «paling» + tính từ, nhưng trang trọng hơn.'),
  ('words', [('terbesar', 'to nhất'), ('tertinggi', 'cao nhất'), ('terbaik', 'tốt nhất'), ('termurah', 'rẻ nhất')]),
  ('lines', [('Indonesia adalah negara kepulauan terbesar di dunia.', 'Indonesia là quốc gia quần đảo lớn nhất thế giới.')]),
 ]),
 dict(h='2. Vô ý, lỡ, bất ngờ', b=[
  ('words', [('tertidur', 'ngủ quên, ngủ thiếp đi'), ('terjatuh', 'bị ngã'), ('terbawa', 'mang theo nhầm'), ('tertinggal', 'bỏ quên; bị bỏ lại'), ('tertawa', 'bật cười'), ('terkejut', 'giật mình')]),
  ('lines', [('Saya tertidur di bus.', 'Tôi ngủ quên trên xe buýt.'), ('Dompet saya tertinggal di taksi.', 'Ví của tôi bị bỏ quên trên taxi.')]),
  ('note', 'Trong khẩu ngữ, nghĩa này thường dùng «ke-…-an»: «ketiduran» (ngủ quên), «ketinggalan» (bỏ quên, lỡ), «kebawa» (mang nhầm).'),
 ]),
 dict(h='3. Ở trạng thái (kết quả)', b=[
  ('p', 'So sánh «dibuka» (được ai đó mở, nhấn mạnh hành động) và «terbuka» (đang mở, nhấn mạnh trạng thái):'),
  ('tbl', ['Từ', 'Nghĩa', 'Ví dụ'], [
   ['terbuka', 'đang mở', '«Pintunya terbuka.» Cửa đang mở.'],
   ['tertutup', 'đang đóng', '«Toko tertutup.» Cửa hàng đóng cửa.'],
   ['terletak', 'nằm ở', '«Bali terletak di timur Jawa.»'],
   ['terbuat dari', 'làm bằng', '«Tas ini terbuat dari kulit.» Túi làm bằng da.'],
   ['terdiri dari', 'gồm có', '«Indonesia terdiri dari 38 provinsi.»'],
   ['terkenal', 'nổi tiếng', '«Bali terkenal di seluruh dunia.»'],
  ]),
 ]),
 dict(h='4. Có thể (thường với phủ định)', b=[
  ('words', [('tidak terlihat', 'không nhìn thấy được'), ('tak terhitung', 'không đếm xuể'), ('tidak terbaca', 'không đọc được'), ('tak terlupakan', 'không thể nào quên')]),
  ('lines', [('Pengalaman itu tak terlupakan.', 'Trải nghiệm đó không thể nào quên.')]),
  ('tip', '«tak» là dạng ngắn của «tidak», hay gặp trong văn viết, thơ ca và câu cố định.'),
 ]),
],
quiz=[
 dict(title='Nghĩa nào của ter-?', items=[
  ('«terbaik»', 'nhất', ['vô ý', 'trạng thái'], 'ter- + tính từ = nhất.'),
  ('«terjatuh»', 'vô ý', ['nhất', 'có thể'], 'Bị ngã, không cố ý.'),
  ('«terletak»', 'trạng thái', ['vô ý', 'nhất'], 'Nằm ở, một trạng thái cố định.'),
  ('«tak terhitung»', 'có thể (phủ định)', ['nhất', 'vô ý'], 'Không thể đếm được.'),
 ]),
 dict(title='Chọn từ đúng', idw=True, items=[
  ('Pintunya ___. (Cửa đang mở)', 'terbuka', ['dibuka', 'membuka'], 'Trạng thái → ter-.'),
  ('Pintunya ___ oleh satpam. (Cửa được bảo vệ mở)', 'dibuka', ['terbuka', 'membuka'], 'Có người làm → di-.'),
  ('Saya ___ di kereta. (Tôi ngủ quên trên tàu)', 'tertidur', ['ditidur', 'bertidur'], 'Vô ý → ter-.'),
  ('Rumah ini ___ kayu. (Nhà làm bằng gỗ)', 'terbuat dari', ['dibuat oleh', 'membuat'], '«terbuat dari» = làm bằng.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Chuyện gì xảy ra?', 'Ví bị bỏ quên trên taxi.', ['Ví bị lấy trộm.', 'Ví rơi xuống đường.'], '«tertinggal di taksi».', 'Dompet saya tertinggal di taksi.'),
 ]),
]),

# ------------------------------------------------------------------ 28
dict(no=28, slug='danh-tu-hoa', title='Danh từ hoá: -an, pe-, pe-an, per-an', bg='Pe', level=B1, goal='tạo danh từ từ động từ',
lead='Từ một động từ, bạn có thể tạo ra danh từ chỉ kết quả («tulisan»), người làm («penulis»), quá trình («penulisan»). Đây là bộ phụ tố giúp bạn đọc báo.',
secs=[
 dict(h='-an: kết quả, đồ vật', b=[
  ('tbl', ['Căn từ', 'Danh từ', 'Nghĩa'], [
   ['makan (ăn)', 'makanan', 'thức ăn'], ['minum (uống)', 'minuman', 'đồ uống'], ['tulis (viết)', 'tulisan', 'bài viết, chữ viết'],
   ['jawab (trả lời)', 'jawaban', 'câu trả lời'], ['main (chơi)', 'mainan', 'đồ chơi'], ['pakai (mặc)', 'pakaian', 'quần áo'],
   ['bulan (tháng)', 'bulanan', 'hằng tháng'], ['hari (ngày)', 'harian', 'hằng ngày'],
  ]),
 ]),
 dict(h='pe-: người làm, dụng cụ', b=[
  ('p', '«pe-» biến âm **giống hệt «me-»**: «membaca» → «pembaca», «menulis» → «penulis», «menyanyi» → «penyanyi». Biết «me-» rồi thì đổi m thành p là xong.'),
  ('tbl', ['Động từ', 'Danh từ', 'Nghĩa'], [
   ['membaca', 'pembaca', 'người đọc, độc giả'], ['menjual', 'penjual', 'người bán'], ['membeli', 'pembeli', 'người mua'],
   ['menyanyi', 'penyanyi', 'ca sĩ'], ['mendengar', 'pendengar', 'thính giả'], ['menghapus (xoá)', 'penghapus', 'cục tẩy'],
   ['membuka (mở)', 'pembuka', 'cái mở; phần mở đầu'],
  ]),
  ('p', 'Với động từ «ber-», danh từ chỉ người thường dùng «pe-» không biến âm: «bertani» → «petani» (nông dân), «berdagang» → «pedagang» (thương nhân), «belajar» → «pelajar» (học sinh).'),
 ]),
 dict(h='pe-…-an: quá trình, sự việc (từ động từ me-)', b=[
  ('tbl', ['Động từ', 'Danh từ', 'Nghĩa'], [
   ['menulis', 'penulisan', 'việc viết'], ['membangun (xây)', 'pembangunan', 'sự xây dựng, phát triển'],
   ['mendidik (giáo dục)', 'pendidikan', 'giáo dục'], ['menjual', 'penjualan', 'việc bán, doanh số'],
   ['mengalami (trải qua)', 'pengalaman', 'kinh nghiệm, trải nghiệm'], ['memandang (nhìn)', 'pemandangan', 'phong cảnh'],
   ['terbang (bay)', 'penerbangan', 'chuyến bay'],
  ]),
 ]),
 dict(h='per-…-an: từ động từ ber-, hoặc nơi chốn', b=[
  ('tbl', ['Gốc', 'Danh từ', 'Nghĩa'], [
   ['berjalan (đi)', 'perjalanan', 'chuyến đi, hành trình'], ['bertemu (gặp)', 'pertemuan', 'cuộc gặp'],
   ['bertanya (hỏi)', 'pertanyaan', 'câu hỏi'], ['bertani (làm ruộng)', 'pertanian', 'nông nghiệp'],
   ['rumah (nhà)', 'perumahan', 'khu nhà ở'], ['kebun (vườn)', 'perkebunan', 'đồn điền'], ['pustaka (sách)', 'perpustakaan', 'thư viện'],
  ]),
  ('tip', 'Quy luật đại khái: động từ «me-» → «pe-…-an»; động từ «ber-» → «per-…-an». «menjual» → «penjualan», «bertanya» → «pertanyaan».'),
 ]),
],
quiz=[
 dict(title='Người làm là ai?', idw=True, items=[
  ('menjual (bán) → người bán', 'penjual', ['pejual', 'penjualan'], 'pen- giống men-.'),
  ('menyanyi (hát) → ca sĩ', 'penyanyi', ['pesanyi', 'nyanyian'], 'peny- giống meny-.'),
  ('membaca → độc giả', 'pembaca', ['pebaca', 'bacaan'], 'pem- giống mem-.'),
  ('bertani → nông dân', 'petani', ['pentani', 'pertanian'], 'Từ động từ ber- dùng pe- không biến âm.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«minuman»', 'đồ uống', ['người uống', 'việc uống'], '-an: kết quả, đồ vật.'),
  ('«pendidikan»', 'giáo dục', ['giáo viên', 'trường học'], 'pe-…-an: quá trình.'),
  ('«perjalanan»', 'chuyến đi', ['con đường', 'người đi'], 'per-…-an từ «berjalan».'),
  ('«pertanyaan»', 'câu hỏi', ['người hỏi', 'câu trả lời'], 'per-…-an từ «bertanya».'),
  ('«perpustakaan»', 'thư viện', ['nhà sách', 'quyển sách'], 'per-…-an + nơi chốn.'),
  ('«penghapus»', 'cục tẩy', ['việc xoá', 'người xoá'], 'pe- cũng chỉ dụng cụ.'),
 ]),
]),

# ------------------------------------------------------------------ 29
dict(no=29, slug='ke-an', title='ke-…-an: trừu tượng và “bị”', bg='Ke', level=B1, goal='hiểu ke-an trừu tượng và ke-an “bị”',
lead='«ke-…-an» có hai bộ mặt: biến tính từ thành danh từ trừu tượng («sehat» → «kesehatan», sức khoẻ), và diễn tả việc không may xảy ra với mình («hujan» → «kehujanan», bị mắc mưa).',
secs=[
 dict(h='1. Danh từ trừu tượng', b=[
  ('tbl', ['Gốc', 'Danh từ', 'Nghĩa'], [
   ['sehat (khoẻ)', 'kesehatan', 'sức khoẻ'], ['bersih (sạch)', 'kebersihan', 'sự sạch sẽ, vệ sinh'],
   ['indah (đẹp)', 'keindahan', 'vẻ đẹp'], ['bahagia (hạnh phúc)', 'kebahagiaan', 'niềm hạnh phúc'],
   ['merdeka (tự do)', 'kemerdekaan', 'độc lập'], ['aman (an toàn)', 'keamanan', 'an ninh'],
   ['budaya (văn hoá)', 'kebudayaan', 'nền văn hoá'], ['adil (công bằng)', 'keadilan', 'công lý'],
  ]),
  ('lines', [('Hari Kemerdekaan Indonesia adalah tanggal 17 Agustus.', 'Ngày Độc lập của Indonesia là 17 tháng 8.'), ('Jagalah kebersihan.', 'Hãy giữ gìn vệ sinh.')]),
  ('h3', 'Ở sân bay'),
  ('tbl', ['Biển', 'Nghĩa', 'Gốc'], [['Kedatangan', 'Ga đến', 'datang (đến)'], ['Keberangkatan', 'Ga đi', 'berangkat (khởi hành)']]),
 ]),
 dict(h='2. Bị ảnh hưởng (điều không mong muốn)', b=[
  ('p', 'Nghĩa này rất giống chữ “bị” trong tiếng Việt: chuyện xảy ra ngoài ý muốn.'),
  ('tbl', ['Gốc', 'ke-…-an', 'Nghĩa'], [
   ['hujan (mưa)', 'kehujanan', 'bị mắc mưa'], ['panas (nóng)', 'kepanasan', 'bị nóng'], ['dingin (lạnh)', 'kedinginan', 'bị lạnh'],
   ['malam (đêm)', 'kemalaman', 'bị muộn tới tối'], ['siang (trưa)', 'kesiangan', 'ngủ dậy muộn'], ['copet (kẻ móc túi)', 'kecopetan', 'bị móc túi'],
   ['hilang (mất)', 'kehilangan', 'bị mất'], ['tinggal (ở lại)', 'ketinggalan', 'bị lỡ, bỏ quên'],
  ]),
  ('lines', [('Saya kehujanan di jalan.', 'Tôi bị mắc mưa trên đường.'), ('Maaf, saya kesiangan!', 'Xin lỗi, tôi ngủ quên dậy muộn!'), ('Dia kehilangan dompet.', 'Anh ấy bị mất ví.'), ('Kami ketinggalan kereta.', 'Chúng tôi bị lỡ tàu.')]),
 ]),
 dict(h='3. Quá (khẩu ngữ)', b=[
  ('p', 'Với tính từ chỉ kích thước, giá cả, trong khẩu ngữ «ke-…-an» nghĩa là “quá”:'),
  ('words', [('kebesaran', 'rộng quá, to quá', '«Bajunya kebesaran.»'), ('kekecilan', 'chật quá'), ('kemahalan', 'đắt quá'), ('kemanisan', 'ngọt quá')]),
  ('note', '«kebesaran» còn có nghĩa văn viết là “sự vĩ đại, uy nghi”. Ngữ cảnh quyết định.'),
 ]),
 dict(h='4. Nơi chốn, cơ quan', b=[
  ('words', [('kedutaan', 'đại sứ quán', 'duta = sứ giả'), ('kelurahan', 'phường', 'lurah = trưởng phường'), ('kecamatan', 'quận, huyện', 'camat = quận trưởng'), ('kerajaan', 'vương quốc', 'raja = vua')]),
 ]),
],
quiz=[
 dict(title='Trừu tượng hay “bị”?', items=[
  ('«kesehatan»', 'sức khoẻ (trừu tượng)', ['bị khoẻ', 'bệnh viện'], 'Từ tính từ «sehat».'),
  ('«kehujanan»', 'bị mắc mưa', ['mùa mưa', 'nước mưa'], 'Chuyện không mong muốn.'),
  ('«kemerdekaan»', 'độc lập', ['tự do đi lại', 'người tự do'], 'Từ «merdeka».'),
  ('«kecopetan»', 'bị móc túi', ['kẻ móc túi', 'cái túi'], 'Từ «copet».'),
 ]),
 dict(title='Chọn từ đúng', idw=True, items=[
  ('Saya bangun jam sembilan. Saya ___! (dậy muộn)', 'kesiangan', ['kesiang', 'menyiang'], 'ke- + siang + -an.'),
  ('Dia ___ kunci. (bị mất chìa khoá)', 'kehilangan', ['menghilang', 'hilangan'], '«kehilangan» = bị mất.'),
  ('Ở sân bay, “ga đến” là:', 'Kedatangan', ['Keberangkatan', 'Pendatang'], 'Từ «datang».'),
  ('Bajunya ___. (Áo rộng quá)', 'kebesaran', ['terbesar', 'membesar'], 'Khẩu ngữ: ke-…-an = quá.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Chuyện gì xảy ra?', 'bị lỡ tàu', ['đi tàu', 'bỏ quên đồ trên tàu'], '«ketinggalan kereta».', 'Kami ketinggalan kereta.'),
 ]),
]),

# ------------------------------------------------------------------ 30
dict(no=30, slug='yang-va-lien-tu', title='yang và câu ghép', bg='Yang', level=B1, goal='viết câu dài với “mà”, “để”, “mặc dù”',
lead='«yang» là chữ “mà”, “người mà”, “cái mà” của tiếng Indonesia. Cùng với mười liên từ, nó giúp bạn nối những câu ngắn thành câu dài tự nhiên.',
secs=[
 dict(h='yang: “mà”, “người mà”, “cái mà”', b=[
  ('tbl', ['Câu', 'Nghĩa', 'Ghi chú'], [
   ['orang yang tinggal di sana', 'người (mà) sống ở đó', 'nối mệnh đề'],
   ['buku yang saya beli kemarin', 'quyển sách (mà) tôi mua hôm qua', ''],
   ['Saya mau yang merah.', 'Tôi muốn cái màu đỏ.', '«yang» thay cho danh từ'],
   ['Yang mana?', 'Cái nào?', ''],
   ['Dia yang bayar.', 'Chính anh ấy là người trả tiền.', 'nhấn mạnh'],
  ]),
  ('p', 'Với tính từ đơn, «yang» là tuỳ chọn: «rumah besar» và «rumah yang besar» đều là “ngôi nhà to”. Có «yang» thì nhấn mạnh hơn. Khi tính từ có thêm từ bổ nghĩa, nên dùng «yang»: «rumah yang sangat besar».'),
  ('tip', 'Tiếng Việt cũng thường bỏ “mà”: “quyển sách tôi mua hôm qua”. Nhưng tiếng Indonesia thì **không được bỏ** «yang» trong trường hợp này.'),
 ]),
 dict(h='Liên từ hay dùng', b=[
  ('tbl', ['Liên từ', 'Nghĩa', 'Ví dụ'], [
   ['karena / sebab', 'vì', '«Saya tidak datang karena sakit.»'],
   ['sehingga', 'đến nỗi, cho nên', '«Hujan deras sehingga jalan banjir.»'],
   ['supaya / agar', 'để, để cho', '«Belajar supaya pintar.»'],
   ['walaupun / meskipun', 'mặc dù', '«Walaupun lelah, dia tetap bekerja.»'],
   ['kalau / jika / apabila', 'nếu', '«Kalau hujan, kita di rumah saja.»'],
   ['sedangkan', 'trong khi (đó)', '«Saya suka kopi, sedangkan dia suka teh.»'],
   ['bahwa', 'rằng', '«Dia bilang bahwa dia sibuk.»'],
   ['sejak', 'từ khi', '«sejak tahun 2020»'],
   ['selama', 'trong suốt', '«selama tiga hari»'],
   ['sampai', 'cho đến khi', '«Tunggu sampai saya datang.»'],
   ['setelah / sesudah', 'sau khi', '«Setelah makan, kami pulang.»'],
  ]),
  ('note', '«tetap» (vẫn) hay đi với «walaupun»: «Walaupun mahal, saya tetap beli» (Mặc dù đắt, tôi vẫn mua). Giống “mặc dù… vẫn…” của tiếng Việt.'),
 ]),
 dict(k='Bài đọc', h='Kenapa saya belajar bahasa Indonesia', b=[
  ('read', 'Saya mulai belajar bahasa Indonesia sejak tahun lalu karena perusahaan saya membuka kantor di Jakarta. Walaupun tata bahasanya mudah, ada banyak imbuhan yang harus dihafal. Saya belajar setiap malam supaya bisa berbicara dengan rekan kerja. Teman saya yang tinggal di Surabaya bilang bahwa bahasa Indonesia saya sudah cukup bagus. Sekarang saya bisa membaca berita, sedangkan berbicara masih agak sulit. Kalau ada waktu, saya ingin belajar bahasa Jawa juga.',
   'Tôi bắt đầu học tiếng Indonesia từ năm ngoái vì công ty tôi mở văn phòng ở Jakarta. Mặc dù ngữ pháp dễ, có nhiều phụ tố phải học thuộc. Tôi học mỗi tối để có thể nói chuyện với đồng nghiệp. Người bạn sống ở Surabaya nói rằng tiếng Indonesia của tôi đã khá tốt. Bây giờ tôi đọc được tin tức, trong khi nói vẫn còn hơi khó. Nếu có thời gian, tôi muốn học cả tiếng Java nữa.'),
 ]),
],
quiz=[
 dict(title='Chọn liên từ', idw=True, items=[
  ('___ lelah, dia tetap bekerja. (Mặc dù mệt…)', 'Walaupun', ['Karena', 'Supaya'], '«walaupun» = mặc dù.'),
  ('Belajar ___ pintar. (Học để giỏi)', 'supaya', ['sehingga', 'sedangkan'], '«supaya» = để.'),
  ('Dia bilang ___ dia sibuk. (Anh ấy nói rằng…)', 'bahwa', ['yang', 'kalau'], '«bahwa» = rằng.'),
  ('___ hujan, kita di rumah saja. (Nếu mưa…)', 'Kalau', ['Sejak', 'Walaupun'], '«kalau» = nếu.'),
  ('Ini buku ___ saya beli kemarin.', 'yang', ['bahwa', 'karena'], '«yang» nối mệnh đề.'),
 ]),
 dict(title='Theo bài đọc', items=[
  ('Vì sao người viết học tiếng Indonesia?', 'vì công ty mở văn phòng ở Jakarta', ['vì có bạn ở Surabaya', 'vì muốn đọc báo'], '«karena perusahaan saya membuka kantor di Jakarta».'),
  ('Điều gì vẫn còn khó?', 'nói', ['đọc tin tức', 'ngữ pháp'], '«berbicara masih agak sulit».'),
  ('Người viết muốn học thêm gì?', 'tiếng Java', ['tiếng Anh', 'tiếng Bali'], '«bahasa Jawa».'),
 ]),
]),

# ------------------------------------------------------------------ 31
dict(no=31, slug='khau-ngu-jakarta', title='Khẩu ngữ Jakarta', bg='Gue', level=B1, goal='hiểu bạn bè nói chuyện, tin nhắn, phim',
lead='Sách giáo khoa dạy «saya», «tidak», «sudah». Ngoài phố Jakarta, bạn sẽ nghe «gue», «nggak», «udah». Bài này giúp bạn hiểu ngôn ngữ thật của phim ảnh và mạng xã hội.',
secs=[
 dict(h='Đại từ và từ rút gọn', b=[
  ('tbl', ['Khẩu ngữ', 'Chuẩn', 'Nghĩa'], [
   ['gue / gua', 'saya, aku', 'tôi, tao (gốc tiếng Phúc Kiến)'],
   ['lo / lu', 'kamu', 'bạn, mày'],
   ['nggak / gak', 'tidak', 'không'],
   ['udah', 'sudah', 'rồi'],
   ['belom', 'belum', 'chưa'],
   ['aja', 'saja', 'thôi, cứ'],
   ['emang', 'memang', 'đúng là, quả thật'],
   ['kayak', 'seperti', 'giống như'],
   ['gimana', 'bagaimana', 'thế nào'],
   ['bikin', 'membuat', 'làm ra'],
   ['kasih', 'memberi', 'cho'],
   ['cuma / doang', 'hanya', 'chỉ, thôi'],
  ]),
  ('note', '«gue» và «lo» chỉ dùng với bạn bè thân. Dùng với người lớn hay người lạ sẽ rất bất lịch sự, giống như xưng “tao, mày”.'),
 ]),
 dict(h='Trợ từ cuối câu: giống “nhé, mà, đi”', b=[
  ('p', 'Đây là phần người Việt sẽ thấy thú vị nhất: khẩu ngữ Jakarta có cả một bộ trợ từ cảm xúc, giống “nhé”, “mà”, “đi”, “cơ” của tiếng Việt.'),
  ('tbl', ['Trợ từ', 'Gần giống', 'Ví dụ'], [
   ['dong', '“đi mà”, “chứ”', '«Bantuin dong!» Giúp tớ đi mà!'],
   ['deh', '“nhé”, “thôi được”', '«Ya udah, deh.» Thôi được rồi.'],
   ['sih', '“thế”, “cơ”', '«Kenapa sih?» Sao thế?'],
   ['kok', '“sao lại”', '«Kok mahal?» Sao lại đắt thế?'],
   ['kan', '“mà”, “đúng không”', '«Gue udah bilang, kan?» Tớ nói rồi mà?'],
   ['yuk', '“đi nào”', '«Makan, yuk!» Đi ăn nào!'],
   ['nih / tuh', '“này / kia”', '«Ini nih orangnya.» Người đó đây này.'],
   ['lho / loh', '“đấy”, “đó nha”', '«Enak, lho!» Ngon lắm đấy!'],
  ]),
 ]),
 dict(h='Đuôi -in thay cho -kan, -i', b=[
  ('p', 'Trong khẩu ngữ, cả «-kan» và «-i» đều thành «-in», và «me-» thường bị bỏ:'),
  ('tbl', ['Khẩu ngữ', 'Chuẩn', 'Nghĩa'], [
   ['bikinin', 'membuatkan', 'làm cho (ai)'], ['beliin', 'membelikan', 'mua cho'], ['tungguin', 'menunggui', 'chờ (ai)'],
   ['bantuin', 'membantu', 'giúp'], ['matiin', 'matikan', 'tắt (đèn)'],
  ]),
 ]),
 dict(h='Từ lóng của giới trẻ', b=[
  ('words', [('mager', 'lười nhúc nhích', 'viết tắt của «malas gerak»'), ('baper', 'dễ xúc động, “tổn thương”', '«bawa perasaan»'), ('gabut', 'rảnh rỗi, chán'), ('santai', 'thư giãn, thoải mái'),
             ('asik / asyik', 'vui, hay ho'), ('kepo', 'tò mò, nhiều chuyện'), ('lebay', 'làm quá, phóng đại'), ('bucin', 'mê đắm người yêu', '«budak cinta»: nô lệ tình yêu'), ('santuy', 'thư thả', 'biến thể vui của «santai»')]),
 ]),
 dict(k='Hội thoại', h='Rủ nhau đi ăn', b=[
  ('dlg', [
   ('Andi', 'Eh, lo udah makan belom?', 'Ê, mày ăn chưa?'),
   ('Rina', 'Belom. Gue mager banget, nih.', 'Chưa. Tao lười nhúc nhích quá.'),
   ('Andi', 'Yuk, makan bakso di depan! Enak, lho.', 'Đi ăn bakso trước cửa đi! Ngon lắm đấy.'),
   ('Rina', 'Kok tiba-tiba ngajak? Lo yang traktir, kan?', 'Sao tự nhiên lại rủ? Mày bao, đúng không?'),
   ('Andi', 'Ya udah, deh. Gue traktir. Tapi cepetan, dong!', 'Thôi được rồi. Tao bao. Nhưng nhanh lên đi mà!'),
  ]),
  ('tip', '«ngajak» là khẩu ngữ của «mengajak» (rủ). «traktir» là “bao, khao”. «cepetan» là “nhanh lên”.'),
 ]),
],
quiz=[
 dict(title='Chuẩn là gì?', idw=True, items=[
  ('udah', 'sudah', ['belum', 'tidak'], ''),
  ('gimana', 'bagaimana', ['kenapa', 'di mana'], ''),
  ('bikin', 'membuat', ['membeli', 'memberi'], ''),
  ('beliin', 'membelikan', ['membeli', 'pembeli'], '-in = -kan.'),
  ('kayak', 'seperti', ['kalau', 'karena'], ''),
 ]),
 dict(title='Trợ từ nào?', idw=True, items=[
  ('Đi ăn nào! → Makan, ___!', 'yuk', ['kok', 'sih'], '«yuk» = đi nào.'),
  ('Sao lại đắt thế? → ___ mahal?', 'Kok', ['Yuk', 'Deh'], '«kok» = sao lại.'),
  ('Giúp tớ đi mà! → Bantuin ___!', 'dong', ['kok', 'kan'], '«dong» = đi mà.'),
  ('Ngon lắm đấy! → Enak, ___!', 'lho', ['kok', 'yuk'], '«lho» = đấy.'),
 ]),
 dict(title='Từ lóng', items=[
  ('«mager»', 'lười nhúc nhích', ['đói bụng', 'buồn ngủ'], '«malas gerak».'),
  ('«kepo»', 'tò mò', ['ngại ngùng', 'giận dỗi'], ''),
  ('Xưng «gue» với sếp được không?', 'Không, rất bất lịch sự', ['Được, rất thân thiện', 'Được nếu ở Jakarta'], 'Chỉ dùng với bạn thân.'),
 ]),
]),

# ------------------------------------------------------------------ 32
dict(no=32, slug='on-tap-phu-to', title='Ôn tập phụ tố', bg='Imbuhan', level=B1, goal='bóc phụ tố bất kỳ từ nào',
lead='Bài tổng kết chặng 3: một bảng tra nhanh tất cả phụ tố, một bài đọc dày đặc phụ tố, và trò chơi “đoán căn từ”.',
secs=[
 dict(h='Bảng tra nhanh', b=[
  ('tbl', ['Phụ tố', 'Nghĩa chính', 'Ví dụ (căn từ)'], [
   ['ber-', 'làm, có, mặc, đi bằng', '«bersepeda» (sepeda)'],
   ['me-', 'làm (chủ động)', '«menulis» (tulis)'],
   ['me-…-kan', 'làm cho; làm giùm', '«membersihkan» (bersih)'],
   ['me-…-i', 'hướng vào nơi, người', '«mendatangi» (datang)'],
   ['di-', 'bị, được', '«ditulis» (tulis)'],
   ['ter-', 'nhất; vô ý; trạng thái', '«terbaik», «tertidur», «terbuka»'],
   ['-an', 'kết quả, đồ vật', '«tulisan» (tulis)'],
   ['pe-', 'người làm, dụng cụ', '«penulis» (tulis)'],
   ['pe-…-an', 'quá trình', '«penulisan» (tulis)'],
   ['per-…-an', 'quá trình, nơi chốn', '«perjalanan» (jalan)'],
   ['ke-…-an', 'trừu tượng; bị', '«kesehatan» (sehat), «kehujanan» (hujan)'],
  ]),
 ]),
 dict(h='Một căn từ, mười từ', b=[
  ('p', 'Căn từ «jalan» (đường, đi) cho ra cả một họ từ:'),
  ('tbl', ['Từ', 'Nghĩa', ''], [
   ['berjalan', 'đi bộ', ''], ['jalan-jalan', 'đi dạo', ''], ['menjalankan', 'vận hành, thực hiện', ''], ['dijalankan', 'được thực hiện', ''],
   ['perjalanan', 'chuyến đi', ''], ['pejalan kaki', 'người đi bộ', ''], ['sejalan', 'cùng hướng, đồng quan điểm', ''],
  ]),
 ]),
 dict(k='Bài đọc', h='Pasar terapung di Banjarmasin', b=[
  ('read', 'Banjarmasin terkenal dengan pasar terapungnya. Setiap pagi, para pedagang berjualan di atas perahu kecil. Mereka menjual buah-buahan, sayur-mayur, dan makanan khas Kalimantan. Pembeli juga datang dengan perahu. Kegiatan ini sudah dilakukan sejak ratusan tahun yang lalu. Pemerintah daerah berusaha menjaga kebudayaan ini supaya tidak hilang. Bagi wisatawan, perjalanan ke pasar terapung adalah pengalaman yang tak terlupakan.',
   'Banjarmasin nổi tiếng với chợ nổi. Mỗi sáng, các thương lái buôn bán trên những chiếc thuyền nhỏ. Họ bán đủ loại trái cây, rau củ và đặc sản Kalimantan. Người mua cũng đến bằng thuyền. Hoạt động này đã diễn ra từ hàng trăm năm trước. Chính quyền địa phương cố gắng giữ gìn nét văn hoá này để nó không mất đi. Với du khách, chuyến đi tới chợ nổi là một trải nghiệm không thể nào quên.'),
  ('tip', 'Chợ nổi Banjarmasin rất giống chợ nổi Cái Răng ở Cần Thơ. Hãy thử gạch chân mọi từ có phụ tố trong đoạn trên: có khoảng mười lăm từ!'),
 ]),
],
quiz=[
 dict(title='Đoán căn từ', idw=True, items=[
  ('«terapung» (nổi)', 'apung', ['rapung', 'terapu'], 'ter- + apung.'),
  ('«pedagang»', 'dagang', ['pedag', 'edagang'], 'pe- + dagang.'),
  ('«dilakukan»', 'laku', ['lakukan', 'dilaku'], 'di- + laku + -kan.'),
  ('«pemerintah»', 'perintah', ['merintah', 'intah'], 'pe(m)- + perintah, chữ p rụng.'),
  ('«wisatawan»', 'wisata', ['wisat', 'satawan'], 'wisata + -wan (người).'),
  ('«menyampaikan»', 'sampai', ['nyampai', 'ampai'], 'meny + sampai + -kan, chữ s rụng.'),
  ('«kebudayaan»', 'budaya', ['budayaan', 'kebuda'], 'ke- + budaya + -an.'),
 ]),
 dict(title='Theo bài đọc', items=[
  ('Thương lái bán hàng ở đâu?', 'trên thuyền nhỏ', ['trong chợ', 'ven đường'], '«di atas perahu kecil».'),
  ('Hoạt động này có từ bao giờ?', 'hàng trăm năm trước', ['năm ngoái', 'mười năm trước'], '«sejak ratusan tahun yang lalu».'),
 ]),
 dict(title='Chọn dạng đúng', idw=True, items=[
  ('Tôi **bị mắc mưa**:', 'kehujanan', ['dihujan', 'terhujan'], 'ke-…-an: bị.'),
  ('Cửa **đang mở**:', 'terbuka', ['dibuka', 'pembuka'], 'ter-: trạng thái.'),
  ('**Người mua**:', 'pembeli', ['pembelian', 'membeli'], 'pe-: người làm.'),
  ('**Làm sạch** (động từ):', 'membersihkan', ['kebersihan', 'bersihan'], 'me-…-kan.'),
 ]),
]),
]
