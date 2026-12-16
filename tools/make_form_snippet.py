#!/usr/bin/env python3
"""Sinh custom code (CSS+JS) cho form chuẩn MONNA (copy từ trang Kepala Paip) trên một trang LadiPage mới.
Dùng: python3 tools/make_form_snippet.py config.json > out.html
config.json:
{
 "ids": {role: "LADI_ID", ...}   # xem ROLES; lấy bằng JS dò ID sau khi dán section form
 "product": "Tên SP (đúng như cột hidden)",
 "packages": [{"val":"2 Unit","n":"2 unit","sub":"Cuba dahulu · + pos RM5 / RM10 (Sabah, Sarawak)","price":29,"west":5,"east":10}, {"val":"4 Unit",...,"hot":"PALING LARIS"}, {"val":"6 Unit",...,"hot":"PALING JIMAT"}],  # thẻ gói chỉ hiện val (vd "4 Unit") + sub + giá
 "default": 2,                    # gói chọn sẵn (index)
 "offers": [["dòng to","dòng nhỏ"], ...],   # dòng ưu đãi thanh ghim
 "thumb": "https://w.ladicdn.com/...jpg",   # ảnh nhỏ thanh ghim
 "button": "SAHKAN TEMPAHAN",   # mặc định
 "cod": "Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).",
 "variants": [{"field":"warna","label":"Warna","options":["Hitam","Putih"]},{"field":"kosong","label":"Saiz","options":["S","M","L"]}],  # tuỳ chọn: màu -> cột N, size -> cột L
 "layout": "order_section",       # tuỳ chọn: section mua hàng chuẩn (ảnh SP + đồng hồ + tên/giá + form + Perhatian + COD); fit() tự dò khối theo nội dung
 "dock": true,                     # false = giữ thanh ghim có sẵn của trang, không vẽ thanh ghim mới
 "theme": {"primary":"#1f5e3b","primary_light":"#e8f2ea","accent":"#e8590c","accent_dark":"#b8460a","accent_2":"#ff7a1a","accent_3":"#ff8a3d"}  # tuỳ chọn: màu theo thiết kế trang
}
"""
import json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
TPL=os.path.join(HERE,'..','roda-ms','kp-snippet-roda.html')
# role -> ID trong template (trang Roda)
ROLES={'form':'FORM2','cod':'PARAGRAPH4','l_pakej':'PARAGRAPH5','pakej':'FORM_ITEM2','name':'FORM_ITEM3','l_name':'PARAGRAPH6',
 'phone':'FORM_ITEM4','l_phone':'PARAGRAPH7','address':'FORM_ITEM5','postcode':'FORM_ITEM6','warna':'FORM_ITEM7','kosong':'FORM_ITEM8',
 'l_alamat':'PARAGRAPH9','l_negeri':'PARAGRAPH10','l_poskod':'PARAGRAPH12','l_cajpos':'PARAGRAPH14','l_nota':'PARAGRAPH16',
 'button':'BUTTON2','product':'FORM_ITEM9','addr_group':'FORM_ITEM10','nota':'FORM_ITEM11',
 'card_box':'BOX2','card_group':'GROUP1','bg_box':'BOX1','section':'SECTION19','dock_section':'SECTION201','dock_group':'GROUP202'}
def main(cfg):
    s=open(TPL).read()
    ids=cfg['ids']; miss=[r for r in ROLES if r not in ids]
    if miss: sys.exit('thiếu ids: '+', '.join(miss))
    m={ROLES[r]:ids[r] for r in ROLES}
    s=re.sub(r'\b(FORM_ITEM\d+|FORM\d+|PARAGRAPH\d+|BUTTON\d+|BOX\d+|GROUP\d+|SECTION\d+)\b',lambda x:m.get(x.group(1),x.group(1)),s)
    pk=cfg['packages']
    js='['+','.join("{val:%s,n:%s,sub:%s,price:%d,west:%d,east:%d%s}"%(json.dumps(p["val"],ensure_ascii=False),json.dumps(p["n"],ensure_ascii=False),json.dumps(p["sub"],ensure_ascii=False),p['price'],p['west'],p['east'],(",hot:"+json.dumps(p["hot"],ensure_ascii=False)) if p.get('hot') else '') for p in pk)+']'
    s=re.sub(r"var PK=\[.*?\];","var PK="+js+";",s,count=1,flags=re.S)
    d=str(cfg.get('default',len(pk)-1))
    s=s.replace("if(r[i].checked)return i;return 2;}","if(r[i].checked)return i;return "+d+";}")
    s=s.replace("pick(2);}\n","pick("+d+");}\n").replace("return r.checked;}))pick(2);","return r.checked;}))pick("+d+");")
    s=s.replace("' Roda Pintu Gelangsar: RM'","' "+cfg['product'].replace("'","\\'")+": RM'")
    s=s.replace("bh.textContent='HANTAR TEMPAHAN'","bh.textContent="+json.dumps(cfg.get('button','SAHKAN TEMPAHAN')).replace('"',"'"))
    s=s.replace("'Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).'",json.dumps(cfg.get('cod','Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).')).replace('"',"'"))
    off=json.dumps([[a,b.replace('&','&amp;')] for a,b in cfg['offers']],ensure_ascii=False)
    s=re.sub(r"var OFFERS=\[\[.*?\]\];","var OFFERS="+off+";",s,count=1,flags=re.S)
    s=re.sub(r"var IMG='[^']*';","var IMG='"+cfg['thumb']+"';",s,count=1)
    # tile click: map giá -> index gói
    prices=["'RM%d'"%p['price'] for p in pk]
    s=s.replace("['RM29','RM59','RM69']","["+",".join(prices)+"]")
    # dock nút: chọn gói mặc định
    s=s.replace("e.preventDefault();pick(2);toForm();","e.preventDefault();pick("+d+");toForm();")
    s=s.replace("/biji/.test(s)","/"+cfg.get('unit_word','biji')+"/.test(s)")
    v=cfg.get('variants',[])
    if v:
        s=s.replace("var VARIANTS=[];","var VARIANTS="+json.dumps(v,ensure_ascii=False)+";",1)
    th=cfg.get('theme',{})
    base={'primary':'#1f5e3b','primary_light':'#e8f2ea','accent':'#e8590c','accent_dark':'#b8460a','accent_2':'#ff7a1a','accent_3':'#ff8a3d'}
    for k,old in base.items():
        if th.get(k): s=re.sub(re.escape(old),th[k],s,flags=re.I)
    if cfg.get('layout')=='order_section':
        fit=open(os.path.join(HERE,'..','order-section','fit-order-section.js')).read().rstrip('\n')+'\n  '
        s2=re.sub(r"function fit\(\)\{.*?\n  \}\n  ",lambda m:fit.replace('FORM2',ids['form']),s,count=1,flags=re.S)
        if s2==s: sys.exit('không thay được fit()')
        s=s2+open(os.path.join(HERE,'..','order-section','order-section-extra.html')).read().replace('FORM2',ids['form'])
    if cfg.get('dock',True) is False:
        s=s.replace("if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',dock);else dock();","")
        s=re.sub(r"#"+re.escape(ids['dock_section'])+r"[^\n]*\n","",s)
    return s
if __name__=='__main__':
    sys.stdout.write(main(json.load(open(sys.argv[1]))))
