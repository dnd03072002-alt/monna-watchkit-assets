// Chạy trong tab trình chỉnh sửa LadiPage (javascript_tool) SAU KHI đã dán section form mẫu.
// Trả về JSON "ids" cho tools/make_form_snippet.py.
(function(){
  const r={}, q=(s,root)=>[...(root||document).querySelectorAll(s)];
  const inp=q('.ladi-form input[name=pakej]')[0]; if(!inp) return 'KHÔNG THẤY FORM (input pakej)';
  const fEl=inp.closest('.ladi-form').closest('.ladi-element'); r.form=fEl.id;
  const sec=fEl.closest('.ladi-section'); r.section=sec.id;
  const top=e=>{let x=e.closest('.ladi-element');while(x&&x.parentElement.closest('.ladi-element')!==fEl)x=x.parentElement.closest('.ladi-element');return x;};
  const byName={pakej:'pakej',name:'name',phone:'phone',message:'address',postcode:'postcode',warna:'warna',kosong:'kosong','Tên SP':'product',country:'addr_group',nota:'nota'};
  q('input,select,textarea',fEl).forEach(c=>{const k=byName[c.getAttribute('name')];if(k&&!r[k])r[k]=top(c).id;});
  const kids=q('.ladi-element',fEl).filter(e=>e.parentElement.closest('.ladi-element')===fEl);
  const lab=[[/Pilih pakej/i,'l_pakej'],[/^Nama/i,'l_name'],[/telefon/i,'l_phone'],[/^Alamat/i,'l_alamat'],[/^Negeri/i,'l_negeri'],[/^Poskod/i,'l_poskod'],[/Caj pos/i,'l_cajpos'],[/Jumlah bayaran|^Nota/i,'l_nota'],[/COD|Bayar bila|hubungi anda/i,'cod']];
  kids.forEach(e=>{if(e.querySelector('input,select,textarea'))return;const t=(e.innerText||'').trim();
    if(/^BUTTON/.test(e.id)){r.button=e.id;return;}
    for(const [re,k] of lab){if(re.test(t)&&!r[k]){r[k]=e.id;break;}}});
  const secEls=q('.ladi-element',sec).filter(e=>!fEl.contains(e));
  const bg=secEls.filter(e=>/^BOX/.test(e.id)&&e.offsetWidth>=sec.offsetWidth-2).sort((a,b)=>b.offsetHeight-a.offsetHeight)[0]; if(bg)r.bg_box=bg.id;
  const card=secEls.filter(e=>/^BOX/.test(e.id)&&e!==bg&&e.offsetWidth<sec.offsetWidth-2).sort((a,b)=>b.offsetHeight-a.offsetHeight)[0];
  if(card){r.card_box=card.id;const g=card.parentElement.closest('.ladi-element');if(g&&/^GROUP/.test(g.id))r.card_group=g.id;}
  const promo=q('.ladi-paragraph,.ladi-headline').find(e=>e.textContent.trim()==='PROMO');
  if(promo){const ds=promo.closest('.ladi-section');r.dock_section=ds.id;const g=q('.ladi-element',ds).find(e=>/^GROUP/.test(e.id));if(g)r.dock_group=g.id;}
  const need=['form','cod','l_pakej','pakej','name','l_name','phone','l_phone','address','postcode','warna','kosong','l_alamat','l_negeri','l_poskod','l_cajpos','l_nota','button','product','addr_group','nota','card_box','card_group','bg_box','section','dock_section','dock_group'];
  return JSON.stringify({ids:r,missing:need.filter(k=>!r[k])});
})()
