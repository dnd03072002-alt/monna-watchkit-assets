V='https://cdn.jsdelivr.net/gh/dnd03072002-alt/monna-watchkit-assets@457ccc5e7ca19b211d5bdb6baa7c4e496c671370/keychain-ms/'
I={'k21':'kc-k21-20261203080027069-muy4f.jpg','k31':'kc-k31-20261203080028522-HD083.jpg','k46':'kc-k46-20261203080045810-gS67h.jpg','k52':'kc-k52-20261203080050429-ju9Xq.jpg','k66':'kc-k66-20261203080052557-jCVqx.jpg','k8':'kc-k8-20261203080053878-WuE3-.jpg','poster':'kc-poster-20261203080055100-WqwuD.jpg'}
im=lambda k:'https://w.ladicdn.com/ladisales/15965/'+I[k]
STATES=["Johor","Kedah","Kelantan","Melaka","Negeri Sembilan","Pahang","Penang","Perak","Perlis","Sabah","Sarawak","Selangor","Terengganu","Wp Kuala Lumpur","Wp Labuan","Wp Putrajaya"]
css='''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Be Vietnam Pro",Arial,sans-serif;background:#0b0c0e;color:#e9ecef;font-size:17px;line-height:1.55}
.page{max-width:420px;margin:0 auto;background:#121417}
.bar{background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#1a1205;font-size:13.5px;font-weight:800;text-align:center;padding:8px 10px}
.hd{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;background:#121417;border-bottom:1px solid #262a30}
.logo{font-weight:800;font-size:21px;letter-spacing:1px;color:#f3f4f6}
.hbtn{display:inline-block;background:#f59e0b;color:#1a1205;font-weight:800;font-size:14px;text-decoration:none;border-radius:10px;padding:9px 14px;box-shadow:0 3px 0 #b45309}
.hero{position:relative;height:600px;overflow:hidden;background:#000}
.hv{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.hcap{position:absolute;left:0;right:0;bottom:0;padding:110px 16px 20px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.9))}
.hk{display:inline-block;border:1px solid #fbbf24;color:#fbbf24;font-size:12.5px;font-weight:800;letter-spacing:1.5px;padding:4px 10px;border-radius:999px;margin-bottom:10px}
h1{font-size:32px;line-height:1.15;font-weight:800;color:#fff}
.hp{display:inline-block;margin-top:12px;background:#fff;color:#111;font-weight:700;padding:4px 14px;border-radius:10px;font-size:16px}
.hp b{color:#d97706;font-size:26px;font-weight:800}
.hchips{display:flex;gap:6px;margin-top:10px;flex-wrap:wrap}
.hchips span{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:3px 10px;font-size:13.5px;font-weight:700;color:#fff}
.pad{padding:16px;background:#121417}
.cta{display:block;text-align:center;background:linear-gradient(135deg,#fbbf24,#f59e0b);color:#1a1205;font-weight:800;font-size:20px;text-decoration:none;border-radius:12px;padding:15px;box-shadow:0 4px 0 #b45309}
.plink{display:block;text-align:center;margin-top:10px;font-weight:700;color:#fbbf24;text-decoration:none;font-size:15px}
.st{padding:28px 16px 10px;background:#121417}
.st p{font-size:12.5px;font-weight:800;letter-spacing:2px;color:#fbbf24}
.st h2{font-size:26px;line-height:1.2;font-weight:800;color:#fff;margin-top:4px}
.how{padding:6px 16px 22px;background:#121417}
.hvid{display:block;width:100%;height:480px;object-fit:cover;border-radius:16px;background:#000}
.stp{display:flex;gap:12px;align-items:flex-start;margin-top:14px}
.sn{flex:none;width:34px;height:34px;border-radius:50%;background:#f59e0b;color:#1a1205;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:16px}
.stp b{display:block;font-size:17px;color:#fff;line-height:1.3}
.stp span{display:block;font-size:14.5px;color:#a7b0ba;line-height:1.4;margin-top:2px}
.fbs{display:grid;gap:14px;padding:6px 14px 24px;background:#121417}
.fb{background:#1b1e23;border:1px solid #2a2f36;border-radius:16px;overflow:hidden}
.fm{display:block;width:100%;height:300px;object-fit:cover}
.fbt{position:relative;padding:14px 16px 16px}
.n{position:absolute;top:-20px;right:14px;width:40px;height:40px;border-radius:50%;background:#f59e0b;color:#1a1205;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:15px;border:3px solid #1b1e23}
.fk{font-size:11.5px;font-weight:800;letter-spacing:1.5px;color:#8b95a1}
.f{font-size:16.5px;font-weight:700;color:#c9ced6;line-height:1.4;margin-top:2px}
.arr{color:#fbbf24;font-weight:800;font-size:17px;line-height:1;margin:6px 0}
.bk{font-size:11.5px;font-weight:800;letter-spacing:1.5px;color:#fbbf24}
.b{font-size:20px;font-weight:800;color:#fff;line-height:1.3;margin-top:2px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:0 14px 24px;background:#121417}
.col{background:#1b1e23;border:1px solid #2a2f36;border-radius:14px;padding:14px;text-align:center}
.sw{width:54px;height:54px;border-radius:50%;margin:0 auto 8px;border:2px solid #3a414a}
.sw.p{background:linear-gradient(135deg,#f5f7fa,#9aa3ad 55%,#e5e7eb)}.sw.h{background:linear-gradient(135deg,#4b5563,#0b0c0e 60%,#374151)}
.col b{display:block;font-size:17px;color:#fff}.col span{font-size:13px;color:#a7b0ba}
.sets{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:8px 14px 24px;background:#121417}
.sets a{position:relative;display:flex;flex-direction:column;align-items:center;text-decoration:none;color:#fff;background:#1b1e23;border:1.5px solid #2f353d;border-radius:14px;padding:14px 4px 12px}
.sets b{font-size:34px;line-height:1;color:#fff}.sets small{font-size:13px;color:#a7b0ba}
.sets em{font-style:normal;font-size:21px;font-weight:800;color:#fbbf24;margin-top:6px}.sets i{font-style:normal;font-size:12px;font-weight:700;color:#a7b0ba;text-align:center}
.sets a.best{border:2px solid #f59e0b;background:#241d10}
.bt{position:absolute;top:-10px;background:#f59e0b;color:#1a1205;font-size:10.5px;font-weight:800;padding:2px 8px;border-radius:6px}
.age{margin:0 14px 22px;padding:12px 14px;border-radius:12px;background:#1b1e23;border:1px dashed #4b5563;color:#c9ced6;font-size:14px;line-height:1.45}
.order{background:#15181c;padding:24px 12px}
.oh{font-size:24px;font-weight:800;color:#fff;margin-bottom:10px}
.of{background:#fff;border-radius:16px;padding:12px;display:flex;flex-direction:column;gap:5px;color:#111}
.of label,.lg{font-size:14px;font-weight:800;margin-top:4px;color:#111}
.pkr{display:flex;align-items:center;gap:8px;border:1.5px solid #c7ccd3;border-radius:10px;padding:8px 10px;font-size:14.5px!important;margin-top:0!important}
.pkr input{width:18px;height:18px;accent-color:#f59e0b;flex:none}
.of input[type=text],.of input[type=tel],.of select{width:100%;font:500 15.5px "Be Vietnam Pro",Arial,sans-serif;color:#111;background:#fff;border:1.5px solid #c7ccd3;border-radius:8px;padding:9px 10px;outline:0}
.sub{margin-top:10px;width:100%;border:0;background:#f59e0b;color:#1a1205;font:800 18px "Be Vietnam Pro",Arial,sans-serif;padding:13px;border-radius:12px;box-shadow:0 4px 0 #b45309;cursor:pointer}
.ck{background:#15181c;padding:6px 14px 26px}
.ck h3{font-size:20px;font-weight:800;color:#fff;margin:0 2px 12px}
.ci{display:flex;gap:12px;align-items:flex-start;background:#1f2329;border:1px solid #2f353d;border-left:4px solid #f59e0b;border-radius:12px;padding:13px 14px;margin-bottom:10px}
.cic{flex:none;width:38px;height:38px;border-radius:10px;background:#2a2410;color:#fbbf24;font-size:20px;display:flex;align-items:center;justify-content:center}
.ci p{font-size:15px;color:#d1d5db;line-height:1.45}.ci p b{color:#fbbf24}
.ft{background:#0b0c0e;color:#a7b0ba;padding:26px 16px 120px;font-size:14px;border-top:1px solid #23272d}
.fl{color:#fff;font-size:22px;font-weight:800;letter-spacing:1px;margin-bottom:12px}
.fr{display:flex;gap:10px;margin-bottom:9px;line-height:1.45}.fr i{font-style:normal;flex:none;color:#fbbf24}
.fr b{color:#e5e7eb;font-weight:600}
.cs{margin:16px 0 8px;font-size:12.5px;font-weight:800;letter-spacing:2px;color:#fbbf24}
.lk{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.lk a{display:block;background:#17191d;border:1px solid #2a2f36;border-radius:10px;padding:11px 10px;color:#e5e7eb;text-decoration:none;font-size:13.5px;font-weight:600}
.cp{margin-top:16px;padding-top:12px;border-top:1px solid #23272d;font-size:12.5px;color:#6b7280}
.dock{position:fixed;left:0;right:0;bottom:0;max-width:420px;margin:0 auto;padding:0 8px 8px;z-index:60}
.dk{display:flex;align-items:center;gap:10px;background:#fff;border-radius:18px;padding:8px;border-top:3px solid #f59e0b}
.dth{width:48px;height:48px;border-radius:12px;object-fit:cover;flex:none}
.dmid{flex:1;min-width:0}
.dtag{display:inline-block;background:#f59e0b;color:#1a1205;font-size:10px;font-weight:800;letter-spacing:1px;padding:1px 7px;border-radius:999px}
.ob{font-size:15px;font-weight:800;color:#111;line-height:1.3}
.dbtn{flex:none;text-decoration:none;color:#1a1205;font-weight:800;font-size:16px;padding:13px 16px;border-radius:14px;background:#f59e0b;box-shadow:0 4px 0 #b45309}'''
P='Keychain Multi-Tool Mini'
cards=[('k21','Saiz mini, terus sangkut pada gugusan kunci anda','Sentiasa ada bila perlu, tak makan ruang dalam poket'),
('k31','Pemegang boleh ditanggal, ada pisau lipat kecil di dalam','Buka kotak parcel, potong tali atau label dengan cepat'),
('k46','Alat lipat mini dengan beberapa bahagian','Satu keychain, beberapa kegunaan kecil setiap hari'),
('k8','Badan logam berkilat dengan butiran halus','Nampak lain dari keychain biasa, sesuai jadi hadiah'),
('k66','Gelang kunci kukuh, dibawa ke mana-mana','Kunci kereta, rumah dan alat kecil dalam satu genggaman')]
fb=''.join(f'<div class="fb"><img class="fm" src="{im(k)}" alt=""><div class="fbt"><span class="n">0{i}</span><p class="fk">CIRI</p><p class="f">{f}</p><p class="arr">↓</p><p class="bk">MANFAAT UNTUK ANDA</p><p class="b">{b}</p></div></div>' for i,(k,f,b) in enumerate(cards,1))
html=f'''<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="ladipage-rules" content="v2"><title>{P} | MONNA STORE</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style></head><body><div class="page">
<div class="bar">🚚 Pos PERCUMA untuk 2 unit ke atas · Bayar bila sampai (COD)</div>
<header class="hd"><div class="logo">MONNA STORE</div><a class="hbtn" href="#tempah">TEMPAH</a></header>
<section class="hero"><video class="hv" src="{V}hero.mp4" poster="{im('poster')}" autoplay muted loop playsinline></video>
<div class="hcap"><p class="hk">KEYCHAIN MULTI-TOOL MINI</p><h1>Keychain yang orang<br>akan tanya: "Beli kat mana?"</h1><p class="hp">2 unit <b>RM150</b></p><p class="hchips"><span>Badan logam</span><span>Pisau lipat kecil</span><span>Muat di keychain</span></p></div></section>
<div class="pad"><a class="cta" href="#tempah">TEMPAH SEKARANG ›</a><a class="plink" href="#cara">▶ Tengok cara ia dibuka</a></div>
<div class="st" id="cara"><p>CARA GUNA</p><h2>Tarik, buka, guna. Lipat semula.</h2></div>
<div class="how"><video class="hvid" src="{V}open.mp4" poster="{im('k31')}" autoplay muted loop playsinline></video>
<div class="stp"><span class="sn">1</span><div><b>Tarik pemegang keluar</b><span>Bahagian pemegang ditanggal dari badan keychain.</span></div></div>
<div class="stp"><span class="sn">2</span><div><b>Buka alat lipat di dalamnya</b><span>Ada pisau lipat kecil dan alat mini untuk kegunaan ringan.</span></div></div>
<div class="stp"><span class="sn">3</span><div><b>Lipat dan pasang semula</b><span>Kembali jadi keychain biasa pada gugusan kunci anda.</span></div></div></div>
<div class="st"><p>CIRI &amp; MANFAAT</p><h2>Kecil di tangan, banyak gunanya</h2></div>
<div class="fbs">{fb}</div>
<div class="st"><p>PILIHAN WARNA</p><h2>Perak atau Hitam</h2></div>
<div class="cols"><div class="col"><div class="sw p"></div><b>Perak</b><span>Kilat logam, nampak klasik</span></div><div class="col"><div class="sw h"></div><b>Hitam</b><span>Gelap, nampak lebih garang</span></div></div>
<div class="st"><p>PILIH SET</p><h2>Lebih jimat bila ambil 2</h2></div>
<div class="sets">
<a href="#tempah"><b>1</b><small>unit</small><em>RM100</em><i>+ pos</i></a>
<a href="#tempah" class="best"><span class="bt">Paling jimat</span><b>2</b><small>unit</small><em>RM150</em><i>RM75 seunit · pos percuma</i></a>
<a href="#tempah"><b>3</b><small>unit</small><em>RM300</em><i>Pos percuma</i></a>
</div>
<p class="age">⚠ Mengandungi pisau lipat kecil. Hanya untuk pembeli berumur 18 tahun ke atas. Gunakan dengan cermat dan bertanggungjawab.</p>
<section class="order" id="tempah"><h2 class="oh">Tempah sekarang</h2>
<form class="of">
<p class="lg">Pilih pakej</p>
<label class="pkr"><input type="radio" name="pakej" value="1 Unit"> 1 Unit · RM100</label>
<label class="pkr"><input type="radio" name="pakej" value="2 Unit" checked> 2 Unit · RM150</label>
<label class="pkr"><input type="radio" name="pakej" value="3 Unit"> 3 Unit · RM300</label>
<label for="f-name">Nama</label><input id="f-name" name="name" type="text" placeholder="Nama penuh">
<label for="f-phone">No. telefon</label><input id="f-phone" name="phone" type="tel" placeholder="01x-xxx xxxx">
<label for="f-state">Negeri</label><select id="f-state" name="state"><option value="" disabled selected>Pilih negeri</option>{''.join(f'<option>{s}</option>' for s in STATES)}</select>
<label for="f-addr">Alamat</label><input id="f-addr" name="address" type="text" placeholder="No. rumah, jalan, taman">
<button type="submit" class="sub">HANTAR TEMPAHAN</button>
</form></section>
<section class="ck"><h3>Sebelum anda tempah</h3>
<div class="ci"><span class="cic">📝</span><p>Pastikan maklumat anda diisi dengan <b>lengkap dan tepat</b>.</p></div>
<div class="ci"><span class="cic">🚚</span><p>Pesanan akan dihantar dalam <b>2–5 hari bekerja</b> (bergantung pada kawasan/lokasi anda).</p></div>
<div class="ci"><span class="cic">📍</span><p><b>Nota:</b> Penghantaran ke <b>kawasan Malaysia Timur (Sabah &amp; Sarawak)</b> mungkin mengambil masa yang lebih lama.</p></div>
</section>
<footer class="ft"><p class="fl">MONNA STORE</p>
<p class="fr"><i>🌐</i><span>Website: <b>https://www.lureher.website/drut</b></span></p>
<p class="fr"><i>📍</i><span>Address: Lot 2472 jalan industri 15 kampung baru sungai buloh, 40160 shah alam, selangor</span></p>
<p class="fr"><i>✉</i><span>Mail: <b>takagarden.store@gmail.com</b></span></p>
<p class="cs">CUSTOMER SERVICE</p>
<div class="lk"><a href="#">Returns &amp; Shipping Policy</a><a href="#">Privacy Policy</a><a href="#">Terms of Use</a><a href="#">Contact Us</a></div>
<p class="cp">©2023 Allrights reserved takagarden</p></footer>
<div class="dock"><div class="dk"><img class="dth" src="{im('k21')}" alt=""><div class="dmid"><p class="dtag">PROMO</p><p class="ob">2 unit · RM150</p></div><a class="dbtn" href="#tempah">TEMPAH ›</a></div></div>
</div></body></html>'''
open('/home/claude/llavero/lp/keychain-lp.html','w').write(html); print(len(html))
