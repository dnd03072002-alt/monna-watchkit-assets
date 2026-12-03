import base64,re
src=open('/home/claude/llavero/lp/keychain-lp.html').read()
O='/home/claude/llavero/out/'
def b64(f,mime): return 'data:%s;base64,%s'%(mime,base64.b64encode(open(O+f,'rb').read()).decode())
# swap remote media -> embedded
for k in ['k21','k31','k46','k52','k66','k8','poster']:
    src=re.sub(r'https://w\.ladicdn\.com/ladisales/15965/kc-%s-[^"]+'%k, b64(k+'.jpg','image/jpeg'), src)
src=re.sub(r'https://cdn\.jsdelivr\.net/gh/[^"]+/hero\.mp4', b64('hero.mp4','video/mp4'), src)
src=re.sub(r'https://cdn\.jsdelivr\.net/gh/[^"]+/open\.mp4', b64('open.mp4','video/mp4'), src)
src=src.replace('<meta name="ladipage-rules" content="v2">','')
# replace temp form with standard form (preview)
a=src.index('<section class="order" id="tempah">'); b=src.index('</section>',a)+len('</section>')
form='''<section class="order" id="tempah"><h2 class="oh">Tempah sekarang</h2>
<p class="osub">Pilih pakej, isi nama, nombor telefon dan alamat. Kami akan telefon untuk pengesahan.</p>
<form class="kf" id="kpf" novalidate>
  <p class="kl">Pilih pakej</p><div class="pk" id="pk"></div>
  <div class="kvar" data-f="warna"><p class="kl">Warna</p><div class="chips"><button type="button">Perak</button><button type="button">Hitam</button></div></div>
  <div class="g2"><label><span class="kl">Nama</span><input name="name" placeholder="Nama penuh"></label><label><span class="kl">No. telefon</span><input name="phone" inputmode="tel" placeholder="01x-xxx xxxx"></label></div>
  <span class="kl">Negeri &amp; bandar</span><div class="addr"><select name="state"></select><select name="district"><option value="">Bandar</option></select></div>
  <label><span class="kl">Alamat penghantaran</span><input name="message" placeholder="No. rumah, jalan, taman"></label>
  <div class="g2"><label><span class="kl">Poskod</span><input name="postcode" inputmode="numeric" maxlength="5" placeholder="43000"></label><label><span class="kl">Nota (pilihan)</span><input name="nota" placeholder="Nota (pilihan)"></label></div>
  <div class="kp-up"></div><div class="kp-sum"></div><div class="kerr" id="err"></div>
  <button class="ksub" type="submit">HANTAR TEMPAHAN</button>
  <p class="kcod">Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).</p>
  <div class="done" id="done"></div>
</form>
<div class="dbg"><b>Bản xem trước: giá trị gửi về sheet</b><code id="dval">—</code></div></section>'''
src=src[:a]+form+src[b:]
# replace static dock with replica dock
a=src.index('<div class="dock">'); b=src.index('</div></div>',a)+len('</div></div>')
dock='''<div class="md-dock"><div class="md-dk"><img class="md-th" src="%s" alt=""><div class="md-mid"><div class="md-top"><span class="md-tag">PROMO</span><span class="md-dots"><i class="on"></i><i></i><i></i><i></i></span></div><div class="md-ot">
<p class="on"><b>2 unit · RM150</b><small>Pos PERCUMA seluruh Malaysia</small></p>
<p><b>RM75 seunit je</b><small>Bila ambil 2 unit</small></p>
<p><b>Jimat RM50</b><small>Berbanding beli 2 kali 1 unit</small></p>
<p><b>Bayar bila sampai</b><small>COD seluruh Malaysia</small></p>
</div></div><a class="md-btn" href="#tempah">TEMPAH<span>›</span></a></div></div>'''%b64('k21.jpg','image/jpeg')
src=src[:a]+dock+src[b:]
css='''
.osub{color:#a7b0ba;font-size:15px;margin:-4px 2px 12px}
.kf{background:#fff;border-radius:16px;padding:12px 12px 14px;display:flex;flex-direction:column;gap:4px;color:#1d2321;border:1.5px solid #2a2f36}
.kl{display:block;font:800 13.5px/1.3 "Be Vietnam Pro",Arial,sans-serif;color:#1d2321;margin-top:6px}
.kf label{display:flex;flex-direction:column;gap:4px;min-width:0}
.kf input,.kf select{width:100%;font:500 15px "Be Vietnam Pro",Arial,sans-serif;color:#1d2321;background:#fff;border:1.5px solid #b9c2bb;border-radius:8px;height:40px;padding:0 10px;outline:0;min-width:0}
.kf input:focus{border-color:#1f2937}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.addr{display:grid;grid-template-columns:1fr 1fr;border:2px solid #1f2937;border-radius:10px;overflow:hidden;height:40px}
.addr select{border:0;border-radius:0;height:100%;font-weight:800;-webkit-appearance:none;appearance:none;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M0 0h12L6 8z' fill='%23111'/%3E%3C/svg%3E") no-repeat right 10px center;padding-right:26px}
.addr select+select{border-left:1px solid #b9c2bb}
.pk{display:grid;gap:6px}
.pk label{position:relative;display:grid!important;grid-template-columns:18px 1fr auto;gap:9px;align-items:center;border:1.5px solid #b9c2bb;border-radius:10px;padding:7px 10px;background:#fff;cursor:pointer}
.pk label::before{content:"";width:18px;height:18px;border-radius:50%;border:2px solid #7d887f;box-sizing:border-box}
.pk input{position:absolute;opacity:0;pointer-events:none}
.pk label.on{border:2px solid #1f2937;background:#eef1f5}.pk label.on::before{border:5px solid #1f2937}
.pk b{display:block;font-size:15px;font-weight:800;line-height:1.25}.pk small{display:block;font-size:11.5px;color:#46504b;line-height:1.25}
.pk i{font-style:normal;font-weight:800;font-size:17px;color:#d97706}
.pk .hot{position:absolute;right:10px;top:-9px;background:#f59e0b;color:#1a1205;font-size:10px;font-weight:800;padding:0 7px;border-radius:6px;line-height:1.6}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chips button{border:1.5px solid #b9c2bb;background:#fff;border-radius:999px;padding:6px 14px;font:700 13.5px "Be Vietnam Pro",Arial,sans-serif;color:#1d2321;cursor:pointer}
.chips button.on{border:2px solid #1f2937;background:#eef1f5}
.kvar.bad .chips button{border-color:#b42318}
.kp-up{display:none;background:#fff4d1;border:1.5px dashed #d9a800;border-radius:8px;padding:6px 9px;font-size:13px;margin-top:6px}.kp-up.on{display:block}
.kp-sum{background:#fff;border:1.5px solid #1d2321;border-radius:12px;padding:8px 11px;display:grid;gap:2px;font-size:14px;margin-top:6px}
.kp-sum div{display:flex;justify-content:space-between;gap:10px}.kp-sum .free{color:#15803d;font-weight:800}.kp-sum .wait{color:#46504b;font-size:13px}
.kp-sum .tot{border-top:2px dashed #d9ddd6;padding-top:5px;margin-top:2px;font-weight:800;font-size:19px;color:#d97706}
.kerr{color:#b42318;font-size:13.5px;font-weight:700;line-height:1.45}
.bad{border-color:#b42318!important}
.ksub{margin-top:8px;height:46px;border:0;border-radius:12px;background:#f59e0b;color:#1a1205;font:800 17px "Be Vietnam Pro",Arial,sans-serif;box-shadow:0 4px 0 #b45309;cursor:pointer}
.kcod{margin-top:14px;text-align:center;font-size:13px;color:#46504b;line-height:1.35}
.done{display:none;background:#e3f6ec;color:#11593a;border-radius:10px;padding:12px;font-weight:700;font-size:14px;margin-top:8px}
.dbg{margin-top:12px;background:#fff3c4;border:2px dashed #d9a800;border-radius:10px;padding:10px;font-size:12.5px;color:#3b2f00}.dbg code{display:block;margin-top:4px;white-space:pre-wrap;word-break:break-word}
.md-dock{position:fixed;left:50%;transform:translateX(-50%);bottom:0;width:100%;max-width:420px;padding:0 8px 8px;z-index:60}
.md-dk{display:flex;align-items:center;gap:10px;background:#fff;border-radius:18px;padding:8px;box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.06);position:relative;overflow:hidden}
.md-dk::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#1f2937,#f59e0b,#fcd34d,#1f2937);background-size:300% 100%;animation:mdShine 4s linear infinite}
@keyframes mdShine{to{background-position:300% 0}}
.md-th{width:48px;height:48px;border-radius:12px;object-fit:cover;flex:none}
.md-mid{flex:1;min-width:0}.md-top{display:flex;align-items:center;gap:6px;margin-bottom:1px}
.md-tag{background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#1a1205;font-size:10px;font-weight:800;letter-spacing:1px;padding:2px 7px;border-radius:999px;line-height:1.4}
.md-dots{display:flex;gap:3px}.md-dots i{width:5px;height:5px;border-radius:3px;background:#d9ddd6;transition:all .3s}.md-dots i.on{width:14px;background:#1f2937}
.md-ot{position:relative;height:36px;overflow:hidden}
.md-ot p{position:absolute;left:0;right:0;top:0;height:36px;margin:0;opacity:0;transform:translateY(60%);transition:all .45s cubic-bezier(.2,.8,.2,1)}
.md-ot p.on{opacity:1;transform:none}.md-ot p.out{opacity:0;transform:translateY(-60%)}
.md-ot b{display:block;font-size:15.5px;line-height:19px;font-weight:800;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.md-ot small{display:block;font-size:12px;line-height:16px;color:#46504b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.md-btn{flex:none;display:flex;align-items:center;gap:4px;text-decoration:none;color:#1a1205;font-weight:800;font-size:16px;padding:13px 16px;border-radius:14px;background:linear-gradient(135deg,#fbbf24,#f59e0b);box-shadow:0 4px 0 #b45309,0 6px 16px rgba(245,158,11,.35);animation:mdGlow 2s infinite}
.md-btn span{font-size:20px;line-height:1}
@keyframes mdGlow{50%{box-shadow:0 4px 0 #b45309,0 6px 22px rgba(245,158,11,.65)}}
.sn{line-height:1}
'''
src=src.replace('</style>',css+'</style>',1)
js=r'''<script>
(function(){
var PRODUCT='Keychain Multi-Tool Mini';
var PK=[{val:'1 Unit',n:'1 unit',sub:'+ pos RM5 / RM10 (Sabah, Sarawak)',price:100,west:5,east:10},
        {val:'2 Unit',n:'2 unit',sub:'RM75 seunit · pos PERCUMA',price:150,west:0,east:0,hot:'PALING JIMAT'},
        {val:'3 Unit',n:'3 unit',sub:'Pos PERCUMA',price:300,west:0,east:0}];
var CITY={"Johor":["Batu Pahat","Johor Bahru","Kluang","Kota Tinggi","Kulai","Muar","Pasir Gudang","Segamat","Skudai"],"Kedah":["Alor Setar","Jitra","Kulim","Langkawi","Sungai Petani"],"Kelantan":["Kota Bharu","Pasir Mas","Tanah Merah","Tumpat"],"Melaka":["Alor Gajah","Ayer Keroh","Jasin","Melaka"],"Negeri Sembilan":["Nilai","Port Dickson","Seremban","Tampin"],"Pahang":["Bentong","Kuantan","Mentakab","Temerloh"],"Penang":["Bayan Lepas","Bukit Mertajam","Butterworth","George Town"],"Perak":["Ipoh","Kampar","Lumut","Taiping","Teluk Intan"],"Perlis":["Arau","Kangar"],"Sabah":["Keningau","Kota Kinabalu","Lahad Datu","Sandakan","Tawau"],"Sarawak":["Bintulu","Kuching","Miri","Sibu"],"Selangor":["Ampang","Bangi","Kajang","Klang","Petaling Jaya","Puchong","Rawang","Shah Alam","Subang Jaya","Sungai Buloh"],"Terengganu":["Dungun","Kemaman","Kuala Terengganu"],"Wp Kuala Lumpur":["Kuala Lumpur","Cheras","Kepong","Setapak"],"Wp Labuan":["Labuan"],"Wp Putrajaya":["Putrajaya"]};
var F=document.getElementById('kpf'),q=function(s){return F.querySelector(s);},cur=1,pk=document.getElementById('pk'),warna='';
PK.forEach(function(p,i){var l=document.createElement('label');l.innerHTML=(p.hot?'<span class="hot">'+p.hot+'</span>':'')+'<input type="radio" name="pakej"><span><b>'+p.val+'</b><small>'+p.sub+'</small></span><i>RM'+p.price+'</i>';l.onclick=function(e){e.preventDefault();cur=i;calc();};pk.appendChild(l);});
var st=q('select[name=state]'),ct=q('select[name=district]'),pc=q('input[name=postcode]');
st.innerHTML='<option value="">Pilih negeri</option>'+Object.keys(CITY).map(function(s){return '<option>'+s+'</option>';}).join('');
function fillCity(){var l=CITY[st.value]||[];ct.innerHTML='<option value="">Bandar</option>'+l.map(function(c){return '<option>'+c+'</option>';}).join('');}
function pcState(v){var n=parseInt(v.slice(0,2),10);if(v.length<5||isNaN(n))return null;var m=[[1,2,'Perlis'],[5,9,'Kedah'],[10,14,'Penang'],[15,18,'Kelantan'],[20,24,'Terengganu'],[25,28,'Pahang'],[39,39,'Pahang'],[49,49,'Pahang'],[30,36,'Perak'],[40,48,'Selangor'],[63,64,'Selangor'],[68,68,'Selangor'],[50,60,'Wp Kuala Lumpur'],[62,62,'Wp Putrajaya'],[70,73,'Negeri Sembilan'],[75,78,'Melaka'],[79,86,'Johor'],[87,87,'Wp Labuan'],[88,91,'Sabah'],[93,98,'Sarawak']];for(var i=0;i<m.length;i++)if(n>=m[i][0]&&n<=m[i][1])return m[i][2];return null;}
function reg(s){return s?(/Sabah|Sarawak|Labuan/i.test(s)?'east':'west'):null;}
function rm(n){return 'RM'+n;}
[].forEach.call(document.querySelectorAll('.kvar .chips button'),function(b){b.onclick=function(){[].forEach.call(b.parentNode.children,function(x){x.classList.toggle('on',x===b);});warna=b.textContent;b.closest('.kvar').classList.remove('bad');calc();};});
function calc(){
  [].forEach.call(pk.children,function(l,i){l.classList.toggle('on',i===cur);});
  var p=PK[cur],r=reg(st.value),ship=r?p[r]:null,tot=r?p.price+ship:null;
  q('.kp-sum').innerHTML='<div><span>'+p.val+'</span><span>'+rm(p.price)+'</span></div><div><span>Caj pos'+(r?(r==='east'?' (Sabah/Sarawak/Labuan)':' (Semenanjung)'):'')+'</span>'+(r===null?'<span class="wait">Pilih negeri dahulu</span>':ship===0?'<span class="free">PERCUMA</span>':'<span>'+rm(ship)+'</span>')+'</div><div class="tot"><span>Jumlah</span><span>'+(tot===null?'—':rm(tot))+'</span></div>';
  var u=q('.kp-up');u.className='kp-up';if(r&&ship>0){var nx=PK[cur+1];u.innerHTML='💡 Tambah '+rm(nx.price-tot)+' je, dapat <b>'+nx.val+'</b> + <b>penghantaran PERCUMA</b> (jumlah '+rm(nx.price)+').';u.className='kp-up on';}
  var d=p.val+' '+PRODUCT+': RM'+p.price+(ship===null?(p.west>0?' + Shipping fee':' + Free shipping'):ship>0?' + RM'+ship+' Shipping fee':' + Free shipping');
  document.getElementById('dval').textContent='Cột D: '+d+'\nCột K: '+PRODUCT+'\nCột N (màu): '+(warna||'—');
}
st.onchange=function(){fillCity();calc();};
pc.oninput=function(){var v=pc.value.replace(/\D/g,'').slice(0,5);pc.value=v;var g=v.length===5?pcState(v):null;if(g&&!st.value){st.value=g;fillCity();}calc();};
F.onsubmit=function(e){e.preventDefault();var E=[];[].forEach.call(F.querySelectorAll('.bad'),function(x){x.classList.remove('bad');});
  if(!warna){E.push('Sila pilih warna');q('.kvar').classList.add('bad');}
  if(!q('[name=name]').value.trim()){E.push('Sila isi nama anda');q('[name=name]').classList.add('bad');}
  if(q('[name=phone]').value.replace(/\D/g,'').length<9){E.push('Sila isi no. telefon yang betul (contoh: 012-345 6789)');q('[name=phone]').classList.add('bad');}
  if(!st.value){E.push('Sila pilih negeri');q('.addr').classList.add('bad');}else if(!ct.value){E.push('Sila pilih bandar');q('.addr').classList.add('bad');}
  if(!q('[name=message]').value.trim()){E.push('Sila isi alamat penghantaran');q('[name=message]').classList.add('bad');}
  document.getElementById('err').innerHTML=E.map(function(x){return '⚠ '+x;}).join('<br>');
  if(E.length)return;var dn=document.getElementById('done');dn.style.display='block';dn.textContent='(Xem trước) Đơn hợp lệ — trên LadiPage sẽ gửi về sheet.';};
calc();
[].forEach.call(document.querySelectorAll('.sets a'),function(a,i){a.addEventListener('click',function(){cur=i;calc();});});
var ps=[].slice.call(document.querySelectorAll('.md-ot p')),ds=[].slice.call(document.querySelectorAll('.md-dots i')),k=0;
setInterval(function(){var o=ps[k];o.classList.remove('on');o.classList.add('out');setTimeout(function(){o.classList.remove('out');},450);k=(k+1)%ps.length;ps[k].classList.add('on');ds.forEach(function(x,j){x.classList.toggle('on',j===k);});},3000);
document.querySelector('.md-btn').addEventListener('click',function(){cur=1;calc();});
})();
</script>'''
src=src.replace('</body>',js+'</body>')
open('/home/claude/llavero/lp/keychain-multitool-malaysia.html','w').write(src)
print(len(src)/1e6)
