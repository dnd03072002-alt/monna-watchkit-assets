from PIL import Image
import os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
U={1:'hello-ya-01-20261215072102504-SZhYW',2:'hello-ya-02-20261215072105661-VUBsV',3:'hello-ya-03-20261215072106927-5bkza',4:'hello-ya-04-20261215072108100-nGK_6',5:'hello-ya-05-20261215072110059-AriZ9',6:'hello-ya-06-20261215072111166-ghjDb',7:'hello-ya-07-20261215072112472-APrem',8:'hello-ya-08-20261215072115815-rqyIa',9:'hello-ya-09-20261215072117136-aefp4',10:'hello-ya-10-20261215072118454-uASi_',11:'hello-ya-11-20261215072119874-9cNuV',12:'hello-ya-12-20261215072120981-KIyGx',13:'hello-ya-13-20261215072122251-rm6YD'}
def img(i,alt,w=420):
    im=Image.open(f'{D}/img{i:02d}.jpg'); h=round(w*im.size[1]/im.size[0])
    return f'<img class="im" style="height:{h}px" src="https://w.ladicdn.com/ladisales/15965/{U[i]}.jpg" alt="{alt}">'
CK='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#d9774a" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
def li(t): return f'<div class="li">{CK}<span>{t}</span></div>'
def sec(k,t,i,alt,g=False,extra=''):
    return f'<section class="s{" g" if g else ""}"><div class="hdx"><div class="k">{k}</div><p class="sp">{t}</p></div>{img(i,alt)}{extra}</section>'
H=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="ladipage-rules" content="v2">
<title>Pen Concealer Hello ya – 4 Tona | MONNA STORE</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#e9ddd6;color:#3d2a22;font-size:16px;line-height:1.55}}
.page{{max-width:420px;margin:0 auto;background:#fffaf7}}
.hd{{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:1px solid #ead8cd;background:#fffaf7}}
.logo{{font-weight:900;font-size:18px;letter-spacing:1.5px;color:#6b3f2e}}.logo span{{color:#d9774a}}
.hbtn{{background:#d9774a;color:#fff;font-weight:800;font-size:14px;text-decoration:none;padding:10px 16px;border-radius:10px}}
.im{{display:block;width:100%;object-fit:cover}}
.hero{{padding:20px 16px 26px;background:#fffaf7}}
.pill{{display:inline-block;border:1px solid #d9774a;color:#d9774a;font-size:12px;font-weight:700;padding:4px 12px;border-radius:99px}}
h1{{font-size:26px;line-height:1.22;font-weight:900;margin:12px 0 8px;color:#6b3f2e}}h1 span{{color:#d9774a}}
.lead{{color:#8a6f63;font-size:15px;margin-bottom:14px}}
.ul{{margin:4px 0 18px;display:flex;flex-direction:column;gap:8px}}
.li{{display:flex;gap:10px;align-items:flex-start;font-size:15px}}.li svg{{flex:none;margin-top:3px}}
.pr{{display:flex;flex-direction:column;gap:8px;margin-bottom:16px}}
.pc{{display:flex;justify-content:space-between;align-items:center;border:1px solid #ead8cd;border-radius:12px;padding:12px 14px;background:#fff}}
.pc b{{font-size:16px;color:#6b3f2e}}.pc small{{display:block;color:#8a6f63;font-size:12.5px}}.pc .rm{{color:#d9774a;font-weight:900;font-size:21px}}
.pc.hot{{border:2px solid #d9774a;background:#fff3ec}}
.cta{{display:block;text-align:center;background:#d9774a;color:#fff;font-weight:900;font-size:17px;text-decoration:none;padding:16px;border-radius:12px}}
.s{{padding:0 0 4px;background:#fffaf7}}.g{{background:#f6ece6}}
.hdx{{padding:22px 16px 12px}}
.k{{color:#d9774a;font-weight:800;font-size:13px;letter-spacing:1px;margin-bottom:4px}}
.sp{{color:#3d2a22;font-size:15px}}
.cw{{padding:14px 16px 22px}}
.ord{{padding:30px 16px;background:#6b3f2e;color:#fff}}.ord h2{{text-align:center;font-size:24px;font-weight:900}}.ord .sub{{text-align:center;color:#f3d9cb;font-size:14px;margin-bottom:16px}}
form{{background:#fff;border-radius:16px;padding:18px 14px;display:flex;flex-direction:column;gap:6px;color:#3d2a22}}
form label{{font-size:13px;margin-top:6px}}
form input,form select,form textarea{{width:100%;padding:12px;border-radius:10px;border:1px solid #ead8cd;background:#fffaf7;color:#3d2a22;font-size:15px;font-family:inherit}}
form button{{margin-top:12px;background:#d9774a;color:#fff;border:0;border-radius:12px;padding:16px;font-weight:900;font-size:16px;font-family:inherit}}
.cmt{{margin-top:16px;border:1px dashed #c99a82;border-radius:14px;padding:16px 14px;color:#fbeee6;background:rgba(255,255,255,.05)}}
.cmt h3{{color:#ffd9c2;font-size:15px;margin-bottom:8px}}
.ci{{display:flex;gap:10px;font-size:14px;margin-top:8px}}
.nb{{flex:none;width:22px;height:22px;border-radius:99px;background:#d9774a;color:#fff;font-weight:900;font-size:12px;display:flex;align-items:center;justify-content:center}}
.ft{{padding:28px 16px 110px;background:#3d2a22;color:#e6d2c6;font-size:13.5px;line-height:1.7}}
.ft .logo{{color:#fff}}.ft .logo span{{color:#f2a07a}}.ft a{{color:#ffd9c2}}.ft h4{{margin-top:16px;color:#fff;letter-spacing:1px;font-size:14px}}.ft .lk a{{display:block;color:#e6d2c6;text-decoration:none}}
.cp{{margin-top:16px;padding-top:12px;border-top:1px solid #5a4036;font-size:12.5px}}
.dock{{position:fixed;left:0;right:0;bottom:0;max-width:420px;margin:0 auto;display:flex;align-items:center;gap:10px;padding:10px 12px;background:#fff;border-top:3px solid #d9774a}}
.dock .tx{{flex:1;font-weight:800;color:#6b3f2e;font-size:13px;letter-spacing:1px}}
.dock a{{background:#d9774a;color:#fff;font-weight:900;text-decoration:none;padding:13px 18px;border-radius:10px;font-size:14px}}
</style></head><body><div class="page">
<header class="hd"><div class="logo">MONNA <span>STORE</span></div><a class="hbtn" href="#tempah">TEMPAH</a></header>
<section class="s">{img(1,"Pen concealer dua hujung Hello ya")}</section>
<section class="hero">
<span class="pill">PEN CONCEALER DUA HUJUNG · 4 TONA</span>
<h1>Pen Concealer Hello ya – <span>samarkan cela</span> dengan satu sapuan</h1>
<p class="lead">Ringan, lembap dan mudah diratakan. Samarkan lingkaran gelap bawah mata, bekas jerawat dan bintik gelap.</p>
<div class="ul">{li("Tahan lama dan kalis air")}{li("Berus terbina dalam, hujung serong")}{li("4 tona untuk keperluan berbeza")}{li("Bayar bila barang sampai (COD)")}</div>
<div class="pr">
<div class="pc"><div><b>1 Unit</b><small>+ pos RM5 / RM10 (Sabah, Sarawak)</small></div><div class="rm">RM29</div></div>
<div class="pc hot"><div><b>2 Unit</b><small>Pos PERCUMA</small></div><div class="rm">RM59</div></div>
<div class="pc"><div><b>3 Unit</b><small>Pos PERCUMA · paling jimat</small></div><div class="rm">RM69</div></div>
</div>
<a class="cta" href="#tempah">PILIH WARNA &amp; TEMPAH</a>
</section>
{sec("MASALAH BIASA","Jerawat masih jelas, solekan tebal dan bercapuk? Satu sapuan pun sudah cukup.",2,"Masalah biasa ketika memakai concealer",True)}
{sec("4 TONA","Pilih tona ikut cela yang ingin disamarkan.",3,"Empat tona concealer")}
{sec("KEMASAN SEMULA JADI","Litupan tinggi, rasa lembap dan melekap kemas.",4,"Kemasan semula jadi",True)}
{sec("REKAAN PEN","Berus terbina dalam dan hujung serong – putar sekali, keluar sedikit sahaja.",5,"Rekaan berus dan hujung serong")}
{sec("BAHAN","Vitamin E dan Ethylhexylglycerin membantu kulit terasa lembut.",6,"Bahan dalam formula",True)}
{sec("TEKSTUR","Halus, nipis dan mudah diratakan – litupan tinggi tanpa rasa tebal.",7,"Ringan dengan litupan tinggi")}
{sec("SEBELUM &amp; SELEPAS","Setiap tona untuk masalah kulit yang berbeza.",8,"Perbandingan sebelum dan selepas",True,'<div class="cw"><a class="cta" href="#tempah">PILIH WARNA &amp; TEMPAH</a></div>')}
{sec("7 BAHAN TIDAK DITAMBAH","Tanpa pewangi, alkohol, minyak mineral, talkum dan tar.",9,"Bahan yang tidak ditambah")}
<section class="s g"><div class="hdx"><div class="k">CARA GUNA</div><p class="sp">Dua cara mudah – terus pada kulit atau ambil dari belakang tangan.</p></div>{img(10,"Cara penggunaan")}{img(11,"Panduan memutar pen")}</section>
{sec("SOALAN LAZIM","Jawapan ringkas sebelum anda menempah.",12,"Soalan lazim")}
{sec("MAKLUMAT PRODUK","Berat bersih 1.35 g · Tempoh simpan 3 tahun.",13,"Maklumat produk",True)}
<section class="ord" id="tempah">
<h2>Tempah sekarang</h2><p class="sub">Bayar bila barang sampai (COD)</p>
<form>
<label for="pk">Pilih pakej</label>
<select id="pk" name="pakej"><option value="" disabled selected>Pilih pakej</option><option>1 Unit – RM29</option><option>2 Unit – RM59</option><option>3 Unit – RM69</option></select>
<label for="nm">Nama</label><input id="nm" name="name" type="text" placeholder="Nama penuh">
<label for="tel">Telefon</label><input id="tel" name="phone" type="tel" placeholder="01x-xxx xxxx">
<label for="al">Alamat</label><textarea id="al" name="message" rows="2" placeholder="Alamat penuh"></textarea>
<button type="submit">TEMPAH SEKARANG</button>
</form>
<div class="cmt"><h3>Sila ambil perhatian</h3>
<div class="ci"><span class="nb">1</span><span>Pastikan maklumat anda diisi dengan <b>lengkap dan tepat</b>.</span></div>
<div class="ci"><span class="nb">2</span><span>Pesanan akan dihantar dalam <b>2–5 hari bekerja</b> (bergantung pada kawasan/lokasi anda).</span></div>
<div class="ci"><span class="nb">3</span><span><b>Nota:</b> Penghantaran ke <b>kawasan Malaysia Timur (Sabah &amp; Sarawak)</b> mungkin mengambil masa yang lebih lama.</span></div>
</div>
</section>
<footer class="ft">
<div class="logo">MONNA <span>STORE</span></div>
<p style="margin-top:10px">Website: <a href="https://www.lureher.website/drut">https://www.lureher.website/drut</a></p>
<p>Address: Lot 2472 jalan industri 15 kampung baru sungai buloh, 40160 shah alam, selangor</p>
<p>Mail: <a href="mailto:takagarden.store@gmail.com">takagarden.store@gmail.com</a></p>
<h4>CUSTOMER SERVICE</h4>
<div class="lk"><a href="#">Returns &amp; Shipping Policy</a><a href="#">Privacy Policy</a><a href="#">Terms of Use</a><a href="#">Contact Us</a></div>
<p class="cp">©2023 Allrights reserved takagarden</p>
</footer>
<div class="dock"><div class="tx">PROMO</div><a href="#tempah">TEMPAH</a></div>
</div></body></html>'''
open(os.path.dirname(os.path.abspath(__file__))+'/hello-ya-ms.html','w').write(H)
print(len(H))
