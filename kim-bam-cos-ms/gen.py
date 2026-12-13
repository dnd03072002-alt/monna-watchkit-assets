U={'02':'kbc-k02-20261213173314246-HrVLC','07':'kbc-k07-20261213173315425-NAd5S','09':'kbc-k09-20261213173316542-S34h9','11':'kbc-k11-20261213173317784-hr6ti','15':'kbc-k15-20261213173319011-Ohr9l','16':'kbc-k16-20261213173320117-Uq1w2','17':'kbc-k17-20261213173321336-e2xNh','20':'kbc-k20-20261213173322598-aer5L','21':'kbc-k21-20261213173323749-Yj-Eq','22':'kbc-k22-20261213173324935-WpCOw','23':'kbc-k23-20261213173326649-QCSIO'}
def u(k): return 'https://w.ladicdn.com/ladisales/15965/'+U[k]+'.jpg'
CHK='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#d92b2b" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
def li(t): return f'<div class="li">{CHK}<span>{t}</span></div>'
def titled(cls,kick,cap,k,alt,extra=''):
    return f'<section class="s {cls}"><div class="k">{kick}</div><p class="sp">{cap}</p><img class="im" src="{u(k)}" alt="{alt}">{extra}</section>'
def untitled(cls,kick,h2,p,k,alt,extra=''):
    return f'<section class="s {cls}"><div class="k">{kick}</div><h2>{h2}</h2><p class="sp">{p}</p><img class="im" src="{u(k)}" alt="{alt}">{extra}</section>'
steps='<div class="sts">'+''.join(f'<div class="st"><span class="nb">{i}</span><span>{t}</span></div>' for i,t in enumerate(['Pilih ferul mengikut saiz wayar.','Masukkan wayar, teras tembaga tidak melebihi tiub ferul.','Letak dalam rahang dan tekan pemegang sepenuhnya.'],1))+'</div>'
box='<div class="ul">'+li('1 playar kelim HSC8 6-4A (pemegang merah-biru)')+li('1,200 ferul bersalut, 8 saiz')+li('1 kotak berpetak berlabel saiz')+'</div>'
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="ladipage-rules" content="v2">
<title>Playar Kelim Ferul HSC8 6-4A + 1,200 Ferul | MONNA STORE</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#dfe6ee;color:#0f2a4a;font-size:16px;line-height:1.55}}
.page{{max-width:420px;margin:0 auto;background:#fff}}
.hd{{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:2px solid #e3e8ef}}
.logo{{font-weight:900;font-size:18px;letter-spacing:1.5px}}.logo span{{color:#d92b2b}}
.hbtn{{background:#d92b2b;color:#fff;font-weight:800;font-size:14px;text-decoration:none;padding:10px 16px;border-radius:8px}}
.hero{{padding:22px 16px 26px}}
.pill{{display:inline-block;background:#e8f0fd;color:#1d5fd6;font-size:12px;font-weight:800;padding:6px 12px;border-radius:99px}}
h1{{font-size:28px;line-height:1.2;font-weight:900;margin:12px 0 10px}}h1 span{{color:#d92b2b}}
.lead,.sp{{color:#4a5a6e;font-size:15px;margin-bottom:14px}}
.im{{display:block;width:100%;height:388px;object-fit:cover;border-radius:14px;border:1px solid #e3e8ef}}
.ul{{margin:16px 0 18px;display:flex;flex-direction:column;gap:9px}}
.li{{display:flex;gap:10px;align-items:flex-start;font-size:15px}}.li svg{{flex:none;margin-top:2px}}
.pr{{display:flex;flex-direction:column;gap:8px;margin-bottom:18px}}
.pc{{display:flex;justify-content:space-between;align-items:center;border:1px solid #dbe2ea;border-radius:12px;padding:12px 14px}}
.pc b{{font-size:16px}}.pc small{{display:block;color:#5b6b7f;font-size:12.5px}}.pc .rm{{color:#d92b2b;font-weight:900;font-size:20px}}
.pc.hot{{border:2px solid #d92b2b;background:#fff5f5}}
.cta{{display:block;text-align:center;background:#d92b2b;color:#fff;font-weight:900;font-size:17px;text-decoration:none;padding:16px;border-radius:12px}}
.s{{padding:28px 16px}}.g{{background:#f3f6fa}}
.k{{color:#d92b2b;font-weight:800;font-size:13px;letter-spacing:1px;margin-bottom:6px}}
h2{{font-size:24px;line-height:1.25;font-weight:900;margin:0 0 8px}}
.sts{{display:flex;flex-direction:column;gap:10px;margin-top:14px}}
.st{{display:flex;gap:12px;align-items:center;font-size:15px}}
.nb{{flex:none;width:30px;height:30px;border-radius:99px;background:#1d5fd6;color:#fff;font-weight:900;display:flex;align-items:center;justify-content:center}}
.warn{{padding:20px 16px;background:#fff7e6;border-top:1px solid #f5d9a6;border-bottom:1px solid #f5d9a6}}
.warn b{{color:#9a5b00;font-size:14px}}.warn p{{font-size:14px;color:#5a3e00;margin-top:4px}}
.ord{{padding:30px 16px;background:#0f2a4a;color:#fff}}.ord h2{{text-align:center}}.ord .sub{{text-align:center;color:#b9c7d8;font-size:14px;margin-bottom:16px}}
form{{background:#fff;border-radius:16px;padding:18px 14px;display:flex;flex-direction:column;gap:6px;color:#0f2a4a}}
form label{{font-size:13px;margin-top:6px}}
form input,form select,form textarea{{width:100%;padding:12px;border-radius:10px;border:1px solid #cfd8e3;background:#f7f9fc;color:#0f2a4a;font-size:15px;font-family:inherit}}
form button{{margin-top:12px;background:#d92b2b;color:#fff;border:0;border-radius:12px;padding:16px;font-weight:900;font-size:16px;font-family:inherit}}
.cmt{{margin-top:16px;border:1px dashed #4a6a90;border-radius:14px;padding:16px 14px;color:#e6edf5}}
.cmt h3{{color:#ffb4b4;font-size:15px;margin-bottom:8px}}
.ci{{display:flex;gap:10px;font-size:14px;margin-top:8px}}.ci .nb{{width:22px;height:22px;font-size:12px;background:#9cc2ff;color:#0f2a4a}}
.ft{{padding:28px 16px 110px;background:#0a1d33;color:#b9c7d8;font-size:13.5px;line-height:1.7}}
.ft .logo{{color:#fff}}.ft .logo span{{color:#ff6b6b}}.ft a{{color:#9cc2ff}}.ft h4{{margin-top:16px;color:#fff;letter-spacing:1px;font-size:14px}}.ft .lk a{{display:block;color:#b9c7d8;text-decoration:none}}
.cp{{margin-top:16px;padding-top:12px;border-top:1px solid #1f3552;font-size:12.5px}}
.dock{{position:fixed;left:0;right:0;bottom:0;max-width:420px;margin:0 auto;display:flex;align-items:center;gap:10px;padding:10px 12px;background:#fff;border-top:3px solid #d92b2b}}
.dock .tx{{flex:1;font-weight:800;color:#1d5fd6;font-size:13px;letter-spacing:1px}}
.dock a{{background:#d92b2b;color:#fff;font-weight:900;text-decoration:none;padding:13px 18px;border-radius:10px;font-size:14px}}
</style></head><body><div class="page">
<header class="hd"><div class="logo">MONNA <span>STORE</span></div><a class="hbtn" href="#tempah">TEMPAH</a></header>
<section class="hero">
<span class="pill">PLAYAR KELIM FERUL HSC8 6-4A + 1,200 FERUL</span>
<h1>Kelim ferul <span>kemas &amp; kukuh</span> – sambung wayar macam pro</h1>
<p class="lead">Set lengkap playar kelim segi empat dan 1,200 ferul 8 saiz dalam kotak berpetak. Hujung wayar kemas, mudah dipasang pada terminal.</p>
<img class="im" src="{u('02')}" alt="Playar kelim pemegang merah-biru dan kotak ferul">
<div class="ul">
{li('Keliman segi empat, ferul mencengkam teras wayar dengan kukuh')}
{li('Ada tombol pelarasan tekanan')}
{li('Untuk wayar 0.25–10 mm² (AWG 23–7)')}
{li('Bayar bila barang sampai (COD)')}
</div>
<div class="pr">
<div class="pc"><div><b>1 Set</b><small>+ pos RM5 / RM10 (Sabah, Sarawak)</small></div><div class="rm">RM65</div></div>
<div class="pc hot"><div><b>2 Set</b><small>Pos PERCUMA</small></div><div class="rm">RM120</div></div>
<div class="pc"><div><b>3 Set</b><small>Pos PERCUMA · paling jimat</small></div><div class="rm">RM160</div></div>
</div>
<a class="cta" href="#tempah">TEMPAH SEKARANG</a>
</section>
{titled('g','SEBELUM &amp; SELEPAS','Serabut tembaga dikumpul kemas dalam tiub ferul – hujung wayar bersih, mudah disambung.','16','Hujung wayar sebelum dan selepas dikelim')}
{untitled('','KELIMAN SEGI EMPAT','Ferul mencengkam teras wayar dengan kukuh','Rahang menekan sekata pada keempat-empat sisi, serabut tembaga tidak terkeluar semasa skru diketatkan.','15','Rahang playar mengelim ferul pada wayar')}
{titled('g','PELARASAN TEKANAN','Tombol di sisi playar untuk menambah atau mengurangkan tekanan keliman.','23','Tombol pelarasan tekanan playar')}
{untitled('','BUTIRAN PLAYAR','Playar HSC8 6-4A pemegang merah-biru','Rahang segi empat, pemegang dua warna yang selesa digenggam walaupun mengelim banyak ferul.','20','Butiran pemegang dan rahang playar')}
{titled('g','CARA GUNA','Hanya 3 langkah untuk setiap hujung wayar.','22','Tiga langkah mengelim ferul',steps)}
{untitled('','SET FERUL','1,200 ferul, 8 saiz','Dari 0.5 hingga 10 mm², disusun dalam petak berlabel saiz – mudah ambil yang betul.','09','Kotak 1,200 ferul')}
<section class="s" style="padding-top:0"><img class="im" src="{u('21')}" alt="Kotak ferul berlabel saiz dan playar"></section>
{titled('g','UKURAN','Panjang 17.5 cm, bukaan maksimum 13.5 cm – muat dalam kotak alatan.','17','Ukuran playar')}
{untitled('','PELBAGAI SAIZ WAYAR','Wayar 0.25–10 mm² (AWG 23–7)','Satu playar untuk pelbagai saiz ferul, dari wayar kecil hingga besar.','07','Playar dan wayar yang sudah dikelim')}
{titled('g','SET LENGKAP','Buka kotak, terus boleh guna.','11','Set lengkap dalam satu kotak',box)}
<section class="warn"><b>AMARAN</b><p>Putuskan bekalan elektrik dahulu. Jangan pasang ferul pada wayar yang masih berarus.</p></section>
<section class="ord" id="tempah">
<h2>Tempah sekarang</h2><p class="sub">Bayar bila barang sampai (COD)</p>
<form>
<label for="pk">Pilih pakej</label>
<select id="pk" name="pakej"><option value="" disabled selected>Pilih pakej</option><option>1 Set – RM65</option><option>2 Set – RM120</option><option>3 Set – RM160</option></select>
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
open('kim-bam-cos-ms/kbc-ms.html','w').write(html); print(len(html))
