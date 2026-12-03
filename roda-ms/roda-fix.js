/* Roda Pintu Gelangsar - MS: form + dock fix for LadiPage (MONNA STORE) */
(function(){
var PRODUCT='Roda Pintu Gelangsar';
var PK=[{val:'Set 6',n:'6 biji',sub:'Siap 12 skru · + pos RM5 / RM10 (Sabah, Sarawak)',price:29,west:5,east:10},
        {val:'Set 12',n:'12 biji',sub:'Siap 24 skru · pos PERCUMA',price:59,west:0,east:0},
        {val:'Set 18',n:'18 biji',sub:'Siap 36 skru · pos PERCUMA · paling jimat',price:69,west:0,east:0,hot:'PALING JIMAT'}];
var OFFERS=['Set 18 · RM69','RM3.83 sebiji je','+RM10 dapat 6 biji lagi','Pos PERCUMA'];
var SUBS=['Pos PERCUMA seluruh Malaysia','Harga paling jimat dengan Set 18','Naik dari Set 12 ke Set 18','Untuk Set 12 & Set 18'];
var G='#1f5e3b',OR='#e8590c';

var css=''+
'.rf-form>.ladi-form{position:relative!important;height:auto!important;display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:8px;row-gap:5px;align-content:start;padding:12px!important;box-sizing:border-box}'+
'.rf-form>.ladi-form>.ladi-element{position:relative!important;top:auto!important;left:auto!important;width:auto!important;min-width:0;margin:0!important;transform:none!important}'+
'.rf-form .rf-full{grid-column:1 / span 2}.rf-form .rf-c1{grid-column:1}.rf-form .rf-c2{grid-column:2}'+
'.rf-form .rf-lab{height:auto!important;margin-top:4px!important}'+
'.rf-form .rf-lab .ladi-paragraph,.rf-form .rf-lab .ladi-headline{font:800 14px/1.35 "Be Vietnam Pro",Arial,sans-serif!important;color:#1d2321!important;text-align:left!important}'+
'.rf-form .rf-in{height:42px!important}'+
'.rf-form .rf-in .ladi-form-item-container,.rf-form .rf-in .ladi-form-item{height:100%!important}'+
'.rf-form .rf-in .ladi-form-item-background{background:#fff!important;border:1.5px solid #b9c2bb!important;border-radius:8px!important}'+
'.rf-form .rf-in .ladi-form-control{font:500 15.5px "Be Vietnam Pro",Arial,sans-serif!important;color:#1d2321!important;padding:0 10px!important;height:100%!important;width:100%!important;max-width:none!important;background-color:transparent!important}'+
'.rf-form .rf-in select.ladi-form-control{-webkit-appearance:none;appearance:none;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'8\'%3E%3Cpath d=\'M0 0h12L6 8z\' fill=\'%231d2321\'/%3E%3C/svg%3E") no-repeat right 10px center!important;padding-right:26px!important}'+
'.rf-form .rf-in .ladi-form-control::placeholder{color:#8a948e!important}'+
'.rf-form .rf-pk{height:auto!important}'+
'.rf-form .rf-pk .ladi-form-item-container,.rf-form .rf-pk .ladi-form-item{position:static!important;height:auto!important;border:0!important;box-shadow:none!important;background:none!important;padding:0!important}'+
'.rf-form .rf-pk .ladi-form-item-background{display:none!important}'+
'.rf-form .rf-pk .ladi-form-checkbox-box-item{display:grid!important;gap:7px!important;height:auto!important;overflow:visible!important}'+
'.rf-form .rf-pk .ladi-form-checkbox-item{position:relative!important;display:grid!important;grid-template-columns:18px 1fr;gap:9px;align-items:center;margin:0!important;border:1.5px solid #b9c2bb!important;border-radius:10px!important;padding:9px 10px!important;background:#fff!important;cursor:pointer;height:auto!important;width:auto!important;overflow:visible!important}'+
'.rf-form .rf-pk .ladi-form-checkbox-item::before{content:"";width:18px;height:18px;border-radius:50%;border:2px solid #7d887f;box-sizing:border-box;background:#fff}'+
'.rf-form .rf-pk .ladi-form-checkbox-item.on{border:2px solid '+G+'!important;background:#e8f2ea!important}'+
'.rf-form .rf-pk .ladi-form-checkbox-item.on::before{border:5px solid '+G+'}'+
'.rf-form .rf-pk .ladi-form-checkbox-item input{position:absolute!important;opacity:0!important;pointer-events:none!important;width:1px!important;height:1px!important;margin:0!important}'+
'.rf-form .rf-pk .ladi-form-checkbox-item>span{display:flex!important;width:auto!important;justify-content:space-between;align-items:center;gap:8px;pointer-events:none;margin:0!important;white-space:normal!important}'+
'.rf-t{flex:1;min-width:0;text-align:left}.rf-t b{display:block;font:800 15.5px/1.25 "Be Vietnam Pro",Arial,sans-serif;color:#1d2321}'+
'.rf-t small{display:block;font:400 12px/1.35 "Be Vietnam Pro",Arial,sans-serif;color:#46504b}'+
'.rf-p{flex:none;font:800 17px "Be Vietnam Pro",Arial,sans-serif;color:'+OR+'}'+
'.rf-hot{position:absolute;right:10px;top:-9px;background:'+OR+';color:#fff;font:800 10px/1.6 "Be Vietnam Pro",Arial,sans-serif;padding:0 7px;border-radius:6px}'+
'.rf-extra{grid-column:1 / span 2;display:flex;flex-direction:column;gap:5px;margin-top:4px}'+
'.rf-up{display:none;background:#fff4d1;border:1.5px dashed #d9a800;border-radius:8px;padding:7px 9px;font:400 13.5px/1.4 "Be Vietnam Pro",Arial,sans-serif;color:#1d2321}.rf-up.on{display:block}'+
'.rf-sum{background:#fff;border:1.5px solid #1d2321;border-radius:12px;padding:9px 11px;display:grid;gap:3px;font:400 14.5px/1.5 "Be Vietnam Pro",Arial,sans-serif;color:#1d2321}'+
'.rf-sum div{display:flex;justify-content:space-between;gap:10px}.rf-sum .free{color:'+G+';font-weight:800}.rf-sum .wait{color:#46504b;font-size:13.5px}'+
'.rf-sum .tot{border-top:2px dashed #d9ddd6;padding-top:6px;margin-top:2px;font-weight:800;font-size:20px;color:'+OR+'}'+
'.rf-err{display:none;color:#b42318;font:700 14px/1.45 "Be Vietnam Pro",Arial,sans-serif}.rf-err.on{display:block}'+
'.rf-form .rf-bad .ladi-form-item-background{border-color:#b42318!important;box-shadow:0 0 0 1px #b42318!important}'+
'.rf-form .rf-btn{height:50px!important;margin-top:6px!important}'+
'.rf-form .rf-btn .ladi-button-background{background:'+OR+'!important;border-radius:12px!important;box-shadow:0 4px 0 #b8460a!important}'+
'.rf-form .rf-btn .ladi-headline{font:800 18px "Be Vietnam Pro",Arial,sans-serif!important;color:#fff!important}'+
'.rf-off{transition:opacity .45s,transform .45s cubic-bezier(.2,.8,.2,1)!important;animation:none!important}'+'.rf-ot{position:absolute;overflow:hidden;z-index:3}.rf-ot p{position:absolute;left:0;right:0;top:0;margin:0;opacity:0;transform:translateY(60%);transition:opacity .45s,transform .45s cubic-bezier(.2,.8,.2,1)}'+'.rf-ot p.on{opacity:1;transform:none}.rf-ot p.out{opacity:0;transform:translateY(-60%)}'+'.rf-ot b{display:block;font:800 15.5px/19px "Be Vietnam Pro",Arial,sans-serif;color:#1d2321;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+'.rf-ot small{display:block;font:400 12px/16px "Be Vietnam Pro",Arial,sans-serif;color:#46504b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+'.rf-form>.ladi-form>.ladi-element.rf-cod{margin-top:22px!important;height:auto!important}.rf-dk .ladi-box{overflow:hidden}.rf-dk .ladi-box::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;z-index:5;background:linear-gradient(90deg,'+G+','+OR+',#ffb703,'+G+');background-size:300% 100%;animation:rfShine 4s linear infinite}'+
'.rf-dk{border-radius:18px!important;overflow:hidden!important;box-shadow:0 10px 30px rgba(16,40,24,.28)!important}'+
'.rf-dk::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;z-index:5;background:linear-gradient(90deg,'+G+','+OR+',#ffb703,'+G+');background-size:300% 100%;animation:rfShine 4s linear infinite}'+
'@keyframes rfShine{to{background-position:300% 0}}'+
'.rf-cta{animation:rfGlow 2s infinite}@keyframes rfGlow{50%{filter:drop-shadow(0 4px 10px rgba(232,89,12,.55))}}';

function addCss(){if(document.getElementById('rf-css'))return;var s=document.createElement('style');s.id='rf-css';s.textContent=css;document.head.appendChild(s);}
function txt(el){return (el.innerText||el.textContent||'').replace(/\s+/g,' ').trim();}
function $$(s,r){return [].slice.call((r||document).querySelectorAll(s));}
function sp(el,p,v){el.style.setProperty(p,v,'important');}

/* ---------- form ---------- */
var F=null,FM=null,EL={},ORIG=null;
function radios(){return FM?$$('input[type=radio]',FM):[];}
function cur(){var r=radios();for(var i=0;i<r.length;i++)if(r[i].checked)return i;return 2;}
function ctl(k){var e=EL[k];return e?e.querySelector('input,select,textarea'):null;}
function stateVal(){var s=ctl('state');if(!s||!s.value)return '';var o=s.options?s.options[s.selectedIndex]:null;return ((o?o.text:'')+' '+s.value).trim();}
function reg(s){return s?(/Sabah|Sarawak|Labuan/i.test(s)?'east':'west'):null;}
function rm(n){return 'RM'+n;}
function pcState(v){var n=parseInt(v.slice(0,2),10);if(v.length<5||isNaN(n))return null;var m=[[1,2,'Perlis'],[5,9,'Kedah'],[10,14,'Penang'],[15,18,'Kelantan'],[20,24,'Terengganu'],[25,28,'Pahang'],[39,39,'Pahang'],[49,49,'Pahang'],[30,36,'Perak'],[40,48,'Selangor'],[63,64,'Selangor'],[68,68,'Selangor'],[50,60,'Kuala Lumpur'],[62,62,'Putrajaya'],[70,73,'Negeri Sembilan'],[75,78,'Melaka'],[79,86,'Johor'],[87,87,'Labuan'],[88,91,'Sabah'],[93,98,'Sarawak']];for(var i=0;i<m.length;i++)if(n>=m[i][0]&&n<=m[i][1])return m[i][2];return null;}

function classify(el){
  if(el.querySelector('input[type=radio]'))return 'pk';
  if(el.querySelector('.ladi-button')||el.classList.contains('ladi-button')||/^HANTAR TEMPAHAN$/i.test(txt(el)))return 'btn';
  var c=el.querySelector('input,select,textarea');
  if(c){var n=(c.getAttribute('name')||'').toLowerCase(),ph=(c.getAttribute('placeholder')||'')+' '+(c.tagName==='SELECT'&&c.options[0]?c.options[0].text:'');
    if(n==='name'||/Nama penuh/i.test(ph))return 'name';
    if(n==='phone'||/01x/i.test(ph))return 'phone';
    if(n==='state'||/Pilih negeri/i.test(ph))return 'state';
    if(n==='district'||n==='city'||/^\s*Bandar/i.test(ph))return 'city';
    if(n==='address'||n==='message'||/No\. rumah/i.test(ph))return 'addr';
    if(n==='postcode'||/43000/.test(ph))return 'pc';
    if(n==='nota'||n==='note'||/Contoh/i.test(ph))return 'nota';
    return null;}
  var t=txt(el),m=t.match(/^([1-7])\s*\./);if(m)return 'L'+m[1];
  if(/Pilih pakej/i.test(t))return 'L1';
  return null;
}
var PLAN={L1:[1,'full','Pakej'],pk:[2,'full'],L2:[3,'c1','Nama'],L3:[4,'c2','No. telefon'],name:[5,'c1'],phone:[6,'c2'],L4:[7,'full','Negeri & bandar'],state:[8,'c1'],city:[9,'c2'],L5:[10,'full','Alamat'],addr:[11,'full'],L6:[12,'c1','Poskod'],L7:[13,'c2','Nota (tak wajib)'],pc:[14,'c1'],nota:[15,'c2'],btn:[17,'full']};

function findForm(){
  var fs=$$('.ladi-form');for(var i=0;i<fs.length;i++){if(fs[i].querySelector('input[type=radio]'))return fs[i];}
  return fs[0]||null;
}
function snapshot(){ /* original geometry for fit() */
  var o={form:{h:F.offsetHeight,t:F.offsetTop},levels:[]};
  var el=F;
  while(el&&!el.classList.contains('ladi-section')){
    var par=el.parentElement;if(!par)break;
    var sibs=$$(':scope > .ladi-element',par).filter(function(s){return s!==el;}).map(function(s){return {el:s,t:s.offsetTop,h:s.offsetHeight};});
    o.levels.push({el:el,t:el.offsetTop,h:el.offsetHeight,sibs:sibs});
    var nx=par.closest('.ladi-element,.ladi-section');
    if(!nx)break;
    if(nx.classList.contains('ladi-section')){o.section={el:nx,h:nx.offsetHeight};break;}
    el=nx;
  }
  return o;
}
function fit(){
  if(!F||!ORIG||!F.offsetWidth)return;
  var nh=FM.scrollHeight,d=nh-ORIG.form.h;
  sp(F,'height',nh+'px');
  ORIG.levels.forEach(function(L,i){
    if(i>0)sp(L.el,'height',(L.h+d)+'px');
    var top=L.t,bot=L.t+L.h;
    L.sibs.forEach(function(s){
      if(s.t>=bot-2)sp(s.el,'top',(s.t+d)+'px');
      else if(s.t<=top+60&&s.t+s.h>=bot-120&&s.h<L.h+200){
        var dd=d;if(i===0&&EL.btn&&s.el.offsetWidth<(ORIG.section?ORIG.section.el.offsetWidth-8:9999)){dd=(F.offsetTop+EL.btn.offsetTop+EL.btn.offsetHeight+14)-s.t-s.h;}
        sp(s.el,'height',(s.h+dd)+'px');
        if(!s.kids)s.kids=$$('.ladi-element',s.el).filter(function(k){return k.offsetHeight>=s.h-4;}).map(function(k){return {el:k,h:k.offsetHeight};});
        s.kids.forEach(function(k){sp(k.el,'height',(k.h+dd)+'px');});}
    });
  });
  if(ORIG.section)sp(ORIG.section.el,'height',(ORIG.section.h+d)+'px');
}
function alignToBox(){ /* if a background box encloses the form, align the form to it */
  var L=ORIG.levels[0];if(!L)return;var best=null;
  var secW=(ORIG.section?ORIG.section.el.offsetWidth:F.parentElement.offsetWidth)||420;
  L.sibs.forEach(function(s){var r=s.el,w=r.offsetWidth;if(w>200&&w<secW-8&&s.t<=L.t+60&&s.t+s.h>=L.t+L.h-120&&!r.querySelector('.ladi-form')){if(!best||w<best.offsetWidth)best=r;}});
  if(best){sp(F,'left',best.offsetLeft+'px');sp(F,'width',best.offsetWidth+'px');}
}
var last='';
function calc(){
  if(!FM)return;
  var p=PK[cur()],sv=stateVal(),pce=ctl('pc'),pv=pce?pce.value.replace(/\D/g,''):'',g=pv.length===5?pcState(pv):null;
  var r=reg(sv)||(g?reg(g):null),ship=r?p[r]:null,tot=r?p.price+ship:null;
  radios().forEach(function(x){var it=x.closest('.ladi-form-checkbox-item');if(it)it.classList.toggle('on',x.checked);});
  radios().forEach(function(x,j){var q=PK[j];if(!q)return;var sh=r?q[r]:(q.west>0?null:0),t=q.val+' '+PRODUCT+': RM'+q.price+(sh===null?' + Shipping fee':sh>0?' + RM'+sh+' Shipping fee':' + Free shipping');if(x.value!==t){x.value=t;x.setAttribute('value',t);}});
  var key=[cur(),r].join('|');if(key===last)return;last=key;
  var sm=FM.querySelector('.rf-sum');if(sm)sm.innerHTML='<div><span>'+p.val+' ('+p.n+')</span><span>'+rm(p.price)+'</span></div><div><span>Caj pos'+(r?(r==='east'?' (Sabah/Sarawak/Labuan)':' (Semenanjung)'):'')+'</span>'+(r===null?'<span class="wait">Pilih negeri dahulu</span>':ship===0?'<span class="free">PERCUMA</span>':'<span>'+rm(ship)+'</span>')+'</div><div class="tot"><span>Jumlah (COD)</span><span>'+(tot===null?'—':rm(tot))+'</span></div>';
  var u=FM.querySelector('.rf-up');if(u){u.className='rf-up';if(r&&ship>0){var nx=PK[cur()+1];u.innerHTML='💡 Tambah '+rm(nx.price-tot)+' je, dapat <b>'+nx.val+'</b> + <b>pos PERCUMA</b>.';u.className='rf-up on';}}
  setTimeout(fit,30);
}
function pick(i){var r=radios();r.forEach(function(x,j){x.checked=(j===i);});if(r[i])r[i].dispatchEvent(new Event('change',{bubbles:true}));last='';calc();}
function setState(name){var s=ctl('state');if(!s||!s.options)return;var w=name.toLowerCase();for(var i=0;i<s.options.length;i++){var o=s.options[i];if(o.value&&o.text.toLowerCase().indexOf(w)>=0){s.value=o.value;s.dispatchEvent(new Event('change',{bubbles:true}));return;}}}
function buildForm(){
  FM=findForm();if(!FM)return false;F=FM.closest('.ladi-element')||FM.parentElement;
  if(F.getAttribute('data-rf'))return true;
  if(!F.offsetWidth)return false;
  ORIG=snapshot();alignToBox();
  F.setAttribute('data-rf','1');F.classList.add('rf-form');
  $$(':scope > .ladi-element',FM).forEach(function(el){
    var k=classify(el);if(!k){el.style.order=18;el.classList.add('rf-full');if(/hubungi anda/i.test(txt(el)))el.classList.add('rf-cod');return;}
    if(EL[k]&&k[0]==='L'){sp(el,'display','none');return;}
    EL[k]=el;var pl=PLAN[k];if(!pl)return;
    el.style.order=pl[0];el.classList.add('rf-'+pl[1]);
    if(k[0]==='L'){el.classList.add('rf-lab');var t=el.querySelector('.ladi-paragraph,.ladi-headline');if(t&&pl[2])t.textContent=pl[2];}
    else if(k==='pk')el.classList.add('rf-pk');
    else if(k==='btn')el.classList.add('rf-btn');
    else el.classList.add('rf-in');
  });
  radios().forEach(function(x,i){var it=x.closest('.ladi-form-checkbox-item'),s=it&&it.querySelector('span'),p=PK[i];if(!it||!p)return;
    if(s)s.innerHTML='<span class="rf-t"><b>'+p.val+' · '+p.n+'</b><small>'+p.sub+'</small></span><b class="rf-p">RM'+p.price+'</b>';
    if(p.hot){var h=document.createElement('em');h.className='rf-hot';h.textContent=p.hot;it.appendChild(h);}
    it.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();pick(i);},true);});
  var x=document.createElement('div');x.className='rf-extra';x.style.order=16;x.innerHTML='<div class="rf-up"></div><div class="rf-sum"></div><div class="rf-err"></div>';FM.appendChild(x);
  var pce=ctl('pc');if(pce){pce.setAttribute('inputmode','numeric');pce.setAttribute('maxlength','5');pce.addEventListener('input',function(){var v=pce.value.replace(/\D/g,'').slice(0,5);if(v!==pce.value)pce.value=v;var g=v.length===5?pcState(v):null,s=ctl('state');if(g&&s&&!s.value)setState(g);last='';calc();});}
  var ph=ctl('phone');if(ph)ph.setAttribute('inputmode','tel');
  if(!radios().some(function(r){return r.checked;}))pick(2);
  document.addEventListener('change',function(e){if(FM.contains(e.target)){last='';calc();}},true);
  document.addEventListener('input',function(e){var b=e.target.closest&&e.target.closest('.rf-bad');if(b)b.classList.remove('rf-bad');},true);
  document.addEventListener('click',function(e){
    var b=EL.btn&&EL.btn.contains(e.target);if(!b)return;
    var E=[],bad=[];
    function chk(k,ok,msg){if(!ok){E.push(msg);if(EL[k])bad.push(EL[k]);}}
    var nm=ctl('name'),phn=ctl('phone'),st=ctl('state'),ct=ctl('city'),ad=ctl('addr');
    chk('name',nm&&nm.value.trim(),'Sila isi nama');
    chk('phone',phn&&phn.value.replace(/\D/g,'').length>=9,'Sila isi nombor telefon yang betul');
    chk('state',st&&st.value,'Sila pilih negeri');
    chk('city',!ct||ct.value.trim(),'Sila isi bandar');
    chk('addr',ad&&ad.value.trim(),'Sila isi alamat');
    $$('.rf-bad',FM).forEach(function(z){z.classList.remove('rf-bad');});
    var er=FM.querySelector('.rf-err');
    if(E.length){e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();bad.forEach(function(z){z.classList.add('rf-bad');});if(er){er.innerHTML=E.map(function(m){return '⚠ '+m;}).join('<br>');er.className='rf-err on';}if(bad[0])bad[0].scrollIntoView({behavior:'smooth',block:'center'});setTimeout(fit,30);return;}
    if(er)er.className='rf-err';last='';calc();
  },true);
  last='';calc();fit();
  return true;
}

/* ---------- dock (rotating offers) ---------- */
var DK=null,PAIRS=[],di=0;
function leafByText(t){var c=$$('.ladi-paragraph,.ladi-headline');for(var i=0;i<c.length;i++){if(txt(c[i])===t)return c[i].closest('.ladi-element');}return null;}
function buildDock2(){
  var pr=leafByText('PROMO');if(!pr)return false;
  var grp=pr.parentElement;var btn=null;
  $$('.ladi-element',grp.closest('.ladi-element')||grp).forEach(function(e){if(!btn&&/^TEMPAH/.test(txt(e))&&e.querySelector('.ladi-button,.ladi-headline'))btn=e;});
  if(!btn)$$('.ladi-element',grp).forEach(function(e){if(!btn&&/^TEMPAH/.test(txt(e)))btn=e;});
  var ot=document.createElement('div');ot.className='rf-ot';
  var L=pr.offsetLeft-4,T=pr.offsetTop+pr.offsetHeight+3,W=(btn?btn.offsetLeft:grp.offsetWidth-120)-L-8;
  ot.style.cssText='left:'+L+'px;top:'+T+'px;width:'+W+'px;height:36px';
  ot.innerHTML=OFFERS.map(function(o,i){return '<p><b>'+o+'</b><small>'+SUBS[i].replace('&','&amp;')+'</small></p>';}).join('');
  grp.appendChild(ot);
  var ps=$$('p',ot),k=0;ps[0].classList.add('on');
  setInterval(function(){var o=ps[k];o.classList.remove('on');o.classList.add('out');setTimeout(function(){o.classList.remove('out');},450);k=(k+1)%ps.length;ps[k].classList.add('on');},3000);
  var box=null;$$('.ladi-element',grp).forEach(function(e){if(!box&&e.querySelector('.ladi-box')&&e.offsetWidth>grp.offsetWidth*0.8)box=e;});if(box)box.classList.add('rf-dk');
  if(btn){btn.classList.add('rf-cta');btn.addEventListener('click',function(){setTimeout(function(){pick(2);},50);});}
  DK=grp;return true;
}
function buildDock(){
  if(DK)return true;
  var obs=OFFERS.map(leafByText);if(obs.some(function(x){return !x;}))return buildDock2();
  var oss=SUBS.map(leafByText);
  PAIRS=obs.map(function(ob,i){
    var tgt=ob;
    while(tgt.parentElement){var p=tgt.parentElement.closest('.ladi-element');if(!p)break;var other=obs.some(function(o,j){return j!==i&&p.contains(o);});if(other)break;tgt=p;}
    var els=[tgt,ob];if(oss[i])els.push(oss[i]);
    els.forEach(function(e){e.classList.add('rf-off');});
    $$('.ladi-element',tgt).forEach(function(e){sp(e,'opacity','1');sp(e,'animation','none');});
    return {tgt:tgt,els:els};
  });
  /* dock container = smallest element containing all offers + PROMO */
  var c=PAIRS[0].tgt.parentElement&&PAIRS[0].tgt.parentElement.closest('.ladi-element,.ladi-section');
  while(c&&!(OFFERS.every(function(o){return txt(c).indexOf(o)>=0;})&&/PROMO/.test(txt(c))&&/TEMPAH/.test(txt(c))))c=c.parentElement&&c.parentElement.closest('.ladi-element,.ladi-section');
  DK=c||PAIRS[0].tgt.parentElement;
  var box=null;$$(':scope > .ladi-element',DK).forEach(function(e){if(!box&&e.querySelector('.ladi-box')&&e.offsetWidth>DK.offsetWidth*0.8)box=e;});
  if(box){box.classList.add('rf-dk');sp(box,'position','absolute');}
  $$('.ladi-button,.ladi-element',DK).forEach(function(e){if(/^TEMPAH/.test(txt(e))&&e.offsetWidth<200&&!e.querySelector('.ladi-element .ladi-button'))e.classList.add('rf-cta');});
  show(0);setInterval(function(){show((di+1)%PAIRS.length);},3000);
  DK.addEventListener('click',function(e){var t=e.target.closest('.ladi-element');if(t&&/TEMPAH/.test(txt(t)))setTimeout(function(){pick(2);},50);});
  return true;
}
function show(n){
  PAIRS.forEach(function(p,i){
    var on=i===n,out=i===di&&i!==n;
    sp(p.tgt,'opacity',on?'1':'0');sp(p.tgt,'transform',on?'translateY(0)':out?'translateY(-60%)':'translateY(60%)');
    p.els.forEach(function(e){if(e!==p.tgt){sp(e,'opacity','1');}});
  });
  di=n;
}

/* ---------- "Pilih set" tiles ---------- */
function tiles(){
  document.addEventListener('click',function(e){
    var t=e.target;if(!t.closest||(FM&&FM.contains(t))||(DK&&DK.contains(t)))return;
    var el=t.closest('.ladi-element');
    for(var k=0;el&&k<5;k++){var s=txt(el),hit=['RM29','RM59','RM69'].filter(function(x){return s.indexOf(x)>=0;});
      if(hit.length===1&&/biji/.test(s)&&s.length<60){var i=['RM29','RM59','RM69'].indexOf(hit[0]);setTimeout(function(){pick(i);},50);return;}
      if(hit.length>1)return;el=el.parentElement&&el.parentElement.closest('.ladi-element');}
  });
}

var tries=0;
function init(){
  addCss();
  var a=buildForm(),b=buildDock();
  if((!a||!b)&&tries++<40){setTimeout(init,250);return;}
  if(a){setInterval(function(){calc();fit();},500);window.addEventListener('load',fit);}
}
tiles();
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
