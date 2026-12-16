#!/usr/bin/env python3
"""Sinh custom code (CSS+JS) cho phần đặt hàng chuẩn MONNA trên một trang LadiPage mới.

Dùng: python3 tools/make_form_snippet.py config.json > out.html

Mặc định (chuẩn mới, từ 16/12/2026): mẫu là trang "Mẫu MONNA - kiểm tra skill" 6b225fb81df92bfc1419c051.
Template: standard/order-code-template.html (code đang chạy trên trang mẫu, ID của trang mẫu).
Trên trang mới, copy các section của trang mẫu (ảnh+đồng hồ, form, Perhatian, dòng tin cậy, thanh ghim),
chạy tools/detect_form_ids.js để lấy "ids", rồi viết config như tools/standard-config.json:
{
 "ids": {role: "LADI_ID", ...},          # xem STD_ROLES
 "product": "Tên SP",                     # ghi vào giá trị gói trên sheet (cột D)
 "unit": "Unit",                          # Unit / Set / PCS ... dùng ở thẻ gói, giá trị sheet, ô tóm tắt
 "packages": [{"qty":1,"sub":"Cuba dahulu · + pos RM5 / RM10 (Sabah, Sarawak)","price":29,"west":5,"east":10},
              {"qty":2,"sub":"Penghantaran PERCUMA","price":59,"west":0,"east":0,"hot":"PALING LARIS"}, ...],
              # tuỳ chọn mỗi gói: "val" (chữ đậm, mặc định "<qty> <unit>") và "n" (mặc định "<qty> <unit viết thường>")
 "default": 1,                            # gói chọn sẵn (index từ 0)
 "variants": [{"field":"note_1","label":"Warna","options":["Hitam","Putih"]}],   # tuỳ chọn: màu -> note_1 (cột J). Bố cục chuẩn không còn ô kosong nên chưa có chỗ cho size
 "dock_lines": [["dòng to","dòng nhỏ"], x4], # 4 dòng ưu đãi thanh ghim, đổi mỗi 3 giây
 "theme": {"primary":..,"primary_light":..,"accent":..,"accent_dark":..,"accent_2":..,"accent_3":..}  # tuỳ chọn
}
Giá trị gói gửi lên sheet: "<qty> <unit> <product>|<qty> <unit>: RM<giá> + RM<ship> Shipping fee" (ship theo bang,
Sabah/Sarawak/Labuan = east) hoặc "... + Free shipping".
Thêm "pakej_plain": true để bỏ phần "|<qty> <unit>": "<qty> <unit> <product>: RM<giá> + RM<ship> Shipping fee".

Chuẩn cũ (trang Roda/Giá để cốc, tên dữ liệu pakej/message/warna/nota/postcode): thêm "template":"roda".
"""
import json, re, sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.join(HERE,'..')
STD_TPL=os.path.join(ROOT,'standard','order-code-template.html')
# role -> ID trên trang mẫu 6b225fb81df92bfc1419c051
STD_ROLES={'section':'SECTION6','form':'FORM2','pakej':'FORM_ITEM2','name':'FORM_ITEM3','phone':'FORM_ITEM4',
 'postcode':'FORM_ITEM6','warna':'FORM_ITEM7','product':'FORM_ITEM9','addr_group':'FORM_ITEM10',
 'nota':'FORM_ITEM11','address':'FORM_ITEM12','cod':'PARAGRAPH2','l_pakej':'PARAGRAPH3','l_name':'PARAGRAPH7',
 'l_phone':'PARAGRAPH8','l_alamat':'PARAGRAPH9','l_negeri':'PARAGRAPH12','l_poskod':'PARAGRAPH13','l_cajpos':'PARAGRAPH14',
 'l_nota':'PARAGRAPH15','button':'BUTTON2','dock_section':'SECTION56','dock_group':'GROUP57','dock_box':'BOX58',
 'dock_line1':'PARAGRAPH62','dock_line2':'PARAGRAPH63','dock_button':'BUTTON64','marquee':'CAROUSEL1','stock_bar':'BOX13'}
STD_THEME={'primary':'#b4440e','primary_light':'#fbefe8','accent':'#f0682d','accent_dark':'#b84a1a','accent_2':'#f6833f','accent_3':'#ff9d72'}
ID_RE=r'\b(FORM_ITEM\d+|FORM\d+|PARAGRAPH\d+|BUTTON\d+|BOX\d+|GROUP\d+|SECTION\d+|CAROUSEL\d+)\b'

def js(v): return json.dumps(v,ensure_ascii=False)

def must_replace(s,old,new,count=1):
    if s.count(old)<count: sys.exit('template đổi rồi, không thấy: '+old[:60])
    return s.replace(old,new)

def standard(cfg):
    s=open(STD_TPL,encoding='utf-8').read()
    ids=cfg['ids']; miss=[r for r in STD_ROLES if r not in ids]
    if miss: sys.exit('thiếu ids: '+', '.join(miss))
    m={STD_ROLES[r]:ids[r] for r in STD_ROLES}
    s=re.sub(ID_RE,lambda x:m.get(x.group(1),x.group(1)),s)
    unit=cfg.get('unit','Unit'); pk=cfg['packages']; d=int(cfg.get('default',min(1,len(pk)-1)))
    for p in pk:
        p.setdefault('val','%s %s'%(p['qty'],unit)); p.setdefault('n','%s %s'%(p['qty'],unit.lower()))
    pkjs='['+','.join('{val:%s,n:%s,sub:%s,price:%s,west:%s,east:%s%s}'%(js(p['val']),js(p['n']),js(p['sub']),p['price'],p['west'],p['east'],(',hot:'+js(p['hot'])) if p.get('hot') else '') for p in pk)+']'
    s,n=re.subn(r"var PK=\[.*?\];","var PK="+pkjs+";",s,count=1,flags=re.S)
    if not n: sys.exit('không thấy var PK')
    s=must_replace(s,"if(r[i].checked)return i;return 1;}","if(r[i].checked)return i;return %d;}"%d)
    s=must_replace(s,"return r.checked;}))pick(1);","return r.checked;}))pick(%d);"%d)
    s=s.replace("e.preventDefault();pick(1);toForm();","e.preventDefault();pick(%d);toForm();"%d)
    s=must_replace(s,"q2.val+' Pemegang cawan pintu kereta boleh lipat|'","q2.val+' "+cfg['product'].replace('\\','\\\\').replace("'","\\'")+"|'")
    if cfg.get('pakej_plain'):  # cột D dạng "<qty> <unit> <product>: RM<giá> + RM<ship> Shipping fee", không có "|"
        s=must_replace(s,"|'+q2.val+': RM'",": RM'")
    prices='['+','.join("'RM%s'"%p['price'] for p in pk)+']'
    s=must_replace(s,"['RM29','RM59','RM69']",prices,2)
    words=sorted({unit,unit.lower(),unit.upper(),unit.capitalize()})
    s=must_replace(s,"/Unit|unit/.test(s)","/"+'|'.join(re.escape(w) for w in words)+"/.test(s)")
    if any(v.get('field')=='kosong' for v in cfg.get('variants',[])):
        sys.exit('bố cục cột chuẩn (sheet Bút kẻ mắt) không còn ô kosong: hỏi người dùng ghi size vào cột nào')
    s,n=re.subn(r"var VARIANTS=\[.*?\];","var VARIANTS="+js(cfg.get('variants',[]))+";",s,count=1,flags=re.S)
    if not n: sys.exit('không thấy var VARIANTS')
    lines=cfg.get('dock_lines') or cfg.get('offers')
    if not lines or len(lines)<2: sys.exit('cần dock_lines (4 dòng)')
    s,n=re.subn(r"var slides=\[.*?\];","var slides="+js([list(x) for x in lines])+";",s,count=1,flags=re.S)
    if not n: sys.exit('không thấy var slides')
    s=re.sub(r"var OFFERS=\[.*?\];","var OFFERS="+js([list(x) for x in lines])+";",s,count=1,flags=re.S)
    if cfg.get('thumb'): s=re.sub(r"var IMG='[^']*';","var IMG='"+cfg['thumb']+"';",s,count=1)
    th=cfg.get('theme',{})
    for k,old in STD_THEME.items():
        if th.get(k) and th[k].lower()!=old: s=re.sub(re.escape(old),th[k],s,flags=re.I)
    return s

# ---------- chuẩn cũ (Roda) ----------
TPL=os.path.join(ROOT,'roda-ms','kp-snippet-roda.html')
ROLES={'form':'FORM2','cod':'PARAGRAPH4','l_pakej':'PARAGRAPH5','pakej':'FORM_ITEM2','name':'FORM_ITEM3','l_name':'PARAGRAPH6',
 'phone':'FORM_ITEM4','l_phone':'PARAGRAPH7','address':'FORM_ITEM5','postcode':'FORM_ITEM6','warna':'FORM_ITEM7','kosong':'FORM_ITEM8',
 'l_alamat':'PARAGRAPH9','l_negeri':'PARAGRAPH10','l_poskod':'PARAGRAPH12','l_cajpos':'PARAGRAPH14','l_nota':'PARAGRAPH16',
 'button':'BUTTON2','product':'FORM_ITEM9','addr_group':'FORM_ITEM10','nota':'FORM_ITEM11',
 'card_box':'BOX2','card_group':'GROUP1','bg_box':'BOX1','section':'SECTION19','dock_section':'SECTION201','dock_group':'GROUP202'}
def roda(cfg):
    s=open(TPL).read()
    ids=cfg['ids']; miss=[r for r in ROLES if r not in ids]
    if miss: sys.exit('thiếu ids: '+', '.join(miss))
    m={ROLES[r]:ids[r] for r in ROLES}
    s=re.sub(r'\b(FORM_ITEM\d+|FORM\d+|PARAGRAPH\d+|BUTTON\d+|BOX\d+|GROUP\d+|SECTION\d+)\b',lambda x:m.get(x.group(1),x.group(1)),s)
    pk=cfg['packages']
    pj='['+','.join("{val:%s,n:%s,sub:%s,price:%d,west:%d,east:%d%s}"%(js(p["val"]),js(p["n"]),js(p["sub"]),p['price'],p['west'],p['east'],(",hot:"+js(p["hot"])) if p.get('hot') else '') for p in pk)+']'
    s=re.sub(r"var PK=\[.*?\];","var PK="+pj+";",s,count=1,flags=re.S)
    d=str(cfg.get('default',len(pk)-1))
    s=s.replace("if(r[i].checked)return i;return 2;}","if(r[i].checked)return i;return "+d+";}")
    s=s.replace("pick(2);}\n","pick("+d+");}\n").replace("return r.checked;}))pick(2);","return r.checked;}))pick("+d+");")
    s=s.replace("' Roda Pintu Gelangsar: RM'","' "+cfg['product'].replace("'","\\'")+": RM'")
    s=s.replace("bh.textContent='HANTAR TEMPAHAN'","bh.textContent="+json.dumps(cfg.get('button','SAHKAN TEMPAHAN')).replace('"',"'"))
    s=s.replace("'Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).'",json.dumps(cfg.get('cod','Kami akan hubungi anda untuk sahkan tempahan. Bayar semasa terima (COD).')).replace('"',"'"))
    off=json.dumps([[a,b.replace('&','&amp;')] for a,b in cfg['offers']],ensure_ascii=False)
    s=re.sub(r"var OFFERS=\[\[.*?\]\];","var OFFERS="+off+";",s,count=1,flags=re.S)
    s=re.sub(r"var IMG='[^']*';","var IMG='"+cfg['thumb']+"';",s,count=1)
    prices=["'RM%d'"%p['price'] for p in pk]
    s=s.replace("['RM29','RM59','RM69']","["+",".join(prices)+"]")
    s=s.replace("e.preventDefault();pick(2);toForm();","e.preventDefault();pick("+d+");toForm();")
    s=s.replace("/biji/.test(s)","/"+cfg.get('unit_word','biji')+"/.test(s)")
    v=cfg.get('variants',[])
    if v: s=s.replace("var VARIANTS=[];","var VARIANTS="+json.dumps(v,ensure_ascii=False)+";",1)
    th=cfg.get('theme',{})
    base={'primary':'#1f5e3b','primary_light':'#e8f2ea','accent':'#e8590c','accent_dark':'#b8460a','accent_2':'#ff7a1a','accent_3':'#ff8a3d'}
    for k,old in base.items():
        if th.get(k): s=re.sub(re.escape(old),th[k],s,flags=re.I)
    if cfg.get('layout')=='order_section':
        fit=open(os.path.join(ROOT,'order-section','fit-order-section.js')).read().rstrip('\n')+'\n  '
        s2=re.sub(r"function fit\(\)\{.*?\n  \}\n  ",lambda mm:fit.replace('FORM2',ids['form']),s,count=1,flags=re.S)
        if s2==s: sys.exit('không thay được fit()')
        s=s2+open(os.path.join(ROOT,'order-section','order-section-extra.html')).read().replace('FORM2',ids['form'])
    if cfg.get('dock',True) is False:
        s=s.replace("if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',dock);else dock();","")
        s=re.sub(r"#"+re.escape(ids['dock_section'])+r"[^\n]*\n","",s)
    return s

def main(cfg):
    return roda(cfg) if cfg.get('template')=='roda' else standard(cfg)
if __name__=='__main__':
    sys.stdout.write(main(json.load(open(sys.argv[1],encoding='utf-8'))))
