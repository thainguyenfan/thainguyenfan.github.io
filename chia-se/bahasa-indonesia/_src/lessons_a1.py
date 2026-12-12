# Chặng 1 · A1 · Nền móng (bài 2–10)
A1 = 'A1 · Nền móng'

LESSONS = [
# ------------------------------------------------------------------ 2
dict(no=2, slug='chao-hoi', title='Chào hỏi và tạm biệt', bg='Hai', level=A1, goal='chào, cảm ơn, xin lỗi, tạm biệt',
lead='Người Indonesia chào nhau theo giờ trong ngày, giống như nói “chúc buổi sáng an lành”. Bài này dạy bạn đủ câu để mở đầu và kết thúc mọi cuộc trò chuyện.',
secs=[
 dict(h='Selamat: “an lành” theo từng buổi', b=[
  ('p', '«Selamat» nghĩa gốc là “bình an, an lành”. Ghép với tên buổi trong ngày là thành lời chào. Ranh giới giữa các buổi hơi khác thói quen của người Việt: **trưa** kéo dài tới khoảng 3 giờ chiều.'),
  ('tbl', ['Lời chào', 'Nghĩa', 'Dùng lúc'], [
   ['Selamat pagi', 'chào buổi sáng', 'từ sáng sớm tới khoảng 11 giờ'],
   ['Selamat siang', 'chào buổi trưa', 'khoảng 11 giờ tới 15 giờ'],
   ['Selamat sore', 'chào buổi chiều', 'khoảng 15 giờ tới lúc trời tối'],
   ['Selamat malam', 'chào buổi tối', 'sau khi trời tối; cũng dùng để chào tạm biệt buổi tối'],
  ]),
  ('p', 'Cùng khuôn «selamat» + từ, ta có nhiều lời chúc khác:'),
  ('words', [
   ('selamat datang', 'chào mừng', 'nghĩa đen: đến nơi bình an'),
   ('selamat makan', 'chúc ngon miệng', 'nói trước bữa ăn'),
   ('selamat tidur', 'chúc ngủ ngon', ''),
   ('selamat ulang tahun', 'chúc mừng sinh nhật', '«ulang tahun» = năm lặp lại'),
  ]),
  ('tip', 'Ngoài đời, người ta hay bỏ «selamat» cho gọn: «Pagi!», «Malam, Pak!». Giới trẻ thì chỉ nói «Halo!» hoặc «Hai!».'),
 ]),
 dict(h='Hỏi thăm: Apa kabar?', b=[
  ('p', '«Apa kabar?» nghĩa đen là “tin tức gì?”, tức là “Bạn khoẻ không?”. Câu trả lời quen thuộc nhất là «Baik» (tốt, khoẻ).'),
  ('tbl', ['Câu', 'Nghĩa', 'Ghi chú'], [
   ['Apa kabar?', 'Bạn khoẻ không?', 'dùng được với mọi người'],
   ['Baik.', 'Khoẻ.', 'câu trả lời ngắn nhất'],
   ['Kabar baik, terima kasih.', 'Khoẻ, cảm ơn.', 'lịch sự hơn'],
   ['Baik-baik saja.', 'Bình thường, vẫn ổn.', ''],
   ['Lumayan.', 'Tạm được.', ''],
   ['Bagaimana dengan Anda?', 'Còn bạn thì sao?', 'hỏi lại người kia'],
  ]),
 ]),
 dict(h='Cảm ơn, xin lỗi, xin phép', b=[
  ('words', [
   ('terima kasih', 'cảm ơn', 'thêm «banyak» thành “cảm ơn nhiều”'),
   ('sama-sama', 'không có gì', 'nghĩa đen: cùng nhau'),
   ('kembali', 'không có gì', 'trang trọng hơn, nghĩa đen: trả lại'),
   ('maaf', 'xin lỗi', 'khi mình làm sai'),
   ('permisi', 'xin phép, làm ơn cho qua', 'khi đi ngang qua, gọi người phục vụ, hoặc xin phép về'),
   ('tidak apa-apa', 'không sao đâu', 'đáp lại «maaf»'),
  ]),
  ('tip', '«Maaf» và «permisi» khác nhau như “xin lỗi” và “xin phép” trong tiếng Việt. Muốn len qua đám đông thì nói «Permisi», không nói «Maaf».'),
 ]),
 dict(h='Tạm biệt: ai đi, ai ở?', b=[
  ('p', 'Tiếng Indonesia có hai lời tạm biệt trang trọng, tuỳ bạn là người **đi** hay người **ở lại**:'),
  ('tbl', ['Câu', 'Ai nói', 'Nghĩa đen'], [
   ['Selamat jalan', 'người ở lại nói với người ra đi', 'đi đường bình an'],
   ['Selamat tinggal', 'người ra đi nói với người ở lại', 'ở lại bình an'],
   ['Sampai jumpa', 'ai cũng nói được', 'hẹn gặp lại'],
   ['Sampai besok', 'ai cũng nói được', 'hẹn mai gặp'],
   ['Dadah!', 'khẩu ngữ, thân mật', 'bai bai'],
  ]),
  ('tip', 'Nhớ theo hình ảnh: «jalan» là con đường, nên chúc người **lên đường**. «tinggal» là ở lại, nên chúc người **ở nhà**.'),
 ]),
 dict(k='Hội thoại', h='Gặp nhau buổi sáng', b=[
  ('dlg', [
   ('Budi', 'Selamat pagi, Lan!', 'Chào buổi sáng, Lan!'),
   ('Lan', 'Pagi, Budi! Apa kabar?', 'Chào Budi! Khoẻ không?'),
   ('Budi', 'Kabar baik. Bagaimana dengan kamu?', 'Khoẻ. Còn bạn thì sao?'),
   ('Lan', 'Baik-baik saja, terima kasih.', 'Vẫn ổn, cảm ơn.'),
   ('Budi', 'Maaf, saya harus pergi sekarang.', 'Xin lỗi, giờ mình phải đi rồi.'),
   ('Lan', 'Tidak apa-apa. Selamat jalan!', 'Không sao. Đi cẩn thận nhé!'),
   ('Budi', 'Sampai jumpa!', 'Hẹn gặp lại!'),
  ]),
 ]),
],
quiz=[
 dict(title='Chọn lời chào hợp với giờ', items=[
  ('8 giờ sáng, bạn gặp đồng nghiệp:', 'Selamat pagi', ['Selamat malam', 'Selamat sore'], 'Trước khoảng 11 giờ là «pagi».'),
  ('1 giờ chiều, bạn bước vào cửa hàng:', 'Selamat siang', ['Selamat pagi', 'Selamat sore'], '11 giờ tới 15 giờ là «siang», người Việt dễ nhầm sang «sore».'),
  ('4 giờ chiều, trời còn sáng:', 'Selamat sore', ['Selamat siang', 'Selamat malam'], 'Sau khoảng 15 giờ, trước khi trời tối là «sore».'),
  ('9 giờ tối, bạn chào trước khi về:', 'Selamat malam', ['Selamat tidur', 'Selamat sore'], '«Selamat malam» dùng cả khi gặp lẫn khi chia tay buổi tối.'),
 ]),
 dict(title='Đáp lại thế nào?', items=[
  ('Ai đó nói «Terima kasih!». Bạn đáp:', 'Sama-sama', ['Maaf', 'Permisi'], '«Sama-sama» hoặc «Kembali» là “không có gì”.'),
  ('Ai đó nói «Maaf!». Bạn đáp:', 'Tidak apa-apa', ['Sama-sama', 'Selamat jalan'], '«Tidak apa-apa» là “không sao đâu”.'),
  ('Bạn tiễn bạn ra sân bay. Bạn nói:', 'Selamat jalan', ['Selamat tinggal', 'Selamat datang'], 'Bạn ở lại, bạn kia đi, nên chúc «selamat jalan».'),
  ('Bạn muốn đi ngang qua một nhóm người đang đứng:', 'Permisi', ['Maaf', 'Terima kasih'], '«Permisi» là “xin phép, cho tôi qua”.'),
  ('«Apa kabar?» nghĩa là gì?', 'Bạn khoẻ không?', ['Bạn tên gì?', 'Bạn đi đâu?'], 'Nghĩa đen là “tin tức gì?”.'),
 ]),
 dict(title='Nghe và chọn', hint='Bấm nút loa để nghe.', idw=True, items=[
  ('Bạn nghe thấy gì?', 'Selamat sore', ['Selamat siang', 'Selamat malam'], 'Đó là «Selamat sore», chào buổi chiều.', 'Selamat sore'),
  ('Bạn nghe thấy gì?', 'Sampai jumpa', ['Sampai besok', 'Sama-sama'], '«Sampai jumpa»: hẹn gặp lại.', 'Sampai jumpa'),
  ('Bạn nghe thấy gì?', 'Selamat datang', ['Selamat tinggal', 'Selamat jalan'], '«Selamat datang»: chào mừng.', 'Selamat datang'),
 ]),
]),

# ------------------------------------------------------------------ 3
dict(no=3, slug='xung-ho', title='Xưng hô: tôi, bạn, ông, chị', bg='Aku', level=A1, goal='chọn đúng đại từ, nói “của tôi”',
lead='Giống tiếng Việt, người Indonesia hay gọi nhau bằng từ chỉ quan hệ như “ông”, “chị”, “em” thay cho “bạn”. Đây là bài người Việt thấy quen nhất.',
secs=[
 dict(h='Đại từ nhân xưng', b=[
  ('tbl', ['Đại từ', 'Nghĩa', 'Ghi chú'], [
   ['saya', 'tôi', 'lịch sự, dùng được ở mọi nơi'],
   ['aku', 'tôi, tớ, mình', 'thân mật, với bạn bè và người nhà'],
   ['Anda', 'ông, bà, anh, chị, bạn', 'lịch sự nhưng hơi xa cách, hay gặp trên biển hiệu, quảng cáo; luôn viết hoa'],
   ['kamu', 'bạn, cậu, em', 'thân mật, với người ngang hàng hoặc nhỏ hơn'],
   ['dia', 'anh ấy, cô ấy, nó', '**không phân biệt nam nữ**'],
   ['kami', 'chúng tôi', '**không gồm** người đang nghe'],
   ['kita', 'chúng ta', '**gồm cả** người đang nghe'],
   ['kalian', 'các bạn', 'thân mật'],
   ['mereka', 'họ', ''],
  ]),
  ('tip', '«kami» và «kita» khác nhau y như “chúng tôi” và “chúng ta” của tiếng Việt. Người Anh, người Mỹ hay nhầm hai chữ này, còn người Việt thì không.'),
 ]),
 dict(h='Gọi nhau bằng từ chỉ quan hệ', b=[
  ('p', 'Với người lạ, người lớn tuổi hơn hoặc có địa vị, người Indonesia dùng từ chỉ quan hệ làm đại từ “bạn”, giống như ta hỏi “Ông đi đâu ạ?”.'),
  ('tbl', ['Từ', 'Gọi ai', 'Dạng ngắn'], [
   ['Bapak', 'đàn ông lớn tuổi hơn, người có địa vị (ông, chú, anh, thầy)', 'Pak'],
   ['Ibu', 'phụ nữ lớn tuổi hơn, người có địa vị (bà, cô, chị)', 'Bu'],
   ['Mas', 'anh (gốc tiếng Java, hay dùng ở Jakarta)', ''],
   ['Mbak', 'chị (gốc tiếng Java), cũng dùng gọi cô phục vụ', ''],
   ['Kakak', 'anh hoặc chị', 'Kak'],
   ['Adik', 'em (trai hoặc gái)', 'Dik'],
  ]),
  ('lines', [
   ('Bapak mau ke mana?', 'Ông (anh) đi đâu ạ?'),
   ('Terima kasih, Bu.', 'Cảm ơn cô (chị).'),
   ('Mbak, minta air, ya.', 'Chị ơi, cho xin nước nhé.'),
  ]),
  ('tip', 'Khi không biết gọi là gì, gọi đàn ông là «Pak», phụ nữ là «Bu» thì luôn an toàn và lịch sự.'),
 ]),
 dict(h='“Của tôi”: chỉ cần đặt đại từ phía sau', b=[
  ('p', 'Giống tiếng Việt nói “nhà tôi”, “sách bạn”, tiếng Indonesia đặt người sở hữu **ngay sau** danh từ. Không cần chữ “của”.'),
  ('tbl', ['Cụm từ', 'Nghĩa', 'Dạng gắn liền'], [
   ['rumah saya', 'nhà tôi', ''],
   ['buku aku', 'sách tớ', 'bukuku'],
   ['nama kamu', 'tên bạn', 'namamu'],
   ['mobil dia', 'xe ô tô của anh ấy', 'mobilnya'],
   ['ibu Budi', 'mẹ của Budi', ''],
  ]),
  ('p', 'Ba đại từ có dạng gắn liền vào sau danh từ: «-ku» (của tớ), «-mu» (của bạn), «-nya» (của anh ấy/cô ấy). Dạng «-nya» gặp nhiều nhất, cũng dùng để chỉ “cái đó” đã nhắc tới.'),
  ('note', '**Chữ «punya»** cũng có nghĩa “của”: «Ini punya saya» là “Cái này của tôi”. Khi nói thường, người Jakarta hay dùng «punya».'),
 ]),
 dict(k='Hội thoại', h='Ngày đầu đi làm', b=[
  ('dlg', [
   ('Pak Hasan', 'Selamat pagi. Anda Lan, ya?', 'Chào buổi sáng. Cô là Lan phải không?'),
   ('Lan', 'Ya, Pak. Saya Lan. Bapak Pak Hasan?', 'Vâng ạ. Tôi là Lan. Ông là ông Hasan ạ?'),
   ('Pak Hasan', 'Betul. Ini Mbak Rina, teman kerja kita.', 'Đúng rồi. Đây là chị Rina, đồng nghiệp của chúng ta.'),
   ('Rina', 'Halo, Lan! Panggil aku Rina saja.', 'Chào Lan! Cứ gọi mình là Rina thôi.'),
   ('Lan', 'Halo, Rina. Itu meja kamu?', 'Chào Rina. Kia là bàn của bạn à?'),
   ('Rina', 'Bukan, itu meja Pak Hasan. Mejaku di sini.', 'Không, đó là bàn của ông Hasan. Bàn mình ở đây.'),
  ]),
  ('tip', 'Để ý: Lan nói chuyện với ông Hasan dùng «saya» và «Bapak»; còn với Rina, khi Rina đã mời gọi tên, hai người chuyển sang «aku» và «kamu».'),
 ]),
],
quiz=[
 dict(title='Chọn đại từ đúng', items=[
  ('Nói với sếp lớn tuổi, “tôi” nên là:', 'saya', ['aku', 'kamu'], '«saya» lịch sự, dùng ở công sở.'),
  ('Bạn và người nghe cùng đi ăn: “**Chúng ta** đi ăn nhé.”', 'kita', ['kami', 'mereka'], 'Có cả người nghe thì dùng «kita».'),
  ('Nói với người lạ: “**Chúng tôi** từ Việt Nam.”', 'kami', ['kita', 'kalian'], 'Người nghe không thuộc nhóm thì dùng «kami».'),
  ('«dia» có nghĩa là:', 'anh ấy hoặc cô ấy', ['chỉ anh ấy', 'chỉ cô ấy'], '«dia» không phân biệt nam nữ.'),
  ('Gọi một người đàn ông lớn tuổi lạ mặt:', 'Pak', ['Dik', 'Mbak'], '«Pak» (Bapak) luôn lịch sự với nam giới lớn tuổi.'),
 ]),
 dict(title='Dịch sang tiếng Indonesia', idw=True, items=[
  ('“nhà tôi”', 'rumah saya', ['saya rumah', 'rumah dari saya'], 'Người sở hữu đứng sau: «rumah saya».'),
  ('“tên bạn” (dạng gắn liền)', 'namamu', ['munama', 'namaku'], '«-mu» là “của bạn”; «-ku» là “của tớ”.'),
  ('“xe của anh ấy”', 'mobilnya', ['nyamobil', 'mobilku'], '«-nya» là “của anh ấy/cô ấy”.'),
 ]),
 dict(title='Nghe và chọn', idw=True, items=[
  ('Bạn nghe thấy gì?', 'mereka', ['kami', 'kalian'], '«mereka» nghĩa là “họ”.', 'mereka'),
  ('Bạn nghe thấy gì?', 'Terima kasih, Bu.', ['Terima kasih, Pak.', 'Terima kasih, Mbak.'], '«Bu» là dạng ngắn của «Ibu».', 'Terima kasih, Bu.'),
 ]),
]),

# ------------------------------------------------------------------ 4
dict(no=4, slug='cau-la-va-phu-dinh', title='Câu “là” và câu phủ định', bg='Ini', level=A1, goal='nói “tôi là…”, “không phải…”, “chưa…”',
lead='Câu đơn giản nhất của tiếng Indonesia không cần động từ “là”. Còn để nói “không”, bạn phải chọn giữa hai chữ «bukan» và «tidak».',
secs=[
 dict(h='Không cần chữ “là”', b=[
  ('p', 'Chỉ cần đặt hai danh từ cạnh nhau. Tiếng Việt cũng nói “Nhà đó to” mà không cần “là”, tiếng Indonesia còn đi xa hơn: bỏ luôn “là” trước danh từ.'),
  ('lines', [
   ('Saya guru.', 'Tôi (là) giáo viên.'),
   ('Dia dokter.', 'Cô ấy (là) bác sĩ.'),
   ('Rumah itu besar.', 'Ngôi nhà đó to.'),
   ('Kopi ini enak.', 'Cà phê này ngon.'),
  ]),
  ('p', 'Chữ «adalah» (là) vẫn tồn tại, nhưng chủ yếu dùng trong văn viết hoặc khi chủ ngữ dài:'),
  ('lines', [('Jakarta adalah ibu kota Indonesia.', 'Jakarta là thủ đô của Indonesia.')]),
 ]),
 dict(h='ini và itu: “này” và “kia”', b=[
  ('p', 'Vị trí của «ini» (này) và «itu» (đó, kia) đổi nghĩa câu, giống hệt tiếng Việt:'),
  ('tbl', ['Tiếng Indonesia', 'Nghĩa', 'Giống tiếng Việt'], [
   ['Ini buku.', 'Đây là sách.', '«ini» đứng đầu = “đây là”'],
   ['buku ini', 'quyển sách này', '«ini» đứng sau = “này”'],
   ['Itu kucing saya.', 'Kia là con mèo của tôi.', ''],
   ['kucing itu', 'con mèo đó', ''],
   ['Buku ini mahal.', 'Quyển sách này đắt.', ''],
  ]),
 ]),
 dict(h='bukan hay tidak?', b=[
  ('p', 'Đây là quy tắc quan trọng nhất của bài: **«bukan» phủ định danh từ**, **«tidak» phủ định động từ và tính từ**.'),
  ('tbl', ['Câu', 'Nghĩa', 'Vì sao'], [
   ['Saya bukan guru.', 'Tôi không phải giáo viên.', '«guru» là danh từ'],
   ['Itu bukan kopi.', 'Đó không phải cà phê.', '«kopi» là danh từ'],
   ['Saya tidak lapar.', 'Tôi không đói.', '«lapar» là tính từ'],
   ['Dia tidak makan daging.', 'Cô ấy không ăn thịt.', '«makan» là động từ'],
   ['Kopi ini tidak enak.', 'Cà phê này không ngon.', '«enak» là tính từ'],
  ]),
  ('tip', 'Nhớ theo tiếng Việt: chỗ nào nói được **“không phải”** thì dùng «bukan». Chỗ nào chỉ nói **“không”** thì dùng «tidak».'),
  ('h3', 'Khẩu ngữ: nggak, gak'),
  ('p', 'Khi nói chuyện thân mật, người Indonesia gần như luôn thay «tidak» bằng «nggak» hoặc «gak»: «Aku nggak lapar».'),
 ]),
 dict(h='belum: “chưa”, và đuôi “phải không?”', b=[
  ('p', '«belum» dùng y như “chưa”: việc chưa xảy ra nhưng có thể sẽ xảy ra. Câu trả lời cho «Sudah…?» (Đã… chưa?) là «Sudah» hoặc «Belum».'),
  ('dlg', [
   ('A', 'Sudah makan?', 'Ăn cơm chưa?'),
   ('B', 'Belum. Kamu?', 'Chưa. Còn bạn?'),
   ('A', 'Sudah.', 'Rồi.'),
  ]),
  ('p', 'Thêm «bukan?» hoặc dạng ngắn «kan?» vào cuối câu là thành câu hỏi “phải không?”:'),
  ('lines', [('Kamu orang Vietnam, bukan?', 'Bạn là người Việt Nam, phải không?'), ('Ini enak, kan?', 'Món này ngon, đúng không?')]),
 ]),
],
quiz=[
 dict(title='Điền bukan hay tidak?', idw=True, items=[
  ('Saya ___ dokter.', 'bukan', ['tidak'], '«dokter» là danh từ nên dùng «bukan».'),
  ('Rumah ini ___ besar.', 'tidak', ['bukan'], '«besar» là tính từ nên dùng «tidak».'),
  ('Dia ___ minum kopi.', 'tidak', ['bukan'], '«minum» (uống) là động từ nên dùng «tidak».'),
  ('Itu ___ kucing, itu anjing.', 'bukan', ['tidak'], '“Đó không phải mèo”, phủ định danh từ.'),
  ('Kami ___ lapar.', 'tidak', ['bukan'], '«lapar» (đói) là tính từ.'),
 ]),
 dict(title='Chọn nghĩa đúng', items=[
  ('«buku ini»', 'quyển sách này', ['đây là sách', 'sách của tôi'], '«ini» đứng sau danh từ là “này”.'),
  ('«Ini buku.»', 'Đây là sách.', ['quyển sách này', 'sách ở đây'], '«ini» đứng đầu câu là “đây là”.'),
  ('«Sudah makan?» – «Belum.»', 'Chưa ăn.', ['Không ăn.', 'Ăn rồi.'], '«belum» là “chưa”.'),
  ('«…, kan?» ở cuối câu nghĩa là:', 'phải không?', ['rồi', 'nhé'], '«kan» là dạng ngắn của «bukan».'),
 ]),
 dict(title='Nghe và chọn', idw=True, items=[
  ('Bạn nghe thấy gì?', 'Saya tidak lapar.', ['Saya bukan lapar.', 'Saya belum lapar.'], '«tidak» đi với tính từ «lapar».', 'Saya tidak lapar.'),
  ('Bạn nghe thấy gì?', 'Kopi ini enak.', ['Kopi itu enak.', 'Ini kopi enak.'], 'Cà phê này ngon.', 'Kopi ini enak.'),
 ]),
]),

# ------------------------------------------------------------------ 5
dict(no=5, slug='so-dem-va-tien', title='Số đếm và tiền rupiah', bg='123', level=A1, goal='đếm tới hàng triệu, đọc giá tiền',
lead='Đếm bằng tiếng Indonesia rất có quy luật: chỉ cần mười chữ số và bốn chữ «belas», «puluh», «ratus», «ribu». Tiền rupiah nhiều số không như tiền đồng, nên bạn sẽ thấy rất quen.',
secs=[
 dict(h='Từ 0 đến 10', b=[
  ('words', [
   ('nol', '0', 'cũng nói «kosong» khi đọc số điện thoại'),
   ('satu', '1'), ('dua', '2'), ('tiga', '3'), ('empat', '4', '', 'ơm-pat'), ('lima', '5'),
   ('enam', '6', '', 'ơ-nam'), ('tujuh', '7', 'h cuối thở nhẹ'), ('delapan', '8', '', 'đơ-la-pan'),
   ('sembilan', '9', '', 'xơm-bi-lan'), ('sepuluh', '10', '«se-» = một, «puluh» = chục', 'xơ-pu-luh'),
  ]),
 ]),
 dict(h='Bốn chữ để ghép mọi số', b=[
  ('tbl', ['Chữ', 'Nghĩa', 'Ví dụ'], [
   ['belas', 'mười… (11–19)', '«dua belas» = 12, «tujuh belas» = 17'],
   ['puluh', 'chục', '«dua puluh» = 20, «lima puluh» = 50'],
   ['ratus', 'trăm', '«tiga ratus» = 300'],
   ['ribu', 'nghìn', '«empat ribu» = 4.000'],
   ['juta', 'triệu', '«dua juta» = 2.000.000'],
  ]),
  ('p', 'Với “một”, thay «satu» bằng tiền tố «se-»: «sebelas» (11), «sepuluh» (10), «seratus» (100), «seribu» (1.000), «sejuta» hoặc «satu juta» (1.000.000).'),
  ('tbl', ['Số', 'Đọc', 'Ghép'], [
   ['sebelas', '11', 'se + belas'],
   ['dua puluh satu', '21', 'hai chục một'],
   ['tiga puluh lima', '35', 'ba chục năm'],
   ['seratus dua puluh', '120', 'một trăm hai chục'],
   ['dua ribu dua puluh enam', '2026', 'hai nghìn hai chục sáu'],
  ]),
  ('tip', 'Tiếng Indonesia không có những biến âm như “mốt”, “lăm”, “linh” của tiếng Việt: 21 là «dua puluh satu», 105 là «seratus lima». Cứ ghép thẳng là đúng.'),
 ]),
 dict(h='Tiền rupiah và giá cả', b=[
  ('p', 'Đơn vị tiền là **rupiah**, viết tắt **Rp**. Giống Việt Nam, người Indonesia dùng **dấu chấm** để tách hàng nghìn: Rp 25.000. Khi nói giá, người ta thường bỏ chữ “rupiah”.'),
  ('tbl', ['Giá', 'Viết', 'Nghĩa'], [
   ['lima ribu', 'Rp 5.000', 'năm nghìn'],
   ['lima belas ribu', 'Rp 15.000', 'mười lăm nghìn'],
   ['dua puluh lima ribu', 'Rp 25.000', 'hai mươi lăm nghìn'],
   ['seratus ribu', 'Rp 100.000', 'một trăm nghìn'],
   ['satu setengah juta', 'Rp 1.500.000', 'một triệu rưỡi'],
  ]),
  ('lines', [('Berapa harganya?', 'Giá bao nhiêu?'), ('Dua puluh ribu.', 'Hai mươi nghìn.'), ('Mahal sekali!', 'Đắt quá!'), ('Murah.', 'Rẻ.')]),
  ('note', 'Khẩu ngữ hay nói gọn: «gopek» (500), «goceng» (5.000), «ceban» (10.000). Đây là từ gốc tiếng Phúc Kiến của người Hoa ở Jakarta, nghe là hiểu, chưa cần dùng.'),
 ]),
 dict(h='Thứ tự: thứ nhất, thứ hai', b=[
  ('p', 'Thêm «ke-» trước số. Riêng “thứ nhất” có từ riêng là «pertama».'),
  ('words', [('pertama', 'thứ nhất'), ('kedua', 'thứ hai'), ('ketiga', 'thứ ba'), ('kesepuluh', 'thứ mười')]),
  ('lines', [('Ini kali pertama saya ke Bali.', 'Đây là lần đầu tiên tôi đến Bali.')]),
 ]),
],
quiz=[
 dict(title='Số này là bao nhiêu?', items=[
  ('«dua belas»', '12', ['20', '22'], '«belas» là 11–19: «dua belas» = 12.'),
  ('«empat puluh»', '40', ['14', '400'], '«puluh» là chục.'),
  ('«seratus lima»', '105', ['150', '1.005'], 'Ghép thẳng: một trăm + năm.'),
  ('«tujuh belas»', '17', ['70', '71'], '«tujuh belas» = 17. Ngày Quốc khánh Indonesia là 17 tháng 8.'),
  ('«lima belas ribu»', 'Rp 15.000', ['Rp 50.000', 'Rp 5.000'], 'mười lăm + nghìn.'),
 ]),
 dict(title='Viết bằng chữ', idw=True, items=[
  ('11', 'sebelas', ['satu belas', 'sepuluh satu'], '“Một” trong 11 dùng «se-»: «sebelas».'),
  ('1.000', 'seribu', ['satu ribu', 'seratus'], '«seribu» là cách nói chuẩn.'),
  ('25', 'dua puluh lima', ['dua lima puluh', 'lima dua puluh'], 'Chục trước, đơn vị sau.'),
 ]),
 dict(title='Nghe và chọn giá', items=[
  ('Giá bao nhiêu?', 'Rp 35.000', ['Rp 53.000', 'Rp 25.000'], '«tiga puluh lima ribu» = 35.000.', 'tiga puluh lima ribu'),
  ('Giá bao nhiêu?', 'Rp 8.000', ['Rp 18.000', 'Rp 80.000'], '«delapan ribu» = 8.000.', 'delapan ribu'),
  ('Giá bao nhiêu?', 'Rp 120.000', ['Rp 112.000', 'Rp 220.000'], '«seratus dua puluh ribu» = 120.000.', 'seratus dua puluh ribu'),
 ]),
]),

# ------------------------------------------------------------------ 6
dict(no=6, slug='tu-de-hoi', title='Hỏi: ai, gì, ở đâu, bao giờ', bg='?', level=A1, goal='đặt mọi loại câu hỏi',
lead='Từ để hỏi trong tiếng Indonesia có thể đứng ở cuối câu, đúng vị trí như trong tiếng Việt: «Kamu tinggal di mana?» là “Bạn sống ở đâu?”.',
secs=[
 dict(h='Mười từ để hỏi', b=[
  ('tbl', ['Từ', 'Nghĩa', 'Ví dụ'], [
   ['apa', 'gì, cái gì', '«Ini apa?» Đây là cái gì?'],
   ['siapa', 'ai', '«Dia siapa?» Cô ấy là ai?'],
   ['di mana', 'ở đâu', '«Toilet di mana?» Nhà vệ sinh ở đâu?'],
   ['ke mana', 'đi đâu', '«Mau ke mana?» Định đi đâu?'],
   ['dari mana', 'từ đâu', '«Dari mana?» Từ đâu (đến)?'],
   ['kapan', 'khi nào', '«Kapan kamu datang?» Khi nào bạn đến?'],
   ['mengapa / kenapa', 'tại sao', '«kenapa» là khẩu ngữ'],
   ['bagaimana', 'thế nào', '«Bagaimana rasanya?» Vị thế nào?'],
   ['berapa', 'bao nhiêu', '«Berapa orang?» Mấy người?'],
   ['yang mana', 'cái nào', '«Yang mana?» Cái nào?'],
  ]),
  ('tip', '«di», «ke», «dari» là “ở”, “đến”, “từ”. Ghép với «mana» (đâu) là ra ba câu hỏi về nơi chốn. Bài 14 sẽ học kỹ ba chữ này.'),
 ]),
 dict(h='Đặt từ để hỏi ở đâu?', b=[
  ('p', 'Bạn có thể giữ trật tự như tiếng Việt, để từ để hỏi ở cuối câu. Đây là cách nói tự nhiên nhất khi trò chuyện:'),
  ('lines', [
   ('Kamu tinggal di mana?', 'Bạn sống ở đâu?'),
   ('Kamu mau minum apa?', 'Bạn muốn uống gì?'),
   ('Kamu datang kapan?', 'Bạn đến khi nào?'),
  ]),
  ('p', 'Hoặc đưa lên đầu câu, trang trọng hơn một chút: «Di mana kamu tinggal?»'),
  ('note', '**Bẫy hỏi tên:** người Indonesia hỏi tên bằng «siapa» (ai), không phải «apa» (gì): «Nama kamu siapa?» hoặc «Siapa nama Anda?»'),
 ]),
 dict(h='Câu hỏi có/không', b=[
  ('p', 'Cách đơn giản nhất: giữ nguyên câu kể và **lên giọng ở cuối**. Trong văn viết hoặc khi muốn lịch sự, thêm «Apakah» ở đầu câu.'),
  ('tbl', ['Câu', 'Nghĩa', 'Ghi chú'], [
   ['Kamu lapar?', 'Bạn đói không?', 'lên giọng ở cuối'],
   ['Apakah Anda orang Vietnam?', 'Ông có phải người Việt Nam không?', 'trang trọng'],
   ['Ya, saya orang Vietnam.', 'Vâng, tôi là người Việt Nam.', ''],
   ['Bukan, saya orang Thailand.', 'Không phải, tôi là người Thái.', 'phủ định danh từ'],
   ['Tidak, saya tidak lapar.', 'Không, tôi không đói.', 'phủ định tính từ'],
  ]),
 ]),
 dict(k='Hội thoại', h='Làm quen trên xe buýt', b=[
  ('dlg', [
   ('Dewi', 'Permisi, kursi ini kosong?', 'Xin lỗi, ghế này trống không?'),
   ('Lan', 'Ya, silakan.', 'Vâng, mời bạn.'),
   ('Dewi', 'Terima kasih. Kamu dari mana?', 'Cảm ơn. Bạn từ đâu đến?'),
   ('Lan', 'Saya dari Vietnam. Nama kamu siapa?', 'Mình từ Việt Nam. Bạn tên gì?'),
   ('Dewi', 'Dewi. Kamu mau ke mana?', 'Dewi. Bạn định đi đâu?'),
   ('Lan', 'Ke Kota Tua. Berapa lama dari sini?', 'Đến Phố Cổ. Từ đây đi mất bao lâu?'),
   ('Dewi', 'Kira-kira tiga puluh menit.', 'Khoảng ba mươi phút.'),
  ]),
 ]),
],
quiz=[
 dict(title='Chọn từ để hỏi', idw=True, items=[
  ('Nama kamu ___? (Bạn tên gì?)', 'siapa', ['apa', 'mana'], 'Hỏi tên dùng «siapa».'),
  ('Kamu tinggal ___? (Bạn sống ở đâu?)', 'di mana', ['ke mana', 'dari mana'], '«di» = ở.'),
  ('Kamu mau ___? (Bạn định đi đâu?)', 'ke mana', ['di mana', 'dari mana'], '«ke» = đến, đi tới.'),
  ('Ini ___? (Đây là cái gì?)', 'apa', ['siapa', 'berapa'], '«apa» = cái gì.'),
  ('___ harganya? (Giá bao nhiêu?)', 'Berapa', ['Apa', 'Bagaimana'], '«berapa» = bao nhiêu.'),
  ('___ kamu datang? (Khi nào bạn đến?)', 'Kapan', ['Kenapa', 'Mana'], '«kapan» = khi nào.'),
 ]),
 dict(title='Trả lời đúng', items=[
  ('«Apakah Anda guru?» Bạn không phải giáo viên. Bạn đáp:', 'Bukan, saya bukan guru.', ['Tidak, saya tidak guru.', 'Belum, saya guru.'], '«guru» là danh từ nên dùng «bukan».'),
  ('«Kenapa» có nghĩa là:', 'tại sao', ['thế nào', 'khi nào'], '«kenapa» là khẩu ngữ của «mengapa».'),
 ]),
 dict(title='Nghe và chọn nghĩa', items=[
  ('Câu này hỏi gì?', 'Bạn từ đâu đến?', ['Bạn đi đâu?', 'Bạn sống ở đâu?'], '«Dari mana?»: từ đâu.', 'Kamu dari mana?'),
  ('Câu này hỏi gì?', 'Vị thế nào?', ['Giá bao nhiêu?', 'Cái nào?'], '«Bagaimana rasanya?»', 'Bagaimana rasanya?'),
 ]),
]),

# ------------------------------------------------------------------ 7
dict(no=7, slug='gia-dinh', title='Gia đình', bg='Ibu', level=A1, goal='kể về gia đình, hỏi tuổi',
lead='Từ chỉ người thân trong tiếng Indonesia gọn hơn tiếng Việt: «kakak» là anh hoặc chị, «adik» là em, không cần phân biệt nội ngoại.',
secs=[
 dict(h='Người trong nhà', b=[
  ('words', [
   ('keluarga', 'gia đình'), ('orang tua', 'bố mẹ', 'nghĩa đen: người già'),
   ('ayah', 'bố', 'cũng nói «bapak»; khẩu ngữ «papa»'), ('ibu', 'mẹ', 'khẩu ngữ «mama»'),
   ('kakak', 'anh, chị', 'người sinh trước mình'), ('adik', 'em', 'trai hoặc gái'),
   ('anak', 'con'), ('suami', 'chồng'), ('istri', 'vợ'),
   ('kakek', 'ông'), ('nenek', 'bà'), ('cucu', 'cháu (của ông bà)', '', 'chu-chu'),
   ('paman / om', 'chú, bác, cậu'), ('bibi / tante', 'cô, dì, thím, mợ'), ('sepupu', 'anh chị em họ'),
  ]),
  ('p', 'Muốn nói rõ giới tính thì thêm «laki-laki» (nam) hoặc «perempuan» (nữ):'),
  ('tbl', ['Từ', 'Nghĩa', ''], [
   ['kakak laki-laki', 'anh trai', ''], ['kakak perempuan', 'chị gái', ''],
   ['adik laki-laki', 'em trai', ''], ['adik perempuan', 'em gái', ''],
   ['anak laki-laki', 'con trai', ''], ['anak perempuan', 'con gái', ''],
  ]),
  ('tip', 'Giống “em” trong tiếng Việt, «adik» không phân biệt trai gái. Còn «kakak» thì gộp cả “anh” lẫn “chị” vào một chữ.'),
 ]),
 dict(h='punya và ada: “có”', b=[
  ('p', '«punya» là “có” theo nghĩa sở hữu. «ada» là “có” theo nghĩa tồn tại, “có ở đó”.'),
  ('lines', [
   ('Saya punya dua adik.', 'Tôi có hai đứa em.'),
   ('Dia punya satu anak perempuan.', 'Chị ấy có một con gái.'),
   ('Ada orang di rumah?', 'Có ai ở nhà không?'),
   ('Ayah saya tidak ada di rumah.', 'Bố tôi không có ở nhà.'),
  ]),
 ]),
 dict(h='Hỏi tuổi và chuyện vợ chồng', b=[
  ('p', 'Người Indonesia, cũng như người Việt, hay hỏi tuổi và hỏi đã lập gia đình chưa ngay từ lần gặp đầu. Đó là cách để biết nên xưng hô thế nào.'),
  ('tbl', ['Câu', 'Nghĩa', ''], [
   ['Umur kamu berapa?', 'Bạn bao nhiêu tuổi?', ''],
   ['Umur saya dua puluh delapan tahun.', 'Tôi 28 tuổi.', '«tahun» = năm'],
   ['Sudah menikah?', 'Đã lập gia đình chưa?', ''],
   ['Sudah. / Belum.', 'Rồi. / Chưa.', ''],
   ['Sudah punya anak?', 'Có con chưa?', ''],
  ]),
  ('tip', 'Trả lời «Belum» (chưa) lịch sự hơn «Tidak» (không). Giống tiếng Việt, “chưa” để ngỏ khả năng, nghe nhẹ nhàng hơn.'),
 ]),
 dict(k='Bài đọc', h='Keluarga Budi', b=[
  ('read', 'Nama saya Budi. Saya tinggal di Bandung bersama keluarga saya. Ayah saya bekerja di bank. Ibu saya guru. Saya punya satu kakak perempuan dan satu adik laki-laki. Kakak saya sudah menikah dan punya dua anak. Jadi orang tua saya sudah punya dua cucu! Kakek dan nenek saya tinggal di Yogyakarta.',
   'Tôi tên là Budi. Tôi sống ở Bandung cùng gia đình. Bố tôi làm ở ngân hàng. Mẹ tôi là giáo viên. Tôi có một chị gái và một em trai. Chị tôi đã lập gia đình và có hai con. Vậy là bố mẹ tôi đã có hai đứa cháu! Ông bà tôi sống ở Yogyakarta.'),
 ]),
],
quiz=[
 dict(title='Chọn nghĩa đúng', items=[
  ('«adik perempuan»', 'em gái', ['chị gái', 'em trai'], '«adik» = em, «perempuan» = nữ.'),
  ('«kakak laki-laki»', 'anh trai', ['em trai', 'chú'], '«kakak» = anh/chị, «laki-laki» = nam.'),
  ('«orang tua»', 'bố mẹ', ['người già', 'ông bà'], 'Nghĩa đen là “người già”, nhưng thường dùng để chỉ bố mẹ.'),
  ('«nenek»', 'bà', ['ông', 'mẹ'], '«kakek» là ông, «nenek» là bà.'),
  ('«istri»', 'vợ', ['chồng', 'con gái'], '«suami» là chồng.'),
 ]),
 dict(title='Theo bài đọc', items=[
  ('Mẹ của Budi làm nghề gì?', 'giáo viên', ['nhân viên ngân hàng', 'bác sĩ'], '«Ibu saya guru.»'),
  ('Budi có mấy anh chị em?', 'một chị gái, một em trai', ['hai em trai', 'một anh trai, một em gái'], '«satu kakak perempuan dan satu adik laki-laki»'),
  ('Ông bà Budi sống ở đâu?', 'Yogyakarta', ['Bandung', 'Jakarta'], '«Kakek dan nenek saya tinggal di Yogyakarta.»'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này bao nhiêu tuổi?', '35 tuổi', ['53 tuổi', '25 tuổi'], '«tiga puluh lima tahun».', 'Umur saya tiga puluh lima tahun.'),
  ('Người này nói gì?', 'Tôi có hai đứa em.', ['Tôi có hai anh chị.', 'Tôi có hai con.'], '«Saya punya dua adik.»', 'Saya punya dua adik.'),
 ]),
]),

# ------------------------------------------------------------------ 8
dict(no=8, slug='thoi-gian', title='Giờ, ngày, tháng và “đã, đang, sẽ”', bg='Jam', level=A1, goal='nói giờ, hẹn ngày, nói về quá khứ và tương lai',
lead='Động từ tiếng Indonesia không bao giờ đổi hình. Muốn nói quá khứ hay tương lai, bạn dùng «sudah», «sedang», «akan», y như “đã”, “đang”, “sẽ”.',
secs=[
 dict(h='Đã, đang, sẽ, chưa', b=[
  ('tbl', ['Từ', 'Nghĩa', 'Ví dụ'], [
   ['sudah', 'đã, rồi', '«Saya sudah makan.» Tôi ăn rồi.'],
   ['sedang', 'đang', '«Dia sedang tidur.» Nó đang ngủ.'],
   ['akan', 'sẽ', '«Kami akan pergi ke Bali.» Chúng tôi sẽ đi Bali.'],
   ['belum', 'chưa', '«Saya belum mandi.» Tôi chưa tắm.'],
   ['masih', 'vẫn còn', '«Dia masih kerja.» Anh ấy vẫn đang làm.'],
   ['pernah', 'đã từng', '«Pernah ke Vietnam?» Đã từng đến Việt Nam chưa?'],
  ]),
  ('tip', 'Nếu đã có từ chỉ thời gian như «kemarin» (hôm qua) thì không cần «sudah» nữa: «Kemarin saya ke pasar» là “Hôm qua tôi đi chợ”. Tiếng Việt cũng y như vậy.'),
  ('words', [('kemarin', 'hôm qua'), ('hari ini', 'hôm nay'), ('besok', 'ngày mai'), ('lusa', 'ngày kia'),
             ('sekarang', 'bây giờ'), ('tadi', 'lúc nãy'), ('nanti', 'lát nữa, sau này')]),
 ]),
 dict(h='Ngày trong tuần và tháng', b=[
  ('p', 'Tên các ngày phần lớn mượn từ tiếng Ả Rập, riêng Chủ nhật là «Minggu», từ tiếng Bồ Đào Nha. «Minggu» cũng có nghĩa là “tuần”.'),
  ('words', [('Senin', 'thứ Hai'), ('Selasa', 'thứ Ba'), ('Rabu', 'thứ Tư'), ('Kamis', 'thứ Năm'),
             ('Jumat', 'thứ Sáu', 'ngày người Hồi giáo đi lễ'), ('Sabtu', 'thứ Bảy'), ('Minggu', 'Chủ nhật; tuần')]),
  ('p', 'Tháng thì gần như tiếng Anh: «Januari», «Februari», «Maret», «April», «Mei», «Juni», «Juli», «Agustus», «September», «Oktober», «November», «Desember». Ngày viết theo thứ tự ngày, tháng, năm như Việt Nam.'),
  ('lines', [('Hari ini hari apa?', 'Hôm nay thứ mấy?'), ('Hari ini hari Jumat.', 'Hôm nay thứ Sáu.'),
             ('Tanggal berapa hari ini?', 'Hôm nay ngày bao nhiêu?'), ('Tanggal tujuh belas Agustus.', 'Ngày 17 tháng 8.')]),
 ]),
 dict(h='Nói giờ', b=[
  ('tbl', ['Câu', 'Giờ', 'Ghi chú'], [
   ['Jam berapa sekarang?', 'Bây giờ mấy giờ?', ''],
   ['jam tujuh', '7:00', ''],
   ['jam tujuh lewat sepuluh', '7:10', '«lewat» = quá'],
   ['jam tujuh lewat seperempat', '7:15', '«seperempat» = một phần tư'],
   ['setengah delapan', '7:30', '**rưỡi của giờ sau!**'],
   ['jam delapan kurang lima', '7:55', '«kurang» = kém'],
  ]),
  ('note', '**Bẫy giờ rưỡi:** «setengah delapan» nghĩa đen là “nửa (đường tới) tám giờ”, tức là **7 giờ 30**, không phải 8 giờ 30. Người Việt rất hay trễ hẹn một tiếng vì chỗ này!'),
  ('p', 'Thứ tự từ cũng quan trọng: «jam tiga» là **3 giờ** (thời điểm), còn «tiga jam» là **3 tiếng** (khoảng thời gian).'),
 ]),
],
quiz=[
 dict(title='Chọn từ đúng', idw=True, items=[
  ('Tôi **đang** ăn: Saya ___ makan.', 'sedang', ['sudah', 'akan'], '«sedang» = đang.'),
  ('Ngày mai tôi **sẽ** đi: Besok saya ___ pergi.', 'akan', ['sudah', 'belum'], '«akan» = sẽ.'),
  ('Bạn **đã từng** đến Bali chưa? ___ ke Bali?', 'Pernah', ['Sedang', 'Masih'], '«pernah» = đã từng.'),
  ('Tôi **chưa** tắm: Saya ___ mandi.', 'belum', ['tidak', 'sudah'], '«belum» = chưa.'),
 ]),
 dict(title='Mấy giờ?', items=[
  ('«setengah delapan»', '7:30', ['8:30', '8:15'], 'Nửa đường tới tám giờ, tức 7 giờ 30.'),
  ('«jam sembilan kurang sepuluh»', '8:50', ['9:10', '9:50'], 'Chín giờ kém mười.'),
  ('«jam dua lewat lima»', '2:05', ['1:55', '2:50'], 'Hai giờ quá năm phút.'),
  ('«tiga jam»', 'ba tiếng đồng hồ', ['ba giờ', 'giờ thứ ba'], 'Số đứng trước «jam» là khoảng thời gian.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Ngày nào?', 'thứ Năm', ['thứ Ba', 'Chủ nhật'], '«Kamis» = thứ Năm.', 'hari Kamis'),
  ('Khi nào?', 'ngày kia', ['hôm qua', 'ngày mai'], '«lusa» = ngày kia.', 'lusa'),
  ('Mấy giờ?', '10:30', ['11:30', '10:15'], '«setengah sebelas» = 10 giờ 30.', 'setengah sebelas'),
 ]),
]),

# ------------------------------------------------------------------ 9
dict(no=9, slug='luong-tu', title='Lượng từ: con, cái, tờ, miếng', bg='Se', level=A1, goal='đếm người, con vật, đồ vật',
lead='Giống tiếng Việt nói “một con mèo”, “hai tờ giấy”, tiếng Indonesia cũng có từ chỉ loại đi kèm số đếm. Tin vui: ít hơn tiếng Việt nhiều, và hay được lược bỏ khi nói.',
secs=[
 dict(h='Ba lượng từ chính', b=[
  ('tbl', ['Lượng từ', 'Dùng cho', 'Ví dụ'], [
   ['orang', 'người (như “người”)', '«seorang guru» một giáo viên, «dua orang» hai người'],
   ['ekor', 'con vật (nghĩa đen: cái đuôi)', '«seekor kucing» một con mèo, «tiga ekor ayam» ba con gà'],
   ['buah', 'đồ vật nói chung (nghĩa đen: quả)', '«sebuah rumah» một ngôi nhà, «dua buah buku» hai quyển sách'],
  ]),
  ('p', '“Một” dùng tiền tố «se-» gắn liền: «seorang», «seekor», «sebuah». Từ hai trở đi dùng số bình thường: «dua orang», «lima ekor».'),
  ('tip', '«ekor» là cái đuôi, nên dùng để đếm con vật, giống như ta đếm “đầu” gia súc. Còn «buah» là quả, đếm được gần như mọi đồ vật.'),
 ]),
 dict(h='Lượng từ theo hình dạng và đồ đựng', b=[
  ('tbl', ['Lượng từ', 'Nghĩa', 'Ví dụ'], [
   ['lembar', 'tờ, tấm', '«selembar kertas» một tờ giấy'],
   ['biji / butir', 'hạt, quả nhỏ', '«dua butir telur» hai quả trứng'],
   ['potong', 'miếng, khúc', '«sepotong kue» một miếng bánh'],
   ['batang', 'cây, que (vật dài)', '«sebatang rokok» một điếu thuốc'],
   ['gelas', 'cốc, ly', '«segelas air» một ly nước'],
   ['cangkir', 'tách', '«secangkir kopi» một tách cà phê'],
   ['piring', 'đĩa', '«dua piring nasi goreng» hai đĩa cơm chiên'],
   ['botol', 'chai', '«sebotol air» một chai nước'],
   ['bungkus', 'gói', '«sebungkus rokok» một gói thuốc'],
  ]),
  ('lines', [('Saya mau dua gelas es teh.', 'Tôi muốn hai ly trà đá.'), ('Minta sepiring nasi, ya.', 'Cho xin một đĩa cơm nhé.')]),
 ]),
 dict(h='Khi nào được bỏ lượng từ?', b=[
  ('p', 'Khi nói nhanh, người Indonesia thường bỏ lượng từ, chỉ giữ số: «dua kopi» (hai cà phê), «tiga anak» (ba đứa con). Bạn dùng hay không đều được hiểu. Riêng «seorang» và «sebuah» rất hay gặp trong văn viết.'),
  ('h3', 'Từ chỉ số lượng không xác định'),
  ('words', [('beberapa', 'vài, một số'), ('banyak', 'nhiều'), ('sedikit', 'một ít'), ('semua', 'tất cả'), ('setiap', 'mỗi'), ('para', 'các, những (chỉ người)')]),
  ('lines', [('Ada banyak orang di sini.', 'Ở đây có nhiều người.'), ('Setiap hari saya minum kopi.', 'Mỗi ngày tôi đều uống cà phê.'), ('Para tamu sudah datang.', 'Các vị khách đã đến.')]),
  ('tip', 'Sau «banyak», «beberapa», «semua» hay một con số, danh từ **không** lặp lại: «banyak orang», không phải «banyak orang-orang». Lặp từ để chỉ số nhiều sẽ học ở Bài 18.'),
 ]),
],
quiz=[
 dict(title='Chọn lượng từ', idw=True, items=[
  ('se___ kucing (một con mèo)', 'ekor', ['orang', 'buah'], 'Con vật dùng «ekor».'),
  ('se___ dokter (một bác sĩ)', 'orang', ['ekor', 'lembar'], 'Người dùng «orang».'),
  ('se___ rumah (một ngôi nhà)', 'buah', ['ekor', 'potong'], 'Đồ vật dùng «buah».'),
  ('se___ kertas (một tờ giấy)', 'lembar', ['butir', 'buah'], 'Tờ giấy dùng «lembar».'),
  ('dua ___ telur (hai quả trứng)', 'butir', ['lembar', 'ekor'], 'Trứng dùng «butir».'),
  ('se___ kopi (một tách cà phê)', 'cangkir', ['piring', 'potong'], '«cangkir» = tách.'),
 ]),
 dict(title='Chọn nghĩa', items=[
  ('«beberapa orang»', 'vài người', ['nhiều người', 'mọi người'], '«beberapa» = vài.'),
  ('«setiap hari»', 'mỗi ngày', ['vài ngày', 'cả ngày'], '«setiap» = mỗi.'),
  ('Câu nào đúng?', 'banyak orang', ['banyak orang-orang', 'banyak seorang'], 'Sau «banyak» không lặp danh từ.'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này gọi gì?', 'hai ly trà đá', ['một ly trà đá', 'hai tách cà phê'], '«dua gelas es teh»', 'Saya mau dua gelas es teh.'),
  ('Người này nói gì?', 'ba con gà', ['ba quả trứng', 'ba đĩa cơm'], '«tiga ekor ayam»', 'tiga ekor ayam'),
 ]),
]),

# ------------------------------------------------------------------ 10
dict(no=10, slug='on-tap-tu-gioi-thieu', title='Ôn tập: tự giới thiệu', bg='Saya', level=A1, goal='tự giới thiệu trong một phút',
lead='Kết thúc chặng 1, bạn đã có đủ vốn để giới thiệu tên, quê, nghề, tuổi, gia đình và sở thích. Bài này ghép tất cả lại thành một bài nói hoàn chỉnh.',
secs=[
 dict(h='Khung tự giới thiệu', b=[
  ('p', 'Học thuộc khung này, thay thông tin của bạn vào là xong:'),
  ('tbl', ['Câu', 'Nghĩa', 'Thay bằng'], [
   ['Perkenalkan, nama saya Lan.', 'Xin tự giới thiệu, tôi tên là Lan.', 'tên bạn'],
   ['Saya berasal dari Vietnam.', 'Tôi đến từ Việt Nam.', '«berasal dari» = có gốc từ'],
   ['Saya tinggal di Hanoi.', 'Tôi sống ở Hà Nội.', 'thành phố'],
   ['Saya bekerja sebagai guru.', 'Tôi làm giáo viên.', 'nghề nghiệp'],
   ['Umur saya dua puluh delapan tahun.', 'Tôi 28 tuổi.', 'tuổi'],
   ['Saya belum menikah.', 'Tôi chưa lập gia đình.', '«sudah menikah»'],
   ['Saya suka minum kopi dan membaca.', 'Tôi thích uống cà phê và đọc sách.', 'sở thích'],
   ['Senang berkenalan dengan Anda.', 'Rất vui được làm quen.', ''],
  ]),
 ]),
 dict(h='Nghề nghiệp và câu “cứu nguy”', b=[
  ('words', [('guru', 'giáo viên'), ('dokter', 'bác sĩ'), ('mahasiswa', 'sinh viên'), ('karyawan', 'nhân viên văn phòng'),
             ('insinyur', 'kỹ sư'), ('pedagang', 'người buôn bán'), ('ibu rumah tangga', 'nội trợ'), ('pelajar', 'học sinh')]),
  ('p', 'Mấy câu này giúp bạn khi chưa nghe kịp:'),
  ('lines', [
   ('Maaf, saya belum lancar berbahasa Indonesia.', 'Xin lỗi, tôi nói tiếng Indonesia chưa thạo.'),
   ('Bisa bicara pelan-pelan?', 'Bạn nói chậm được không?'),
   ('Tolong ulangi.', 'Làm ơn nhắc lại.'),
   ('Apa artinya?', 'Nghĩa là gì?'),
   ('Bahasa Indonesianya apa?', 'Tiếng Indonesia gọi là gì?'),
  ]),
 ]),
 dict(k='Hội thoại', h='Làm quen ở quán cà phê', b=[
  ('dlg', [
   ('Putri', 'Halo! Boleh duduk di sini?', 'Chào bạn! Mình ngồi đây được không?'),
   ('Lan', 'Boleh, silakan.', 'Được, mời bạn.'),
   ('Putri', 'Kamu bukan orang Indonesia, ya?', 'Bạn không phải người Indonesia nhỉ?'),
   ('Lan', 'Bukan. Saya orang Vietnam. Nama saya Lan.', 'Không. Mình là người Việt Nam. Mình tên là Lan.'),
   ('Putri', 'Saya Putri. Bahasa Indonesia kamu bagus!', 'Mình là Putri. Tiếng Indonesia của bạn hay đấy!'),
   ('Lan', 'Terima kasih, tapi saya masih belajar.', 'Cảm ơn, nhưng mình vẫn đang học.'),
   ('Putri', 'Kamu kerja di Jakarta?', 'Bạn làm việc ở Jakarta à?'),
   ('Lan', 'Ya, saya guru bahasa Inggris. Kamu?', 'Ừ, mình là giáo viên tiếng Anh. Còn bạn?'),
   ('Putri', 'Saya mahasiswa. Senang berkenalan, Lan!', 'Mình là sinh viên. Rất vui được làm quen, Lan!'),
  ]),
 ]),
 dict(k='Bài đọc', h='Giới thiệu của Minh', b=[
  ('read', 'Halo, semuanya! Perkenalkan, nama saya Minh. Saya berasal dari Vietnam, dari kota Da Nang. Sekarang saya tinggal di Surabaya. Saya bekerja sebagai insinyur di sebuah perusahaan Jepang. Umur saya tiga puluh dua tahun. Saya sudah menikah dan punya seorang anak laki-laki. Setiap hari Minggu, kami pergi ke pantai. Saya sedang belajar bahasa Indonesia, tapi saya belum lancar. Terima kasih!',
   'Xin chào mọi người! Xin tự giới thiệu, tôi tên là Minh. Tôi đến từ Việt Nam, từ thành phố Đà Nẵng. Bây giờ tôi sống ở Surabaya. Tôi làm kỹ sư ở một công ty Nhật Bản. Tôi 32 tuổi. Tôi đã lập gia đình và có một con trai. Mỗi Chủ nhật, chúng tôi đi biển. Tôi đang học tiếng Indonesia nhưng chưa thạo. Cảm ơn!'),
  ('tip', 'Thử tự đọc to đoạn trên, rồi viết một đoạn của riêng bạn theo đúng khung đó. Đây là bài tập quan trọng nhất của chặng 1.'),
 ]),
],
quiz=[
 dict(title='Theo bài đọc', items=[
  ('Minh sống ở đâu?', 'Surabaya', ['Đà Nẵng', 'Jakarta'], '«Sekarang saya tinggal di Surabaya.»'),
  ('Minh làm nghề gì?', 'kỹ sư', ['giáo viên', 'sinh viên'], '«bekerja sebagai insinyur»'),
  ('Minh có mấy con?', 'một con trai', ['hai con trai', 'chưa có con'], '«seorang anak laki-laki»'),
  ('Chủ nhật gia đình Minh làm gì?', 'đi biển', ['đi chợ', 'đi làm'], '«pergi ke pantai»'),
 ]),
 dict(title='Ôn chặng 1', idw=True, items=[
  ('“Rất vui được làm quen”', 'Senang berkenalan', ['Selamat datang', 'Sama-sama'], 'Câu kết khi làm quen.'),
  ('Saya ___ orang Thailand. (Tôi không phải người Thái)', 'bukan', ['tidak', 'belum'], 'Phủ định danh từ dùng «bukan».'),
  ('Nama kamu ___?', 'siapa', ['apa', 'berapa'], 'Hỏi tên dùng «siapa».'),
  ('7 giờ 30 là:', 'setengah delapan', ['setengah tujuh', 'jam tujuh tiga puluh'], 'Rưỡi của giờ sau.'),
  ('“Chúng ta” (có người nghe):', 'kita', ['kami', 'kalian'], '«kita» gồm cả người nghe.'),
  ('se___ anjing (một con chó)', 'ekor', ['orang', 'buah'], 'Con vật dùng «ekor».'),
 ]),
 dict(title='Nghe và chọn', items=[
  ('Người này nhờ gì?', 'nói chậm lại', ['nhắc lại', 'dịch nghĩa'], '«pelan-pelan» = chậm rãi.', 'Bisa bicara pelan-pelan?'),
  ('Người này làm nghề gì?', 'sinh viên', ['học sinh', 'giáo viên'], '«mahasiswa» = sinh viên.', 'Saya mahasiswa.'),
 ]),
]),
]
