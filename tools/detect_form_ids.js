// Chạy trong tab trình chỉnh sửa LadiPage (javascript_tool) SAU KHI đã dán các section của trang mẫu
// 6b225fb81df92bfc1419c051 (ảnh+đồng hồ, form, Perhatian, dòng tin cậy, thanh ghim).
// Trả về JSON {ids, missing} cho tools/make_form_snippet.py (chuẩn mới, tên dữ liệu kiểu trang Gel).
(function(){
  const r={}, q=(s,root)=>[...(root||document).querySelectorAll(s)];
  const inp=q('.ladi-form input[name=note]')[0]; if(!inp) return 'KHÔNG THẤY FORM (ô gói tên dữ liệu note)';
  const fEl=inp.closest('.ladi-form').closest('.ladi-element'); r.form=fEl.id;
  const sec=fEl.closest('.ladi-section'); r.section=sec.id;
  const top=e=>{let x=e.closest('.ladi-element');while(x&&x.parentElement.closest('.ladi-element')!==fEl)x=x.parentElement.closest('.ladi-element');return x;};
  const byName={note:'pakej',name:'name',phone:'phone',address:'address',form_item1425:'postcode',note_1:'warna',kosong:'kosong','Tên SP':'product',country:'addr_group',state:'addr_group',note_2:'nota'};
  q('input,select,textarea',fEl).forEach(c=>{const k=byName[c.getAttribute('name')];if(k&&!r[k]){const t=top(c);if(t)r[k]=t.id;}});
  const kids=q('.ladi-element',fEl).filter(e=>e.parentElement.closest('.ladi-element')===fEl);
  const lab=[[/Pilih pakej/i,'l_pakej'],[/^Nama/i,'l_name'],[/telefon/i,'l_phone'],[/^Alamat/i,'l_alamat'],[/^Negeri/i,'l_negeri'],[/^Poskod/i,'l_poskod'],[/Caj pos/i,'l_cajpos'],[/Jumlah bayaran|^Nota/i,'l_nota'],[/COD|Bayar bila|hubungi anda/i,'cod']];
  kids.forEach(e=>{if(e.querySelector('input,select,textarea'))return;const t=(e.innerText||e.textContent||'').trim();
    if(/^BUTTON/.test(e.id)){if(!r.button)r.button=e.id;return;}
    for(const [re,k] of lab){if(re.test(t)&&!r[k]){r[k]=e.id;break;}}});
  // thanh ghim: section có chữ PROMO
  const promo=q('.ladi-paragraph,.ladi-headline').find(e=>e.textContent.trim()==='PROMO');
  if(promo){const ds=promo.closest('.ladi-section');r.dock_section=ds.id;
    const g=promo.closest('.ladi-element').parentElement.closest('.ladi-element');if(g&&/^GROUP/.test(g.id))r.dock_group=g.id;
    const root=g||ds;const pel=promo.closest('.ladi-element');
    const box=q('.ladi-element',root).filter(e=>/^BOX/.test(e.id)).sort((a,b)=>b.offsetWidth*b.offsetHeight-a.offsetWidth*a.offsetHeight)[0];if(box)r.dock_box=box.id;
    const ps=q('.ladi-element',root).filter(e=>/^PARAGRAPH/.test(e.id)&&e!==pel&&e.textContent.trim()).sort((a,b)=>a.offsetTop-b.offsetTop);
    if(ps[0])r.dock_line1=ps[0].id;if(ps[1])r.dock_line2=ps[1].id;
    const b=q('.ladi-element',ds).find(e=>/^BUTTON\d+$/.test(e.id));if(b)r.dock_button=b.id;}
  // dải chữ chạy ✔️ và thanh "còn hàng" sọc
  const car=q('.ladi-element').find(e=>/^CAROUSEL\d+$/.test(e.id)&&/[✔✓]/.test(e.textContent));if(car)r.marquee=car.id;
  const bar=q('.ladi-element').find(e=>/^BOX\d+$/.test(e.id)&&/repeating-linear-gradient/.test(getComputedStyle(e.querySelector(':scope>.ladi-box')||e).backgroundImage));if(bar)r.stock_bar=bar.id;
  const need=['section','form','pakej','name','phone','postcode','warna','kosong','product','addr_group','nota','address','cod','l_pakej','l_name','l_phone','l_alamat','l_negeri','l_poskod','l_cajpos','l_nota','button','dock_section','dock_group','dock_box','dock_line1','dock_line2','dock_button','marquee','stock_bar'];
  return JSON.stringify({ids:r,missing:need.filter(k=>!r[k])});
})()
