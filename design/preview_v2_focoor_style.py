import base64,re
O='/home/claude/llavero/out/'
def b64(f,m='image/jpeg'): return 'data:%s;base64,%s'%(m,base64.b64encode(open(O+f,'rb').read()).decode())
IMG={k:b64(k+'.jpg') for k in ['k21','k31','k46','k52','k66','k8','poster']}
HERO=b64('hero.mp4','video/mp4'); OPEN=b64('open.mp4','video/mp4')
prev=open('design/preview_form_base.py').read()
# reuse standard form css + js from v1 generator
form_css=re.search(r"css='''\n(.*?)'''",prev,re.S).group(1)
form_js=re.search(r"js=r'''(.*?)'''",prev,re.S).group(1)
css='''*{box-sizing:border-box;margin:0;padding:0}
:root{--nv:#0f2a4a;--bl:#1f6fb2;--bg:#f4f7fb;--ln:#dde5ef;--tx:#1b2430;--mu:#5b6b7d;--rd:#d92d20}
body{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#e9eef5;color:var(--tx);font-size:16px;line-height:1.55}
.page{max-width:420px;margin:0 auto;background:#fff}
h1,h2,h3{font-family:Poppins,"Be Vietnam Pro",Arial,sans-serif;letter-spacing:-.3px}
.c2{color:var(--bl)}
.bar{background:var(--nv);color:#fff;font-size:13px;font-weight:600;text-align:center;padding:8px 10px}
.hd{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-bottom:1px solid var(--ln)}
.logo{font-family:Poppins,sans-serif;font-weight:800;font-size:20px;color:var(--nv)}.logo span{color:var(--bl)}
.hbtn{background:var(--nv);color:#fff;font-weight:700;font-size:14px;text-decoration:none;border-radius:999px;padding:8px 16px}
/* gallery */
.gal{position:relative;background:var(--bg)}
.gtrack{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.gtrack::-webkit-scrollbar{display:none}
.gs{flex:0 0 100%;scroll-snap-align:start;position:relative;height:440px;overflow:hidden}
.gs img,.gs video{width:100%;height:100%;object-fit:cover;display:block}
.gs .gt{position:absolute;left:0;right:0;top:0;padding:18px 18px 60px;background:linear-gradient(rgba(255,255,255,.92),rgba(255,255,255,0));text-align:center}
.gs .gt h3{font-size:25px;line-height:1.15;font-weight:800;color:var(--nv)}.gs .gt p{font-size:13.5px;color:var(--tx);margin-top:4px;font-weight:500}
.gcount{position:absolute;right:12px;bottom:12px;background:rgba(15,42,74,.8);color:#fff;font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px}
.gthumbs{display:flex;gap:6px;padding:8px 12px;overflow-x:auto;background:#fff;scrollbar-width:none}
.gthumbs img{width:58px;height:58px;object-fit:cover;border-radius:8px;border:2px solid transparent;flex:none;cursor:pointer;opacity:.75}.gthumbs img.on{border-color:var(--bl);opacity:1}
/* buy box */
.buy{padding:14px 16px 18px}
.buy h1{font-size:25px;line-height:1.2;font-weight:800;color:var(--nv)}
.prc{display:flex;align-items:baseline;gap:8px;margin:6px 0 2px}.prc b{font-size:28px;color:var(--rd);font-family:Poppins,sans-serif}.prc span{font-size:14px;color:var(--mu)}
.lbl{font-size:14px;font-weight:700;margin:12px 0 6px}.lbl span{font-weight:500;color:var(--mu)}
.cl{display:flex;gap:8px}.cl button{border:1.5px solid var(--ln);background:#fff;border-radius:10px;padding:7px 16px;font:600 14px "Be Vietnam Pro",sans-serif;color:var(--tx);cursor:pointer}.cl button.on{background:var(--nv);border-color:var(--nv);color:#fff}
.bs{display:flex;align-items:center;gap:8px;margin:14px 0 8px;font-size:12px;font-weight:800;letter-spacing:1.5px;color:var(--nv)}.bs::before,.bs::after{content:"";flex:1;height:1px;background:var(--ln)}
.bd{position:relative;display:flex;align-items:center;gap:10px;border:1.5px solid var(--ln);border-radius:14px;padding:12px;margin-bottom:9px;cursor:pointer;background:#fff}
.bd.on{border:2px solid var(--bl);background:#f2f7fd}
.bd .rd{flex:none;width:18px;height:18px;border-radius:50%;border:2px solid #9aa8b8}.bd.on .rd{border:5px solid var(--bl)}
.bd .bt{flex:1}.bd .bt b{display:block;font-size:15px;color:var(--nv)}.bd .bt small{display:block;font-size:12.5px;color:var(--mu)}
.bd .sv{display:inline-block;background:var(--rd);color:#fff;font-size:10.5px;font-weight:800;padding:1px 6px;border-radius:5px;margin-left:6px;vertical-align:2px}
.bd .bp{text-align:right}.bd .bp b{display:block;font-size:17px;color:var(--nv)}.bd .bp s{font-size:12px;color:var(--mu)}
.bd .mp{position:absolute;right:-6px;top:-12px;background:var(--bl);color:#fff;font-size:10.5px;font-weight:800;padding:3px 9px;border-radius:999px;transform:rotate(4deg);box-shadow:0 2px 6px rgba(31,111,178,.35)}
.cta{display:block;width:100%;text-align:center;background:var(--nv);color:#fff;font-weight:800;font-size:17px;text-decoration:none;border-radius:999px;padding:14px;margin-top:6px;border:0;cursor:pointer}
.svc{margin-top:12px;background:var(--bg);border:1px solid var(--ln);border-radius:12px;padding:12px;display:grid;grid-template-columns:1fr 1fr;gap:8px 10px;font-size:13px;color:var(--tx)}
.svc div{display:flex;gap:6px;align-items:center}.svc i{font-style:normal}
/* sections */
.sec{padding:30px 16px}.sec.bg{background:var(--bg)}
.sec h2{font-size:27px;line-height:1.15;font-weight:800;color:var(--nv);text-align:center}
.sec .sub{text-align:center;color:var(--mu);font-size:14.5px;margin:6px 0 16px}
.ban{position:relative;height:430px;overflow:hidden}
.ban img{width:100%;height:100%;object-fit:cover;display:block}
.ban .bt2{position:absolute;left:0;right:0;top:0;padding:22px 18px 70px;background:linear-gradient(rgba(255,255,255,.95) 55%,rgba(255,255,255,0))}
.ban h2{font-size:28px;line-height:1.12;font-weight:800;color:var(--nv)}.ban p{font-size:14px;color:var(--tx);margin-top:6px}
.ic3{display:flex;gap:14px;margin-top:12px}.ic3 div{text-align:center;width:84px;font-size:12px;font-weight:700;color:var(--nv);line-height:1.25}
.ic3 span{display:flex;width:46px;height:46px;margin:0 auto 5px;border:2px solid var(--nv);border-radius:50%;align-items:center;justify-content:center;font-size:20px;background:#fff}
.hub{background:#eef3fa;border-radius:18px;padding:14px}
.hub .ctr{height:260px;border-radius:14px;overflow:hidden;margin-bottom:12px}.hub .ctr img{width:100%;height:100%;object-fit:cover}
.hub .g{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.hub .it{text-align:center}.hub .it img{width:100%;height:120px;object-fit:cover;border-radius:12px;border:2px solid #9fb2c8}
.hub .it b{display:block;font-size:14px;color:var(--nv);margin-top:6px}.hub .it span{font-size:12.5px;color:var(--mu);line-height:1.35;display:block}
.vid{border-radius:16px;overflow:hidden;height:440px}.vid video{width:100%;height:100%;object-fit:cover;display:block}
.steps{margin-top:14px;display:grid;gap:10px}
.step{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--ln);border-radius:12px;padding:10px 12px}
.step em{flex:none;font-style:normal;width:30px;height:30px;border-radius:50%;background:var(--nv);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.step b{display:block;font-size:15px;color:var(--nv)}.step span{font-size:13px;color:var(--mu)}
.use{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.use div{text-align:center;background:#fff;border:1px solid var(--ln);border-radius:12px;padding:12px 4px;font-size:12.5px;font-weight:700;color:var(--nv)}
.use span{display:block;font-size:24px;margin-bottom:4px}
.colr{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.colr div{background:#fff;border:1px solid var(--ln);border-radius:14px;padding:16px 10px;text-align:center}
.sw{width:56px;height:56px;border-radius:50%;margin:0 auto 8px;border:3px solid #fff;box-shadow:0 0 0 1px var(--ln)}
.sw.p{background:linear-gradient(135deg,#f5f7fa,#9aa3ad 55%,#e5e7eb)}.sw.h{background:linear-gradient(135deg,#4b5563,#0b0c0e 60%,#374151)}
.colr b{display:block;color:var(--nv)}.colr span{font-size:12.5px;color:var(--mu)}
.faq details{border:1.5px solid var(--ln);border-radius:12px;padding:12px 14px;margin-bottom:9px;background:#fff}
.faq summary{font-weight:700;color:var(--nv);cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:10px}.faq summary::after{content:"＋";color:var(--bl)}
.faq details[open] summary::after{content:"－"}.faq p{font-size:14px;color:var(--mu);margin-top:8px}
.faqimg{height:220px;border-radius:14px;overflow:hidden;margin-top:6px}.faqimg img{width:100%;height:100%;object-fit:cover}
.age{margin:0 16px 4px;padding:10px 12px;border-radius:10px;background:#fff7ed;border:1px solid #fed7aa;color:#7c2d12;font-size:13px;line-height:1.45}
/* order section (standard form) */
.order{background:var(--bg);padding:26px 12px}
.oh{font-size:26px;font-weight:800;color:var(--nv);text-align:center}
.osub{color:var(--mu)!important;text-align:center}
.kf{border:1.5px solid var(--ln)!important;box-shadow:0 6px 20px rgba(15,42,74,.08)}
/* cam ket */
.ck{padding:24px 16px;background:#fff}
.ck h3{font-size:21px;font-weight:800;color:var(--nv);text-align:center;margin-bottom:14px}
.ckg{display:grid;gap:10px}
.cki{display:flex;gap:12px;align-items:center;background:var(--bg);border-radius:14px;padding:14px}
.cki span{flex:none;width:44px;height:44px;border-radius:12px;background:#fff;border:1.5px solid var(--ln);display:flex;align-items:center;justify-content:center;font-size:22px}
.cki p{font-size:14.5px;color:var(--tx);line-height:1.45}.cki b{color:var(--bl)}
/* footer */
.ft{background:var(--nv);color:#c9d6e5;padding:26px 16px 120px;font-size:14px}
.fl{font-family:Poppins,sans-serif;color:#fff;font-size:22px;font-weight:800;margin-bottom:12px}
.fr{display:flex;gap:10px;margin-bottom:9px;line-height:1.45}.fr i{font-style:normal;flex:none}.fr b{color:#fff;font-weight:600}
.cs{margin:16px 0 8px;font-size:12.5px;font-weight:800;letter-spacing:2px;color:#8fc1ee}
.lk{display:grid;grid-template-columns:1fr 1fr;gap:8px}.lk a{display:block;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:10px;padding:11px 10px;color:#fff;text-decoration:none;font-size:13.5px;font-weight:600}
.cp{margin-top:16px;padding-top:12px;border-top:1px solid rgba(255,255,255,.14);font-size:12.5px;color:#8fa3ba}
'''
# theme the standard form + dock to navy/blue
fcss=form_css.replace('#1f2937','#0f2a4a').replace('#eef1f5','#f2f7fd').replace('#f59e0b','#1f6fb2').replace('#fbbf24','#3d8bd0').replace('#fcd34d','#8fc1ee').replace('#b45309','#0b1f38').replace('#1a1205','#ffffff').replace('#d97706','#d92d20').replace('rgba(245,158,11,','rgba(31,111,178,')
fcss=fcss.replace('.ksub{margin-top:8px;height:46px;border:0;border-radius:12px;','.ksub{margin-top:8px;height:48px;border:0;border-radius:999px;')
fcss=fcss.replace('.md-btn{flex:none;display:flex;align-items:center;gap:4px;text-decoration:none;color:#ffffff;font-weight:800;font-size:16px;padding:13px 16px;border-radius:14px;','.md-btn{flex:none;display:flex;align-items:center;gap:4px;text-decoration:none;color:#ffffff;font-weight:800;font-size:16px;padding:13px 18px;border-radius:999px;')
slides=[('k21','Kecil. Kemas. <span class="c2">Berguna.</span>','Keychain logam yang lain dari yang lain'),
('k31','Pemegang <span class="c2">Boleh Ditanggal</span>','Ada pisau lipat kecil di dalamnya'),
('k46','Alat Mini <span class="c2">Serbaguna</span>','Beberapa alat lipat dalam satu keychain'),
('k8','Badan <span class="c2">Logam Berkilat</span>','Butiran halus, nampak eksklusif'),
('k66','Sentiasa di <span class="c2">Gugusan Kunci</span>','Ringan dan mudah dibawa setiap hari')]
gal=''.join(f'<div class="gs" aria-roledescription="slide"><img src="{IMG[k]}" alt=""><div class="gt"><h3>{h}</h3><p>{p}</p></div></div>' for k,h,p in slides)
thumbs=''.join(f'<img src="{IMG[k]}" data-i="{i}"{" class=\"on\"" if i==0 else ""} alt="">' for i,(k,h,p) in enumerate(slides))
form=re.search(r"form='''(.*?)'''",prev,re.S).group(1)
form=form.replace('<p class="osub">','<p class="sub osub">')
dock=re.search(r"dock='''(.*?)'''",prev,re.S).group(1).replace('%s',IMG['k21'])
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Keychain Multi-Tool Mini | MONNA STORE</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Poppins:wght@700;800&display=swap" rel="stylesheet">
<style>{css}{fcss}</style></head><body><div class="page">
<div class="bar">🚚 Pos PERCUMA untuk 2 unit ke atas · Bayar bila sampai (COD)</div>
<header class="hd"><div class="logo">MONNA <span>STORE</span></div><a class="hbtn" href="#tempah">Tempah</a></header>
<div class="gal"><div class="gtrack" id="gt" aria-roledescription="carousel">{gal}</div><span class="gcount" id="gc">1 / {len(slides)}</span></div>
<div class="gthumbs" id="gth">{thumbs}</div>
<div class="buy">
<h1>Keychain Multi-Tool Mini</h1>
<div class="prc"><b>RM75</b><span>seunit bila ambil 2 unit</span></div>
<p class="lbl">Warna: <span id="cn">Perak</span></p>
<div class="cl" id="cl"><button type="button" class="on">Perak</button><button type="button">Hitam</button></div>
<p class="bs">PILIH PAKEJ &amp; JIMAT</p>
<div id="bds">
<div class="bd" data-i="0"><span class="rd"></span><div class="bt"><b>1 Unit</b><small>+ pos RM5 / RM10 (Sabah, Sarawak)</small></div><div class="bp"><b>RM100</b></div></div>
<div class="bd on" data-i="1"><span class="mp">Paling jimat</span><span class="rd"></span><div class="bt"><b>2 Unit <span class="sv">JIMAT RM50</span></b><small>RM75 seunit · pos PERCUMA</small></div><div class="bp"><b>RM150</b><s>RM200</s></div></div>
<div class="bd" data-i="2"><span class="rd"></span><div class="bt"><b>3 Unit</b><small>Pos PERCUMA</small></div><div class="bp"><b>RM300</b></div></div>
</div>
<a class="cta" href="#tempah" id="buycta">TEMPAH SEKARANG</a>
<div class="svc"><div><i>💵</i>Bayar bila sampai (COD)</div><div><i>🚚</i>Pos percuma 2 unit+</div><div><i>📦</i>Hantar 2–5 hari bekerja</div><div><i>💬</i>Kami telefon untuk sahkan</div></div>
</div>
<div class="ban"><img src="{IMG['k8']}" alt=""><div class="bt2"><h2>Kecil di Tangan, <span class="c2">Besar Gunanya</span></h2><p>Keychain logam dengan alat lipat mini tersembunyi di dalam.</p>
<div class="ic3"><div><span>🔓</span>Tanggal &amp; Buka</div><div><span>🔪</span>Pisau Lipat Mini</div><div><span>🔑</span>Muat di Keychain</div></div></div></div>
<div class="sec"><h2>Direka untuk <span class="c2">Kegunaan Harian</span></h2><p class="sub">Butiran kecil yang menjadikannya berguna.</p>
<div class="hub"><div class="ctr"><img src="{IMG['k21']}" alt=""></div><div class="g">
<div class="it"><img src="{IMG['k31']}" alt=""><b>Pemegang Ditanggal</b><span>Tarik keluar untuk guna alat di dalam.</span></div>
<div class="it"><img src="{IMG['k52']}" alt=""><b>Pisau Lipat Kecil</b><span>Buka parcel, potong tali dan label.</span></div>
<div class="it"><img src="{IMG['k46']}" alt=""><b>Alat Mini</b><span>Beberapa bahagian lipat dalam satu.</span></div>
<div class="it"><img src="{IMG['k66']}" alt=""><b>Gelang Kunci</b><span>Terus sangkut pada kunci anda.</span></div>
</div></div></div>
<div class="sec bg" id="cara"><h2>Tarik, Buka, <span class="c2">Guna</span></h2><p class="sub">Tengok sendiri cara ia dibuka.</p>
<div class="vid"><video src="{OPEN}" poster="{IMG['k31']}" autoplay muted loop playsinline></video></div>
<div class="steps"><div class="step"><em>1</em><div><b>Tarik pemegang keluar</b><span>Bahagian pemegang ditanggal dari badan.</span></div></div>
<div class="step"><em>2</em><div><b>Buka alat lipat</b><span>Pisau kecil dan alat mini untuk kegunaan ringan.</span></div></div>
<div class="step"><em>3</em><div><b>Lipat &amp; pasang semula</b><span>Kembali jadi keychain biasa.</span></div></div></div></div>
<div class="sec"><h2>Sesuai untuk <span class="c2">Rutin Anda</span></h2><p class="sub">Ringan dan sentiasa ada bersama kunci.</p>
<div class="use"><div><span>🏠</span>Rumah</div><div><span>🚗</span>Kereta</div><div><span>💼</span>Kerja</div><div><span>🎁</span>Hadiah</div></div></div>
<div class="ban"><video src="{HERO}" poster="{IMG['poster']}" autoplay muted loop playsinline style="width:100%;height:100%;object-fit:cover;display:block"></video></div>
<div class="sec bg"><h2>Pilih <span class="c2">Warna Anda</span></h2><p class="sub">Dua pilihan, sama-sama nampak eksklusif.</p>
<div class="colr"><div><div class="sw p"></div><b>Perak</b><span>Kilat logam, klasik</span></div><div><div class="sw h"></div><b>Hitam</b><span>Gelap, lebih garang</span></div></div></div>
<div class="sec faq"><h2>Soalan <span class="c2">Lazim</span></h2><p class="sub">&nbsp;</p>
<details><summary>Boleh tanggal pemegang dan guna alat di dalam?</summary><p>Ya. Pemegang boleh ditarik keluar untuk membuka alat lipat mini di dalamnya, kemudian dipasang semula.</p></details>
<details><summary>Ada warna apa?</summary><p>Ada 2 warna: Perak dan Hitam. Pilih warna semasa isi borang.</p></details>
<details><summary>Berapa lama penghantaran?</summary><p>2–5 hari bekerja. Sabah &amp; Sarawak mungkin mengambil masa lebih lama.</p></details>
<details><summary>Macam mana nak bayar?</summary><p>Bayar tunai semasa barang sampai (COD). Kami akan telefon untuk sahkan tempahan dahulu.</p></details>
<div class="faqimg"><img src="{IMG['k46']}" alt=""></div></div>
<p class="age">⚠ Mengandungi pisau lipat kecil. Hanya untuk pembeli berumur 18 tahun ke atas. Gunakan dengan cermat dan bertanggungjawab.</p>
{form}
<section class="ck"><h3>Sebelum anda <span class="c2">tempah</span></h3><div class="ckg">
<div class="cki"><span>📝</span><p>Pastikan maklumat anda diisi dengan <b>lengkap dan tepat</b>.</p></div>
<div class="cki"><span>🚚</span><p>Pesanan akan dihantar dalam <b>2–5 hari bekerja</b> (bergantung pada kawasan/lokasi anda).</p></div>
<div class="cki"><span>📍</span><p><b>Nota:</b> Penghantaran ke <b>kawasan Malaysia Timur (Sabah &amp; Sarawak)</b> mungkin mengambil masa yang lebih lama.</p></div>
</div></section>
<footer class="ft"><p class="fl">MONNA STORE</p>
<p class="fr"><i>🌐</i><span>Website: <b>https://www.lureher.website/drut</b></span></p>
<p class="fr"><i>📍</i><span>Address: Lot 2472 jalan industri 15 kampung baru sungai buloh, 40160 shah alam, selangor</span></p>
<p class="fr"><i>✉</i><span>Mail: <b>takagarden.store@gmail.com</b></span></p>
<p class="cs">CUSTOMER SERVICE</p>
<div class="lk"><a href="#">Returns &amp; Shipping Policy</a><a href="#">Privacy Policy</a><a href="#">Terms of Use</a><a href="#">Contact Us</a></div>
<p class="cp">©2023 Allrights reserved takagarden</p></footer>
{dock}
</div>
{form_js}
<script>
(function(){{
var gt=document.getElementById('gt'),th=[].slice.call(document.querySelectorAll('#gth img')),gc=document.getElementById('gc'),n=th.length;
function idx(){{return Math.round(gt.scrollLeft/gt.clientWidth);}}
gt.addEventListener('scroll',function(){{var i=idx();gc.textContent=(i+1)+' / '+n;th.forEach(function(t,j){{t.classList.toggle('on',j===i);}});}});
th.forEach(function(t,i){{t.onclick=function(){{gt.scrollTo({{left:i*gt.clientWidth,behavior:'smooth'}});}};}});
setInterval(function(){{gt.scrollTo({{left:((idx()+1)%n)*gt.clientWidth,behavior:'smooth'}});}},4000);
var bds=[].slice.call(document.querySelectorAll('.bd')),pkl=document.querySelectorAll('#pk label'),cls=[].slice.call(document.querySelectorAll('#cl button')),fch=document.querySelectorAll('.kvar .chips button');
bds.forEach(function(b,i){{b.onclick=function(){{bds.forEach(function(x){{x.classList.toggle('on',x===b);}});if(pkl[i])pkl[i].click();}};}});
cls.forEach(function(c,i){{c.onclick=function(){{cls.forEach(function(x){{x.classList.toggle('on',x===c);}});document.getElementById('cn').textContent=c.textContent;if(fch[i])fch[i].click();}};}});
document.getElementById('buycta').addEventListener('click',function(){{var c=document.querySelector('#cl button.on'),i=cls.indexOf(c);if(fch[i]&&!fch[i].classList.contains('on'))fch[i].click();var b=document.querySelector('.bd.on');if(b&&pkl[+b.dataset.i])pkl[+b.dataset.i].click();}});
[].forEach.call(pkl,function(l,i){{l.addEventListener('click',function(){{bds.forEach(function(x,j){{x.classList.toggle('on',j===i);}});}});}});
}})();
</script></body></html>'''
open('/home/claude/llavero/lp/keychain-multitool-malaysia-v2.html','w').write(html)
print(len(html)/1e6)
