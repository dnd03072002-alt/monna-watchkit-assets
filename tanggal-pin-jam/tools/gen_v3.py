import os, shutil, html
from PIL import Image
import numpy as np
J='/home/claude/jam/out/'; V2='/home/claude/v2/'; G='/home/claude/v2/gen/'
def prep(lang,out):
    os.makedirs(out+'/img',exist_ok=True)
    cp=lambda src,dst: shutil.copy(src,out+'/img/'+dst)
    for n in ['step1','step2','step3','step4','real2','real3','hero_real','dalam_beg','ok1','ok2','no1','no2','no3']:
        cp(V2+'img/'+n+'.jpg',n+'.jpg')
    for n in ['tn_p1','tn_p2','tn_p3','tn_p4','tn_p5','haicach','springbar','gonnhe']:
        cp(G+n+'_'+lang+'.jpg',n+'.jpg')
    cp(V2+('img/sebelum_selepas.jpg' if lang=='ms' else 'vi/img/truoc_sau.jpg'),'ba.jpg')
    cp(J+'isi_kotak_'+lang+'.jpg','isi.jpg')
    cp('/home/claude/v3/img/hero_cut.png','hero_cut.png')
    for n in ['hep','rong','kim2']: cp(J+n+'.jpg',n+'.jpg')

T={
'ms':dict(lang='ms',title='Alat Tanggal Pin Tali Jam | MONNA STORE',note='PRATONTON BM · gaya halaman 02mck · ghi chú vàng nhạt = ghi chú biên tập',
 barp='RM39/1 Set',bars='Set 2 · Pos PERCUMA',barb='TEMPAH SEKARANG',
 script='Senang saja!',h1=['TAK PERLU KE KEDAI EMAS','BUKA MATA RANTAI JAM','SENDIRI DI RUMAH'],h1s=['Satu set, semua kerja tali jam','Tolak pin / Buang mata rantai / Pasang semula'],
 trust=[('COD','Bayar semasa terima'),('2–5 hari','Penghantaran seluruh Malaysia'),('Panggilan','Pengesahan sebelum hantar')],
 ba_h='JAM BARU, TALI TERLALU LONGGAR?',ba_s='Buang mata rantai berlebihan, terus muat elok',
 cmp_h='LARAS TALI JAM TANPA KE KEDAI',cmp_s='Selesaikan masalah tali jam longgar',cmp_a='Set alat ini',cmp_b='Cara lama',
 cmp_ok=['Tepat, tali tak calar','Siap dalam beberapa minit','Beli sekali, guna berulang','Buat bila-bila masa'],
 cmp_no=['Ke kedai: bayar upah setiap kali','Kena tunggu, kadang tinggal jam','Guna jarum/paku: tali calar','Pin susah keluar'],
 pf_h=['TAPAK BOLEH NAIK TURUN','JARUM TERUS KENA LUBANG PIN'],pf_s='Putar roda, tapak sama paras dengan pin',
 ft_h='CIRI-CIRI UTAMA',ft_s='Direka untuk kerja tali jam yang kemas',
 kim_h='JARUM GANTI 2 PANJANG',kim_s='Pilih ikut lebar tali jam',kim_a=('Tali biasa','Guna jarum pendek'),kim_b=('Tali lebar','Guna jarum panjang'),
 hc_h=['2 CARA TOLAK PIN','IKUT JENIS TALI'],hc_s='Tali biasa guna alat, tali lebar guna tukul',
 st_h='LANGKAH PENGGUNAAN',st_s='4 langkah mudah, sama macam dalam video',
 steps=['Letak tali, pusing pemegang','Ketuk sedikit (tali lebar)','Tarik pin, buang mata rantai','Pasang semula pin'],
 rs_h=['MATA RANTAI DIBUANG','JAM TERUS MUAT'],rs_s='Semua dengan alat dalam satu set',
 sb_h=['BONUS ALAT SPRING BAR','TUKAR TALI DENGAN MUDAH'],sb_s='Hujung V tukar tali, hujung O buka mata rantai',
 gn_h=['KECIL, RINGAN','SENTIASA SEDIA'],gn_s='Simpan dalam laci, guna bila perlu',
 fit_h='JAM ANDA SESUAI TAK?',fit_s='Tengok sisi mata rantai',fit_ok='Pin tolak, spring bar',fit_no='Tali / lug berskru',fit_tip='Ada anak panah: boleh guna. Ada kepala skru: tidak sesuai.',
 isi_h=['SET PRODUK LENGKAP','AKSESORI LENGKAP DAN JELAS'],isi_list=['1 alat tanggal pin','3 penumbuk pin','9 jarum ganti','1 tukul 2 kepala','1 kain lap','1 buku panduan'],
 real_h='GAMBAR SEBENAR PRODUK',real_s='Semasa digunakan dan seperti yang diterima',
 cta_h='JANGAN LEPASKAN PELUANG!',cta_s='Pilih set anda, bayar semasa terima',
 pk=[('Set 1','RM39','+ pos RM5 / RM10'),('Set 2','RM65','Pos PERCUMA')],pk_tag='PALING JIMAT',
 ed_price='Ghi chú: giá đang là đề xuất, bạn chưa chốt.',
 form_h='TEMPAH SEKARANG',f_pk='Pilih pakej',f_name='Nama',f_name_ph='Nama penuh',f_phone='No. telefon',f_state='Negeri',f_state_ph='Pilih negeri',f_addr='Alamat penghantaran',f_addr_ph='No. rumah, jalan, taman, bandar',f_pc='Poskod',f_btn='HANTAR TEMPAHAN',
 f_pk_opts=['Set 1 · RM39 + pos RM5 / RM10','Set 2 · RM65 · pos PERCUMA'],
 j_h='SEBELUM HANTAR TEMPAHAN',j=['Pastikan maklumat anda diisi dengan <b>lengkap dan tepat</b>.','Pesanan akan dihantar dalam <b>2–5 hari bekerja</b> (bergantung pada kawasan/lokasi anda).','<b>Nota:</b> Penghantaran ke <b>kawasan Malaysia Timur (Sabah &amp; Sarawak)</b> mungkin mengambil masa yang lebih lama.'],
 cm_h='Komen pembeli',cm_ed='Ghi chú: khu bình luận theo kiểu trang 02mck. Chỉ điền bình luận/đánh giá THẬT của khách. Gửi mình ảnh chụp để thay.',cm_ph='Ulasan pembeli sebenar akan diletakkan di sini',cm_name='Nama pembeli',cm_like='Suka · Balas',
 faq_h='SOALAN LAZIM',faq=[('Susah tak nak guna?','Tidak. Ikut 4 langkah di atas, sama seperti dalam video.'),('Boleh guna untuk semua jam?','Untuk tali besi dengan pin tolak dan spring bar biasa. Tidak sesuai untuk tali atau lug yang guna skru.'),('Kalau jarum bengkok atau patah?','Set ini ada 9 jarum ganti dalam 2 panjang.'),('Bila saya bayar?','Bayar semasa terima barang (COD). Kami hubungi anda dahulu untuk sahkan tempahan.'),('Berapa lama sampai?','2–5 hari bekerja. Sabah &amp; Sarawak mungkin lebih lama.')],
 ft=dict(web='Laman web',addr='Alamat',mail='E-mel',cs='KHIDMAT PELANGGAN',links=['Dasar Pemulangan &amp; Penghantaran','Dasar Privasi','Terma Penggunaan','Hubungi Kami'],copy='©2023 Hak cipta terpelihara · takagarden'),
 dock=('PROMO','Set 2 · RM65','Pos PERCUMA seluruh Malaysia','TEMPAH ›')),
'vi':dict(lang='vi',title='Dụng cụ tháo chốt dây đồng hồ | MONNA STORE',note='BẢN TIẾNG VIỆT · bố cục theo trang 02mck · ghi chú vàng nhạt = ghi chú biên tập',
 barp='RM39/1 Bộ',bars='Bộ 2 · Miễn phí ship',barb='ĐẶT HÀNG NGAY',
 script='Dễ thôi!',h1=['KHỎI RA TIỆM VÀNG','TỰ THÁO MẮT DÂY ĐỒNG HỒ','NGAY TẠI NHÀ'],h1s=['Một bộ, làm được mọi việc với dây đồng hồ','Đẩy chốt / Bỏ mắt dây / Lắp lại'],
 trust=[('COD','Nhận hàng rồi trả tiền'),('2–5 ngày','Giao toàn Malaysia'),('Gọi xác nhận','Trước khi gửi hàng')],
 ba_h='ĐỒNG HỒ MỚI, DÂY QUÁ RỘNG?',ba_s='Bỏ bớt mắt dây thừa, đeo vừa khít ngay',
 cmp_h='CHỈNH DÂY ĐỒNG HỒ KHÔNG CẦN RA TIỆM',cmp_s='Giải quyết dứt điểm chuyện dây rộng',cmp_a='Bộ dụng cụ này',cmp_b='Cách cũ',
 cmp_ok=['Chính xác, không trầy dây','Vài phút là xong','Mua một lần, dùng nhiều lần','Làm lúc nào cũng được'],
 cmp_no=['Ra tiệm: mất tiền công mỗi lần','Phải chờ, có khi gửi lại','Dùng kim/đinh: trầy dây','Chốt khó ra'],
 pf_h=['BÀN KẸP NÂNG HẠ ĐƯỢC','KIM VÀO ĐÚNG LỖ CHỐT'],pf_s='Xoay bánh xe, bàn kẹp ngang lỗ chốt',
 ft_h='TÍNH NĂNG NỔI BẬT',ft_s='Thiết kế cho việc chỉnh dây gọn gàng',
 kim_h='KIM THAY 2 ĐỘ DÀI',kim_s='Chọn theo bản rộng của dây',kim_a=('Dây bản thường','Dùng kim ngắn'),kim_b=('Dây bản rộng','Dùng kim dài'),
 hc_h=['2 CÁCH ĐẨY CHỐT','THEO TỪNG LOẠI DÂY'],hc_s='Dây thường dùng dụng cụ, dây bản rộng dùng búa',
 st_h='CÁC BƯỚC SỬ DỤNG',st_s='4 bước đơn giản, giống trong video',
 steps=['Đặt dây, vặn tay cầm','Gõ nhẹ (dây bản rộng)','Rút chốt, bỏ mắt dây','Lắp lại chốt'],
 rs_h=['MẮT DÂY ĐÃ BỎ','ĐỒNG HỒ VỪA KHÍT'],rs_s='Tất cả chỉ với một bộ dụng cụ',
 sb_h=['KÈM DỤNG CỤ CHỐT LÒ XO','THAY DÂY DỄ DÀNG'],sb_s='Đầu chữ V thay dây, đầu chữ O tháo mắt dây',
 gn_h=['NHỎ GỌN, NHẸ','LÚC NÀO CŨNG SẴN'],gn_s='Cất trong ngăn kéo, cần là có',
 fit_h='ĐỒNG HỒ CỦA BẠN DÙNG ĐƯỢC KHÔNG?',fit_s='Nhìn cạnh mắt dây',fit_ok='Chốt đẩy, chốt lò xo',fit_no='Dây / càng bắt vít',fit_tip='Có mũi tên: dùng được. Có đầu vít: không dùng được.',
 isi_h=['BỘ SẢN PHẨM ĐẦY ĐỦ','PHỤ KIỆN RÕ RÀNG'],isi_list=['1 dụng cụ tháo chốt','3 đột chốt','9 kim thay','1 búa 2 đầu','1 khăn lau','1 sách hướng dẫn'],
 real_h='ẢNH THẬT SẢN PHẨM',real_s='Khi sử dụng và khi nhận hàng',
 cta_h='ĐỪNG BỎ LỠ!',cta_s='Chọn bộ của bạn, nhận hàng rồi trả tiền',
 pk=[('Bộ 1','RM39','+ ship RM5 / RM10'),('Bộ 2','RM65','Miễn phí ship')],pk_tag='TIẾT KIỆM NHẤT',
 ed_price='Ghi chú: giá đang là đề xuất, bạn chưa chốt.',
 form_h='ĐẶT HÀNG NGAY',f_pk='Chọn gói',f_name='Họ tên',f_name_ph='Họ và tên',f_phone='Số điện thoại',f_state='Bang',f_state_ph='Chọn bang',f_addr='Địa chỉ nhận hàng',f_addr_ph='Số nhà, đường, khu, thành phố',f_pc='Mã bưu chính',f_btn='GỬI ĐƠN HÀNG',
 f_pk_opts=['Bộ 1 · RM39 + ship RM5 / RM10','Bộ 2 · RM65 · miễn phí ship'],
 j_h='TRƯỚC KHI GỬI ĐƠN',j=['Vui lòng điền thông tin <b>đầy đủ và chính xác</b>.','Đơn hàng sẽ được giao trong <b>2–5 ngày làm việc</b> (tuỳ khu vực/địa chỉ của bạn).','<b>Lưu ý:</b> Giao hàng tới <b>khu vực Đông Malaysia (Sabah &amp; Sarawak)</b> có thể lâu hơn.'],
 cm_h='Bình luận của khách',cm_ed='Ghi chú: khu bình luận theo kiểu trang 02mck. Chỉ điền bình luận/đánh giá THẬT của khách. Gửi mình ảnh chụp để thay.',cm_ph='Bình luận thật của khách sẽ đặt ở đây',cm_name='Tên khách',cm_like='Thích · Phản hồi',
 faq_h='CÂU HỎI THƯỜNG GẶP',faq=[('Dùng có khó không?','Không. Làm theo 4 bước ở trên, giống trong video.'),('Dùng được cho mọi đồng hồ?','Dùng cho dây kim loại chốt đẩy và chốt lò xo thường. Không dùng cho dây hoặc càng bắt vít.'),('Kim cong hoặc gãy thì sao?','Bộ có sẵn 9 kim thay, 2 độ dài.'),('Khi nào tôi trả tiền?','Nhận hàng rồi mới trả (COD). Chúng tôi gọi xác nhận đơn trước.'),('Bao lâu thì nhận được?','2–5 ngày làm việc. Sabah &amp; Sarawak có thể lâu hơn.')],
 ft=dict(web='Trang web',addr='Địa chỉ',mail='Email',cs='CHĂM SÓC KHÁCH HÀNG',links=['Chính sách đổi trả &amp; giao hàng','Chính sách bảo mật','Điều khoản sử dụng','Liên hệ'],copy='©2023 Bảo lưu mọi quyền · takagarden'),
 dock=('ƯU ĐÃI','Bộ 2 · RM65','Miễn phí ship toàn Malaysia','ĐẶT HÀNG ›')),
}
STATES=['Johor','Kedah','Kelantan','Melaka','Negeri Sembilan','Pahang','Penang','Perak','Perlis','Sabah','Sarawak','Selangor','Terengganu','Wp Kuala Lumpur','Wp Labuan','Wp Putrajaya']
IC={'cash':'<svg viewBox="0 0 24 24"><rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/></svg>',
'truck':'<svg viewBox="0 0 24 24"><path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7z"/><circle cx="6.5" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/></svg>',
'phone':'<svg viewBox="0 0 24 24"><path d="M6.5 3.5l3 .5 1.5 4-2 1.5a11 11 0 0 0 5.5 5.5l1.5-2 4 1.5.5 3c0 1-1 2-2 2C10 19.5 4.5 14 4.5 5.5c0-1 1-2 2-2z"/></svg>'}
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#000;color:#fff;font-size:16px;line-height:1.5}
.page{max-width:420px;margin:0 auto;background:#000;overflow:hidden}
.os{font-family:"Oswald","Be Vietnam Pro",sans-serif}
.note{background:#fff3cd;color:#664d03;font-size:12.5px;font-weight:700;text-align:center;padding:6px 10px}
.ed{display:inline-block;background:#fff3cd;color:#664d03;border:1px dashed #b08900;font-size:12px;font-weight:700;padding:3px 8px;border-radius:6px;margin:6px 0}
.top{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;background:#000;padding:8px 12px;border-bottom:1px solid #1c1c1c}
.lg{width:44px;height:44px;border-radius:50%;background:#fff;color:#111;display:flex;align-items:center;justify-content:center;font:700 10px "Oswald";letter-spacing:.5px;flex:none}
.tp{flex:1;text-align:center;line-height:1.15}
.tp b{display:block;font:700 21px "Oswald"}
.tp i{font-size:12.5px;font-weight:800;color:#ffb347}
.tb{flex:none;background:#e5251d;color:#fff;text-decoration:none;font-weight:800;font-size:13.5px;padding:11px 12px;border-radius:8px}
.p{position:relative;padding:30px 18px 24px;background:radial-gradient(120% 70% at 50% 0%,#26262b 0%,#0b0b0d 60%,#000 100%)}
.p.alt{background:linear-gradient(180deg,#121214,#050505)}
.p.l{text-align:left}.p.c{text-align:center}.p.r{text-align:right}
.p h2{font:600 31px/1.12 "Oswald";text-transform:uppercase;letter-spacing:.3px}
.p h2 span{display:block}
.p h2 .ac{color:#ff9a1f}
.p .s{font:400 19px/1.35 "Oswald";color:#d9d9d9;margin-top:8px}
.rule{height:3px;width:62%;background:#fff;margin:12px 0}
.p.c .rule{margin:12px auto}.p.r .rule{margin-left:auto}
.fr{display:block;width:100%;height:auto;border-radius:16px;margin-top:18px;border:1px solid #2b2b2f;box-shadow:0 18px 40px rgba(0,0,0,.6)}
.cap{font:400 14px/1.35 "Oswald";color:#bdbdbd;margin-top:10px}
.hero{padding:26px 18px 0;background:radial-gradient(90% 60% at 70% 70%,rgba(255,140,0,.28),transparent 70%),linear-gradient(180deg,#1b1b1f,#000)}
.scr{font:700 34px "Dancing Script",cursive;color:#fff;transform:rotate(-4deg);display:inline-block}
.hero h1{font:500 38px/1.12 "Oswald";text-transform:uppercase;margin-top:6px}
.hero h1 span{display:block}
.hero h1 .ac{color:#ff9a1f}
.hero .rule{width:72%}
.hero .s{font:400 17px/1.5 "Oswald";color:#e0e0e0}
.hero img{display:block;width:108%;margin:6px -4% 0;filter:drop-shadow(0 20px 30px rgba(0,0,0,.8))}
.trust{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;padding:18px 10px 24px;background:#000;border-top:1px solid #1c1c1c}
.trust div{text-align:center}
.trust svg{width:34px;height:34px;fill:none;stroke:#fff;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}
.trust b{display:block;font:600 15px "Oswald";margin-top:4px}
.trust span{display:block;font-size:11.5px;color:#aaa;line-height:1.3}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px;text-align:left}
.cc{border-radius:14px;padding:10px;background:#141416;border:1px solid #2b2b2f}
.cc.good{border:2px solid #c98a3c;background:linear-gradient(180deg,#2a2118,#141416)}
.cc img{display:block;width:100%;height:120px;object-fit:cover;border-radius:10px}
.cc .nm{font:600 16px "Oswald";margin:8px 0 6px;text-align:center}
.cc.bad .nm{color:#999}
.cc p{font-size:12.5px;line-height:1.35;margin-bottom:6px;display:flex;gap:6px}
.cc p i{font-style:normal;flex:none}
.cc.bad p{color:#aaa}
.ph{height:120px;border-radius:10px;background:#222;display:flex;align-items:center;justify-content:center;filter:grayscale(1)}
.ph img{height:100%;width:100%;object-fit:cover;opacity:.45}
.t4{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
.t4 img{display:block;width:100%;height:auto;border-radius:14px;border:1px solid #2b2b2f}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
.duo div{background:#141416;border:1px solid #2b2b2f;border-radius:14px;overflow:hidden}
.duo img{display:block;width:100%;height:150px;object-fit:cover}
.duo b{display:block;font:600 16px "Oswald";padding:8px 10px 0}
.duo span{display:block;font-size:12.5px;color:#aaa;padding:0 10px 10px}
.kimrow{display:flex;align-items:center;gap:12px;margin-top:10px;background:#141416;border:1px solid #2b2b2f;border-radius:14px;overflow:hidden;text-align:left}
.kimrow img{width:110px;height:100px;object-fit:cover;flex:none}
.kimrow p{font:400 15px/1.4 "Oswald";color:#ddd;padding-right:10px}
.steps{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.stp{background:#141416;border:1px solid #2b2b2f;border-radius:14px;overflow:hidden;position:relative}
.stp img{display:block;width:100%;aspect-ratio:1/1;object-fit:cover;background:#fff}
.stp .n{position:absolute;top:8px;left:8px;width:30px;height:30px;border-radius:50%;background:#ff9a1f;color:#000;font:700 16px "Oswald";display:flex;align-items:center;justify-content:center}
.stp p{font:400 14.5px/1.3 "Oswald";padding:9px 8px 11px;text-align:center}
.fit{display:grid;grid-template-columns:repeat(5,1fr);gap:5px;margin-top:18px}
.fit div{position:relative;border-radius:10px;overflow:hidden}
.fit img{display:block;width:100%;height:80px;object-fit:cover}
.fit span{position:absolute;top:4px;left:4px;width:20px;height:20px;border-radius:50%;font-size:12px;font-weight:900;display:flex;align-items:center;justify-content:center}
.y{background:#16a34a}.x{background:#e5251d}
.fitl{display:grid;grid-template-columns:2fr 3fr;gap:5px;margin-top:6px;font:500 13px "Oswald";text-align:center}
.fitl p{border-radius:8px;padding:4px}
.isi{display:block;width:100%;height:auto;border-radius:16px;margin-top:18px;background:#fff}
.il{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;margin-top:14px;text-align:left}
.il p{font:400 15px "Oswald";display:flex;gap:8px;align-items:center}
.il p:before{content:"✓";width:20px;height:20px;border-radius:50%;background:#ff9a1f;color:#000;font-size:12px;font-weight:900;display:flex;align-items:center;justify-content:center;flex:none}
.real{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin-top:18px}
.real img{display:block;width:100%;height:150px;object-fit:cover;border-radius:10px}
.cta{background:linear-gradient(180deg,#000,#1a0c00 60%,#000);padding:34px 16px 30px;text-align:center}
.cta h2{font:700 34px/1.1 "Oswald";color:#ff9a1f}
.cta .s{font:400 18px "Oswald";color:#ddd;margin-top:6px}
.pk{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px}
.pk a{position:relative;display:block;text-decoration:none;color:#fff;background:#141416;border:1px solid #333;border-radius:16px;padding:18px 8px 14px}
.pk a.best{border:2px solid #ff9a1f;background:linear-gradient(180deg,#2a1a08,#141416)}
.pk .q{font:500 17px "Oswald"}
.pk .pr{display:block;font:700 38px/1.1 "Oswald";color:#ff9a1f;margin:4px 0}
.pk .sh{font-size:13px;color:#ccc}
.pk .tg{position:absolute;top:-11px;left:50%;transform:translateX(-50%);background:#e5251d;font-size:11px;font-weight:800;padding:2px 10px;border-radius:999px;white-space:nowrap}
.big{display:block;margin-top:20px;background:#e5251d;color:#fff;text-decoration:none;font:600 22px "Oswald";letter-spacing:.5px;padding:15px;border-radius:12px;box-shadow:0 0 0 4px rgba(229,37,29,.25)}
.form{background:#000;padding:30px 14px 10px}
.form h2{font:700 30px "Oswald";text-align:center;margin-bottom:14px}
.of{background:#111;border:1px solid #2b2b2f;border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:6px}
.of label,.of .lb{font-size:14px;font-weight:700;color:#ddd;margin-top:4px}
.pkr{display:flex;align-items:center;gap:8px;border:1px solid #3a3a3e;border-radius:10px;padding:10px;font-size:14.5px!important;color:#fff!important;margin-top:0!important}
.pkr input{width:18px;height:18px;accent-color:#ff9a1f;flex:none}
.of input[type=text],.of input[type=tel],.of select{width:100%;font:500 15.5px "Be Vietnam Pro",Arial,sans-serif;color:#fff;background:#1c1c1f;border:1px solid #3a3a3e;border-radius:10px;padding:11px 10px;outline:0}
.sb{margin-top:12px;width:100%;border:0;background:#e5251d;color:#fff;font:600 21px "Oswald";letter-spacing:.5px;padding:14px;border-radius:12px;cursor:pointer}
.janji{padding:14px 14px 30px;background:#000}
.jb{border:1px solid #2b2b2f;border-left:4px solid #ff9a1f;border-radius:14px;padding:14px 14px 4px;background:#0e0e10}
.jt{font:600 14px "Oswald";letter-spacing:1px;color:#ff9a1f;margin-bottom:10px}
.jr{display:flex;gap:10px;margin-bottom:10px;font-size:14px;color:#ccc;line-height:1.5}
.jr i{flex:none;font-style:normal;width:24px;height:24px;border-radius:50%;background:#2b2b2f;color:#fff;font-size:12px;font-weight:800;text-align:center;line-height:24px}
.jr i.w{background:#e5251d}
.jr b{color:#fff}
.cm{background:#fff;color:#1c1e21;padding:16px 14px 20px}
.cmh{display:flex;justify-content:space-between;font-size:15px;font-weight:700;border-bottom:1px solid #dadde1;padding-bottom:10px;margin-bottom:12px}
.cmh span{font-weight:500;color:#65676b;font-size:13px}
.ci{display:flex;gap:10px;margin-bottom:14px}
.av{flex:none;width:40px;height:40px;border-radius:50%;background:#e4e6eb}
.bub{background:#f0f2f5;border-radius:16px;padding:8px 12px;flex:1}
.bub b{font-size:13.5px}
.bub p{font-size:14px;color:#65676b;font-style:italic;margin-top:2px}
.bub .shot{height:90px;border:2px dashed #c9ccd1;border-radius:10px;margin-top:6px;display:flex;align-items:center;justify-content:center;font-size:12px;color:#8a8d91}
.lk{font-size:12px;color:#65676b;margin:4px 0 0 12px;font-weight:600}
.faq{background:#0b0b0d;padding:26px 16px}
.faq h2{font:600 26px "Oswald";margin-bottom:12px}
.faq details{border-bottom:1px solid #2b2b2f;padding:13px 2px}
.faq summary{font-weight:700;font-size:15.5px;cursor:pointer}
.faq details p{font-size:14.5px;color:#bbb;margin-top:6px}
.foot{background:#000;color:#bdbdbd;padding:26px 20px 110px;font-size:14px;line-height:1.65;border-top:1px solid #1c1c1c}
.foot .bn{font:700 24px "Oswald";color:#fff;margin-bottom:12px}
.foot .bn span{color:#ff9a1f}
.foot p{margin-bottom:6px}.foot b{color:#fff}.foot a{color:#ffb347;text-decoration:none}
.fh{margin-top:16px;padding-top:14px;border-top:1px solid #222;font:600 13.5px "Oswald";letter-spacing:1px;color:#fff}
.cp{margin-top:16px;padding-top:12px;border-top:1px solid #222;font-size:12px;color:#777;text-align:center}
.dock{position:fixed;left:50%;bottom:0;width:100%;max-width:420px;margin-left:-210px;padding:0 8px 8px;z-index:60}
.dk{display:flex;align-items:center;gap:10px;background:#141416;border:1px solid #333;border-top:3px solid #ff9a1f;border-radius:16px;padding:7px;box-shadow:0 10px 30px rgba(0,0,0,.6)}
.dk img{width:46px;height:46px;border-radius:10px;object-fit:contain;background:#222;flex:none}
.dm{flex:1;min-width:0}
.dt{display:inline-block;background:#e5251d;font-size:10px;font-weight:800;letter-spacing:1px;padding:1px 7px;border-radius:999px}
.db{font:600 16px/1.2 "Oswald";white-space:nowrap}
.ds{font-size:12px;color:#bbb;white-space:nowrap}
.dbt{flex:none;text-decoration:none;background:#e5251d;color:#fff;font:600 16px "Oswald";padding:12px 14px;border-radius:12px}
@media (max-width:420px){.dock{left:0;margin-left:0}}'''
def h2(lines,ac_last=True):
    out=[]
    for i,l in enumerate(lines):
        out.append('<span%s>%s</span>'%(' class="ac"' if (ac_last and i==len(lines)-1 and len(lines)>1) else '',l))
    return '<h2>'+''.join(out)+'</h2>'
def build(lang,out):
    t=T[lang]; e=lambda x:x
    S=[]
    S.append('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>'%(t['lang'],t['title']))
    S.append('<meta name="claude:search" content="%s">'%('Preview of a dark, poster-style mobile landing page for a watch strap pin remover kit, with sticky price bar, big uppercase headlines over product images, comparison cards, steps grid, package cards, order form and comment area.'))
    S.append('<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Be+Vietnam+Pro:wght@400;500;700;800&family=Dancing+Script:wght@700&display=swap" rel="stylesheet"><style>%s</style></head><body><div class="page">'%CSS)
    S.append('<div class="note">%s</div>'%t['note'])
    S.append('<header class="top"><div class="lg">MONNA</div><div class="tp"><b>%s</b><i>%s</i></div><a class="tb" href="#tempah">%s</a></header>'%(t['barp'],t['bars'],t['barb']))
    S.append('<section class="hero"><p class="scr">%s</p><h1>%s</h1><div class="rule"></div><p class="s">%s</p><img src="img/hero_cut.png" alt=""></section>'%(t['script'],''.join('<span%s>%s</span>'%(' class="ac"' if i==1 else '',l) for i,l in enumerate(t['h1'])),'<br>'.join(t['h1s'])))
    S.append('<div class="trust">%s</div>'%''.join('<div>%s<b>%s</b><span>%s</span></div>'%(IC[k],a,b) for k,(a,b) in zip(['cash','truck','phone'],t['trust'])))
    S.append('<section class="p c">%s<p class="s">%s</p><img class="fr" src="img/ba.jpg" alt=""></section>'%(h2([t['ba_h']],False),t['ba_s']))
    S.append('<section class="p c alt">%s<p class="s">%s</p><div class="cmp"><div class="cc good"><img src="img/hero_real.jpg" alt=""><p class="nm">%s</p>%s</div><div class="cc bad"><div class="ph"><img src="img/no3.jpg" alt=""></div><p class="nm">%s</p>%s</div></div></section>'%(h2([t['cmp_h']],False),t['cmp_s'],t['cmp_a'],''.join('<p><i>✅</i>%s</p>'%x for x in t['cmp_ok']),t['cmp_b'],''.join('<p><i>❌</i>%s</p>'%x for x in t['cmp_no'])))
    S.append('<section class="p l">%s<div class="rule"></div><p class="s">%s</p><img class="fr" src="img/tn_p3.jpg" alt=""></section>'%(h2(t['pf_h']),t['pf_s']))
    S.append('<section class="p c alt">%s<p class="s">%s</p><div class="t4"><img src="img/tn_p1.jpg" alt=""><img src="img/tn_p2.jpg" alt=""><img src="img/tn_p4.jpg" alt=""><img src="img/tn_p5.jpg" alt=""></div></section>'%(h2([t['ft_h']],False),t['ft_s']))
    S.append('<section class="p r">%s<p class="s">%s</p><div class="duo"><div><img src="img/hep.jpg" alt=""><b>%s</b><span>%s</span></div><div><img src="img/rong.jpg" alt=""><b>%s</b><span>%s</span></div></div><div class="kimrow"><img src="img/kim2.jpg" alt=""><p>9 × %s</p></div></section>'%(h2([t['kim_h']],False),t['kim_s'],t['kim_a'][0],t['kim_a'][1],t['kim_b'][0],t['kim_b'][1],t['kim_h'].split(' ',2)[0]+' '+t['kim_h'].split(' ',2)[1] if lang=='vi' else 'jarum ganti'))
    S.append('<section class="p l alt">%s<div class="rule"></div><p class="s">%s</p><img class="fr" src="img/haicach.jpg" alt=""></section>'%(h2(t['hc_h']),t['hc_s']))
    S.append('<section class="p c">%s<p class="s">%s</p><div class="steps">%s</div></section>'%(h2([t['st_h']],False),t['st_s'],''.join('<div class="stp"><img src="img/step%d.jpg" alt=""><span class="n">%d</span><p>%s</p></div>'%(i+1,i+1,x) for i,x in enumerate(t['steps']))))
    S.append('<section class="p r alt">%s<div class="rule"></div><p class="s">%s</p><img class="fr" src="img/real2.jpg" alt=""></section>'%(h2(t['rs_h']),t['rs_s']))
    S.append('<section class="p l">%s<div class="rule"></div><p class="s">%s</p><img class="fr" src="img/springbar.jpg" alt=""></section>'%(h2(t['sb_h']),t['sb_s']))
    S.append('<section class="p c alt">%s<p class="s">%s</p><div class="fit"><div><img src="img/ok1.jpg" alt=""><span class="y">✓</span></div><div><img src="img/ok2.jpg" alt=""><span class="y">✓</span></div><div><img src="img/no1.jpg" alt=""><span class="x">✕</span></div><div><img src="img/no2.jpg" alt=""><span class="x">✕</span></div><div><img src="img/no3.jpg" alt=""><span class="x">✕</span></div></div><div class="fitl"><p class="y">%s</p><p class="x">%s</p></div><p class="cap">%s</p></section>'%(h2([t['fit_h']],False),t['fit_s'],t['fit_ok'],t['fit_no'],t['fit_tip']))
    S.append('<section class="p r">%s<div class="rule"></div><p class="s">%s</p><img class="fr" src="img/gonnhe.jpg" alt=""></section>'%(h2(t['gn_h']),t['gn_s']))
    S.append('<section class="p c alt">%s<img class="isi" src="img/isi.jpg" alt=""><div class="il">%s</div></section>'%(h2(t['isi_h']),''.join('<p>%s</p>'%x for x in t['isi_list'])))
    S.append('<section class="p c">%s<p class="s">%s</p><div class="real"><img src="img/hero_real.jpg" alt=""><img src="img/real3.jpg" alt=""><img src="img/dalam_beg.jpg" alt=""></div></section>'%(h2([t['real_h']],False),t['real_s']))
    S.append('<section class="cta"><h2>%s</h2><p class="s">%s</p><p class="ed">%s</p><div class="pk"><a href="#tempah"><span class="q">%s</span><span class="pr">%s</span><span class="sh">%s</span></a><a href="#tempah" class="best"><span class="tg">%s</span><span class="q">%s</span><span class="pr">%s</span><span class="sh">%s</span></a></div><a class="big" href="#tempah">%s ›</a></section>'%(t['cta_h'],t['cta_s'],t['ed_price'],*t['pk'][0],t['pk_tag'],*t['pk'][1],t['barb']))
    opts=''.join('<option>%s</option>'%s for s in STATES)
    S.append('''<section class="form" id="tempah"><h2>%s</h2><form class="of" onsubmit="event.preventDefault()"><p class="lb">1. %s</p><label class="pkr"><input type="radio" name="pakej"> %s</label><label class="pkr"><input type="radio" name="pakej" checked> %s</label>
<label for="f1">2. %s</label><input id="f1" type="text" placeholder="%s"><label for="f2">3. %s</label><input id="f2" type="tel" placeholder="01x-xxx xxxx"><label for="f3">4. %s</label><select id="f3"><option value="" disabled selected>%s</option>%s</select><label for="f4">5. %s</label><input id="f4" type="text" placeholder="%s"><label for="f5">6. %s</label><input id="f5" type="text" placeholder="43000"><button type="submit" class="sb">%s</button></form></section>'''%(t['form_h'],t['f_pk'],t['f_pk_opts'][0],t['f_pk_opts'][1],t['f_name'],t['f_name_ph'],t['f_phone'],t['f_state'],t['f_state_ph'],opts,t['f_addr'],t['f_addr_ph'],t['f_pc'],t['f_btn']))
    S.append('<section class="janji"><div class="jb"><p class="jt">%s</p><p class="jr"><i>1</i><span>%s</span></p><p class="jr"><i>2</i><span>%s</span></p><p class="jr"><i class="w">!</i><span>%s</span></p></div></section>'%(t['j_h'],*t['j']))
    S.append('<section class="cm"><p class="ed">%s</p><div class="cmh">%s<span>…</span></div>%s</section>'%(t['cm_ed'],t['cm_h'],''.join('<div class="ci"><div class="av"></div><div style="flex:1"><div class="bub"><b>%s #%d</b><p>%s</p><div class="shot">📷</div></div><p class="lk">%s</p></div></div>'%(t['cm_name'],i,t['cm_ph'],t['cm_like']) for i in (1,2,3))))
    S.append('<section class="faq"><h2>%s</h2>%s</section>'%(t['faq_h'],''.join('<details><summary>%s</summary><p>%s</p></details>'%qa for qa in t['faq'])))
    f=t['ft']
    S.append('<footer class="foot"><p class="bn">MONNA<span> STORE</span></p><p><b>%s:</b> <a href="https://www.lureher.website/drut">https://www.lureher.website/drut</a></p><p><b>%s:</b> Lot 2472 jalan industri 15 kampung baru sungai buloh, 40160 shah alam, selangor</p><p><b>%s:</b> <a href="mailto:takagarden.store@gmail.com">takagarden.store@gmail.com</a></p><p class="fh">%s</p>%s<p class="cp">%s</p></footer>'%(f['web'],f['addr'],f['mail'],f['cs'],''.join('<p>› %s</p>'%x for x in f['links']),f['copy']))
    d=t['dock']
    S.append('<div class="dock"><div class="dk"><img src="img/hero_cut.png" alt=""><div class="dm"><p class="dt">%s</p><p class="db">%s</p><p class="ds">%s</p></div><a class="dbt" href="#tempah">%s</a></div></div>'%d)
    S.append('</div></body></html>')
    prep(lang,out)
    open(out+'/index.html','w').write('\n'.join(S))
build('ms','/home/claude/v3/ms'); build('vi','/home/claude/v3/vi')
