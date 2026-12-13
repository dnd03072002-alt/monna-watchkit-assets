U={
't01':'filem-t01-20261213161533249-7JoeE','t02':'filem-t02-20261213161536534-zFaW8','t03':'filem-t03-20261213161538070-ypm3S','t04':'filem-t04-20261213161539207-CZ4nC','t05':'filem-t05-20261213161540342-fuSQR','t06':'filem-t06-20261213161541910-QX1qH','t07':'filem-t07-20261213161543083-IMl_V',
'n01':'filem-n01-20261213161544187-exl5q','n02':'filem-n02-20261213161545444-YpWgU','n03':'filem-n03-20261213161546685-Z1E8i','n04':'filem-n04-20261213161547798-5zN5H','n05':'filem-n05-20261213161549041-t-2uv','n06':'filem-n06-20261213161550208-_iJQC','n07':'filem-n07-20261213161551436-Z3xrO'}
def u(k): return 'https://w.ladicdn.com/ladisales/15965/'+U[k]+'.jpg'
alts={'t01':'Pandangan ketika hujan','t02':'Pasang di bahagian dalam visor','t03':'Cara pasang dalam 4 langkah','t04':'Lebih jelas ketika menunggang','t05':'Sesuai untuk pelbagai topi keledar','t06':'Potongan tepat mengikut visor','t07':'Apa yang ada dalam kotak'}
slides=''.join(f'<div aria-roledescription="slide" class="sl"><img src="{u(k)}" alt="{a}"></div>' for k,a in alts.items())
CHK='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#f5a524" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
def sec(cls,kick,h2,p,img,alt,extra=''):
    pp=f'<p class="sp">{p}</p>' if p else ''
    return f'<section class="s {cls}"><div class="k">{kick}</div><h2>{h2}</h2>{pp}<img class="im" src="{u(img)}" alt="{alt}">{extra}</section>'
cards='<div class="g3"><div class="cd"><b>Waktu hujan</b><span>Kurangkan kabus pada visor</span></div><div class="cd"><b class="c2">Cuaca sejuk</b><span>Kurang berkabus apabila bernafas</span></div><div class="cd"><b>Waktu malam</b><span>Pandangan lebih jelas</span></div></div>'
steps=''.join(f'<div class="st"><span class="nb">{i}</span><span>{t}</span></div>' for i,t in enumerate(['Lap visor dengan tisu basah, kemudian tisu kering.','Tanggalkan habuk dengan pelekat.','Kupas pelapik di belakang filem.','Lekatkan di tengah bahagian dalam visor.'],1))
box='<div class="g2"><div class="bx"><b>1 ×</b> Kotak dan panduan</div><div class="bx"><b>1 ×</b> Filem antikabus</div><div class="bx"><b>1 set</b> Tisu basah dan kering</div><div class="bx"><b>1 set</b> Pelekat pembersih habuk</div></div>'
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="ladipage-rules" content="v2">
<title>Filem Antikabus Topi Keledar | MONNA STORE</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#070d14;color:#e8eef5;font-size:16px;line-height:1.55}}
.page{{max-width:420px;margin:0 auto;background:#0e1621}}
.hd{{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;background:#0a1119;border-bottom:1px solid #1f2c3a}}
.logo{{font-weight:900;font-size:18px;letter-spacing:1.5px;color:#fff}}.logo span{{color:#f5a524}}
.hbtn{{background:#f5a524;color:#0e1621;font-weight:800;font-size:14px;text-decoration:none;padding:10px 16px;border-radius:8px}}
.hero{{padding:22px 16px 26px}}
.pill{{display:inline-block;background:#1c2a39;color:#7dd3fc;font-size:12px;font-weight:700;padding:6px 12px;border-radius:99px}}
h1{{font-size:29px;line-height:1.2;font-weight:900;margin:12px 0 10px;color:#fff}}h1 span{{color:#f5a524}}
.lead{{color:#b6c3d0;font-size:15px;margin-bottom:16px}}
.car{{border-radius:14px;overflow:hidden}}
#gal{{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}}
.sl{{flex:0 0 100%;scroll-snap-align:start}}.sl img{{display:block;width:100%;height:388px;object-fit:cover}}
.cn{{display:flex;justify-content:center;gap:10px;margin-top:10px}}
.cn button{{background:#1c2a39;color:#fff;border:0;border-radius:8px;padding:10px 18px;font-weight:700;font-size:14px;font-family:inherit}}
.ul{{margin:18px 0 20px;display:flex;flex-direction:column;gap:9px}}
.li{{display:flex;gap:10px;align-items:flex-start;font-size:15px}}.li svg{{flex:none;margin-top:2px}}
.pr{{display:flex;flex-direction:column;gap:8px;margin-bottom:18px}}
.pc{{display:flex;justify-content:space-between;align-items:center;background:#16212e;border:1px solid #2c3d50;border-radius:12px;padding:12px 14px}}
.pc b{{font-size:16px;color:#fff}}.pc small{{display:block;color:#a9b7c6;font-size:12.5px}}.pc .rm{{color:#f5a524;font-weight:900;font-size:20px}}
.pc.hot{{border:2px solid #f5a524}}
.cta{{display:block;text-align:center;background:#f5a524;color:#0e1621;font-weight:900;font-size:17px;text-decoration:none;padding:16px;border-radius:12px}}
.s{{padding:30px 16px}}.alt{{background:#111c28}}.lt{{background:#eef2f6;color:#0e1621}}
.k{{color:#f5a524;font-weight:800;font-size:13px;letter-spacing:1px}}.lt .k{{color:#0369a1}}
h2{{font-size:24px;line-height:1.25;font-weight:900;margin:6px 0 8px}}
.sp{{color:#b6c3d0;font-size:15px;margin-bottom:14px}}.lt .sp{{color:#3b4a5a}}
.im{{display:block;width:100%;height:388px;object-fit:cover;border-radius:14px;margin-top:8px}}
.g3{{display:flex;gap:8px;margin-top:12px}}.cd{{flex:1;background:#1a2736;border-radius:10px;padding:12px 10px}}
.cd b{{display:block;color:#f5a524;font-size:14px}}.cd b.c2{{color:#7dd3fc}}.cd span{{display:block;color:#c3cfdb;font-size:12.5px;line-height:1.45;margin-top:4px}}
.st{{display:flex;gap:12px;align-items:center;margin-top:10px;font-size:15px}}
.nb{{flex:none;width:30px;height:30px;border-radius:99px;background:#f5a524;color:#0e1621;font-weight:900;display:flex;align-items:center;justify-content:center}}
.g2{{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}}.bx{{width:calc(50% - 4px);background:#fff;border-radius:10px;padding:12px;font-size:14px}}
.ord{{padding:30px 16px;background:#0a1119}}.ord h2{{text-align:center}}.ord .sub{{text-align:center;color:#a9b7c6;font-size:14px;margin-bottom:16px}}
form{{background:#16212e;border-radius:16px;padding:18px 14px;display:flex;flex-direction:column;gap:6px}}
form label{{font-size:13px;color:#c3cfdb;margin-top:6px}}
form input,form select,form textarea{{width:100%;padding:12px;border-radius:10px;border:1px solid #2c3d50;background:#0e1621;color:#e8eef5;font-size:15px;font-family:inherit}}
form button{{margin-top:12px;background:#f5a524;color:#0e1621;border:0;border-radius:12px;padding:16px;font-weight:900;font-size:16px;font-family:inherit}}
.cmt{{margin-top:16px;border:1px dashed #2f4256;border-radius:14px;padding:16px 14px}}
.cmt h3{{color:#f5a524;font-size:15px;margin-bottom:8px}}
.ci{{display:flex;gap:10px;font-size:14px;margin-top:8px}}.ci .nb{{width:22px;height:22px;font-size:12px;background:#7dd3fc}}
.ft{{padding:28px 16px 110px;background:#060b11;color:#a9b7c6;font-size:13.5px;line-height:1.7}}
.ft a{{color:#f5a524}}.ft h4{{margin-top:16px;color:#fff;letter-spacing:1px;font-size:14px}}.ft .lk a{{display:block;color:#a9b7c6;text-decoration:none}}
.cp{{margin-top:16px;padding-top:12px;border-top:1px solid #1c2733;font-size:12.5px}}
.dock{{position:fixed;left:0;right:0;bottom:0;max-width:420px;margin:0 auto;display:flex;align-items:center;gap:10px;padding:10px 12px;background:#0a1119;border-top:2px solid #f5a524}}
.dock .tx{{flex:1;font-weight:800;color:#fff;font-size:15px}}.dock .tx small{{display:block;color:#7dd3fc;font-size:11px;letter-spacing:1px}}
.dock a{{background:#f5a524;color:#0e1621;font-weight:900;text-decoration:none;padding:13px 18px;border-radius:10px;font-size:14px}}
</style></head><body><div class="page">
<header class="hd"><div class="logo">MONNA <span>STORE</span></div><a class="hbtn" href="#tempah">TEMPAH</a></header>
<section class="hero">
<span class="pill">FILEM ANTIKABUS TOPI KELEDAR</span>
<h1>Hujan atau sejuk, visor tetap <span>jelas</span></h1>
<p class="lead">Lekatkan pada permukaan dalam visor. Membantu mengurangkan kabus akibat hembusan nafas dan cuaca hujan – pandangan lebih jelas sepanjang perjalanan.</p>
<div class="car" aria-roledescription="carousel"><div id="gal">{slides}</div></div>
<div class="cn"><button type="button" aria-controls="gal" data-slide="prev">‹ Sebelum</button><button type="button" aria-controls="gal" data-slide="next">Seterusnya ›</button></div>
<div class="ul">
<div class="li">{CHK}<span>Kurangkan kabus pada visor ketika hujan &amp; cuaca sejuk</span></div>
<div class="li">{CHK}<span>Pasang sendiri dalam 4 langkah</span></div>
<div class="li">{CHK}<span>Sesuai topi keledar muka penuh, modular &amp; muka terbuka (¾) yang ada visor</span></div>
<div class="li">{CHK}<span>Bayar bila barang sampai (COD)</span></div>
</div>
<div class="pr">
<div class="pc"><div><b>1 Unit</b><small>+ RM10 caj pos</small></div><div class="rm">RM29</div></div>
<div class="pc hot"><div><b>2 Unit</b><small>Pos PERCUMA</small></div><div class="rm">RM59</div></div>
<div class="pc"><div><b>3 Unit</b><small>Pos PERCUMA · paling jimat</small></div><div class="rm">RM69</div></div>
</div>
<a class="cta" href="#tempah">TEMPAH SEKARANG</a>
</section>
{sec('alt','SEBELUM &amp; SELEPAS','Pandangan lebih jelas ketika hujan','Bandingkan sendiri: tanpa filem – pandangan kabur; dengan filem – pandangan jelas.','n01','Perbandingan tanpa filem dan dengan filem ketika hujan')}
{sec('','CARA IA BERFUNGSI','Dilekatkan di bahagian dalam visor','Membantu mengurangkan kabus akibat hembusan nafas – punca utama visor berkabus ketika menunggang.','n02','Visor sebelum dan selepas dipasang filem')}
{sec('alt','SETIAP HARI DI JALAN','Lebih jelas ketika menunggang','','n04','Penunggang memakai topi keledar dengan filem antikabus',cards)}
{sec('','SERASI','Sesuai untuk pelbagai topi keledar','Untuk topi keledar yang dilengkapi visor: muka penuh, modular dan muka terbuka (¾). Bentuk melengkung, mudah dipasang.','n05','Jenis topi keledar yang sesuai')}
{sec('lt','BUTIRAN PRODUK','Potongan tepat mengikut visor','Ada lekuk hidung dan dua lapisan pelindung – tarik tab untuk mengupas lapisan pelindung sebelum dilekatkan.','n06','Filem antikabus dan kotak')}
{sec('','PANDUAN','Cara pasang dalam 4 langkah','','n03','Empat langkah memasang filem',steps)}
{sec('lt','SET LENGKAP','Apa yang ada dalam kotak?','Set lengkap untuk pemasangan sendiri.','n07','Isi kandungan set',box)}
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
<div class="dock"><div class="tx"><small>PROMO</small>2 Unit RM59 · Pos PERCUMA</div><a href="#tempah">TEMPAH</a></div>
</div>
<script>
(function(){{var t=document.getElementById('gal');
document.querySelectorAll('[data-slide]').forEach(function(b){{b.onclick=function(){{t.scrollBy({{left:(b.dataset.slide==='next'?1:-1)*t.clientWidth,behavior:'smooth'}})}}}});
setInterval(function(){{var m=t.scrollWidth-t.clientWidth;t.scrollTo({{left:t.scrollLeft>=m-5?0:t.scrollLeft+t.clientWidth,behavior:'smooth'}})}},4000);}})();
</script>
</body></html>'''
open('/home/claude/lp/filem-ms.html','w').write(html)
print(len(html))
