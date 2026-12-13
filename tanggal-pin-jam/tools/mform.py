STATES=['Johor','Kedah','Kelantan','Melaka','Negeri Sembilan','Pahang','Penang','Perak','Perlis','Sabah','Sarawak','Selangor','Terengganu','Wp Kuala Lumpur','Wp Labuan','Wp Putrajaya']
CSS='''.mf{background:#0d0d0d;padding:0 0 22px}
.mf-ship{display:flex;align-items:center;gap:8px;background:#f5c400;color:#111;font-size:13.5px;font-style:italic;font-weight:600;padding:9px 12px}
.mf-ship svg{width:22px;height:22px;flex:none;fill:none;stroke:#111;stroke-width:1.6;stroke-linejoin:round}
.mf-h{font:800 24px/1.2 "Be Vietnam Pro",Arial,sans-serif;color:#f5c400;text-align:center;padding:18px 12px 4px;text-transform:uppercase}
.mf-card{margin:12px 10px 0;border:2px solid #f5c400;border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:10px;background:#111}
.mf-row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mf input[type=text],.mf input[type=tel],.mf select,.mf textarea{width:100%;height:46px;border:1.5px solid #d9d9d9;border-radius:10px;background:#fff;color:#111;font:700 14.5px "Be Vietnam Pro",Arial,sans-serif;padding:0 12px;outline:0}
.mf input::placeholder,.mf textarea::placeholder{color:#222;text-transform:uppercase;font-weight:700}
.mf select{appearance:none;-webkit-appearance:none;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%23111' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 10px center;padding-right:28px;text-transform:uppercase}
.mf textarea{height:50px;padding:14px 12px;resize:none}
.mf-pk{background:#fff;border:1.5px solid #d9d9d9;border-radius:10px;padding:6px 10px}
.mf-pk label{display:flex;align-items:center;gap:10px;padding:7px 0;font:700 13.5px "Be Vietnam Pro",Arial,sans-serif;color:#111;text-transform:uppercase;cursor:pointer}
.mf-pk input{width:18px;height:18px;accent-color:#e0a800;flex:none;margin:0}
.mf-btn{margin-top:4px;width:100%;border:0;border-radius:14px;background:linear-gradient(180deg,#ffd52e,#f5b800);color:#111;font:900 21px "Be Vietnam Pro",Arial,sans-serif;letter-spacing:.5px;padding:15px;box-shadow:0 4px 0 #b88a00;cursor:pointer}
.mf-cod{text-align:center;font-size:12.5px;color:#bbb;margin:12px 12px 0}'''
TXT={
'ms':dict(ship='Penghantaran <b>PERCUMA</b> apabila beli 2 SET atau lebih!',h='Tempah sekarang',name='Nama',phone='No. telefon',addr='Alamat (butiran)',state='Negeri',city='Bandar',pc='Poskod',
 pk=['1 SET: RM39 + POS RM5 / RM10','2 SET: RM65 + POS PERCUMA'],msg='Tinggalkan mesej',btn='BELI SEKARANG',cod='Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).'),
'vi':dict(ship='<b>Miễn phí ship</b> khi mua từ 2 bộ trở lên!',h='Đặt hàng ngay',name='Họ tên',phone='Số điện thoại',addr='Địa chỉ (chi tiết)',state='Bang',city='Thành phố',pc='Mã bưu chính',
 pk=['1 BỘ: RM39 + SHIP RM5 / RM10','2 BỘ: RM65 + MIỄN PHÍ SHIP'],msg='Để lại lời nhắn',btn='ĐẶT HÀNG NGAY',cod='Chúng tôi sẽ gọi xác nhận đơn trước khi gửi. Nhận hàng rồi trả tiền (COD).'),
}
TRUCK='<svg viewBox="0 0 24 24"><path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7z"/><circle cx="6.5" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/></svg>'
def form_html(lang,anchor='tempah',default=1):
    t=TXT[lang]; opts=''.join('<option>%s</option>'%s for s in STATES)
    pk=''.join('<label><input type="radio" name="pakej"%s> %s</label>'%(' checked' if i==default else '',p) for i,p in enumerate(t['pk']))
    return '''<section class="mf" id="%s">
<div class="mf-ship">%s<span>%s</span></div>
<h2 class="mf-h">%s</h2>
<form class="mf-card" onsubmit="event.preventDefault()">
<div class="mf-row"><input type="text" name="name" placeholder="%s" aria-label="%s"><input type="tel" name="phone" placeholder="%s" aria-label="%s"></div>
<input type="text" name="address" placeholder="%s" aria-label="%s">
<div class="mf-row"><select name="state" aria-label="%s"><option value="" disabled selected>%s</option>%s</select><select name="city" aria-label="%s"><option value="" disabled selected>%s</option></select></div>
<input type="text" name="postcode" placeholder="%s" aria-label="%s">
<div class="mf-pk">%s</div>
<textarea name="nota" placeholder="%s" aria-label="%s"></textarea>
<button type="submit" class="mf-btn">%s</button>
</form>
<p class="mf-cod">%s</p>
</section>'''%(anchor,TRUCK,t['ship'],t['h'],t['name'],t['name'],t['phone'],t['phone'],t['addr'],t['addr'],t['state'],t['state'],opts,t['city'],t['city'],t['pc'],t['pc'],pk,t['msg'],t['msg'],t['btn'],t['cod'])
