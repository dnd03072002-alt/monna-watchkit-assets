# Dựng mỗi section nội dung thành 1 khối Mã HTML riêng (ảnh nhúng base64 WebP)
# Dùng: python3 build_sections.py  -> ../khoi/khoi-1-hero.html ... + manifest.txt
import re,pathlib,io,base64,sys
from PIL import Image
LT=pathlib.Path('/mnt/project-files/loc-than-be-ca')
OUT=pathlib.Path(__file__).resolve().parent.parent/'khoi'
tpl=(LT/'nguon/template.html').read_text(encoding='utf-8')
css=re.search(r'<style>(.*?)</style>',tpl,re.S).group(1)
css=css.split('/* ===== Khoi dat hang chuan MONNA')[0]
asm=(LT/'nguon/assemble.py').read_text(encoding='utf-8')
extra=re.search(r"extra='''\n(.*?)</style>'''",asm,re.S).group(1)
css+=extra+(LT/'nguon/can-chinh.css').read_text(encoding='utf-8')
css+=(pathlib.Path(__file__).resolve().parent/'feedback.css').read_text(encoding='utf-8')
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
P='.mnsec'
def scope_sel(s):
    s=s.strip()
    if s in(':root','html','body','.page'): return P
    if s=='*': return P+' *,'+P
    return P+' '+s
for n in set(re.findall(r'@keyframes\s+([\w-]+)',css)):
    css=re.sub(r'@keyframes\s+'+n+r'\b','@keyframes mn-'+n,css)
    css=re.sub(r'(animation[^;{}]*?)\b'+n+r'\b',r'\1mn-'+n,css)
def walk(c):
    res=[];pos=0
    while True:
        m=re.search(r'([^{}]+)\{',c[pos:])
        if not m: break
        sel=m.group(1).strip(); start=pos+m.end(); depth=1;j=start
        while depth:
            if c[j]=='{':depth+=1
            elif c[j]=='}':depth-=1
            j+=1
        inner=c[start:j-1]
        if sel.startswith('@keyframes'): res.append(sel+'{'+inner+'}')
        elif sel.startswith('@media'): res.append(sel+'{'+walk(inner)+'}')
        else: res.append(','.join(scope_sel(x) for x in sel.split(','))+'{'+inner.strip()+'}')
        pos=j
    return '\n'.join(res)
scss=walk(css)
scss=(P+'{position:relative;width:100%;margin:0 auto;max-width:none;font-size:16px}\n'
      +P+' h1,'+P+' h2,'+P+' h3,'+P+' h4,'+P+' b,'+P+' strong,'+P+' th{font-weight:700}\n'
      +P+' i,'+P+' em{font-style:normal}\n'+scss+'\n'+P+' img{height:auto}\n'+P+' a{text-decoration:none}\n')
cache={}
def img(m):
    k=m.group(1)
    if k not in cache:
        im=Image.open(LT/f'anh-moi/{k}.jpg').convert('RGB'); im.thumbnail((720,900),Image.LANCZOS)
        b=io.BytesIO(); im.save(b,format='WEBP',quality=70,method=6)
        cache[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    return cache[k]
# JS: tự đo chiều cao nội dung, đặt chiều cao phần tử + section; nút data-mn-go cuộn tới form
JS='''<script>(function(){var r=document.getElementById("%s");if(!r)return;r.addEventListener("click",function(e){var a=e.target.closest("[data-mn-go]");if(!a)return;e.preventDefault();var t=document.getElementById("SECTION9")||document.getElementById("FORM2");if(t)t.scrollIntoView({behavior:"smooth",block:"start"});});function fit(){var h=r.offsetHeight;if(!h)return;var el=r.closest(".ladi-element"),sec=r.closest(".ladi-section");if(el){el.style.height=h+"px";}if(sec){sec.style.height=(h+(el?el.offsetTop:0))+"px";}}fit();window.addEventListener("load",fit);window.addEventListener("resize",fit);[].forEach.call(r.querySelectorAll("img"),function(i){if(!i.complete)i.addEventListener("load",fit);});setTimeout(fit,800);setTimeout(fit,2500);})();</script>'''
body=(LT/'ladipage-code/body-ms.html').read_text(encoding='utf-8')
body+='\n'+(pathlib.Path(__file__).resolve().parent/'feedback-ms.html').read_text(encoding='utf-8')
parts=re.split(r'<!--\s*(\d+)\.\s*([^>]*?)\s*-->',body)
names={'1':'hero','2':'masalah','3':'penyelesaian','4':'cara-berfungsi','5':'butiran','6':'spesifikasi','7':'feedback'}
OUT.mkdir(exist_ok=True); man=[]
for i in range(1,len(parts),3):
    num,title,html=parts[i],parts[i+1],parts[i+2].strip()
    html=re.sub(r'\{\{IMG:(\d+)\}\}',img,html)
    bid='mn-s'+num
    block='<style>\n'+scss+'</style>\n<div id="'+bid+'" class="mnsec page" data-mn-sec="'+names[num]+'">\n'+html+'\n</div>\n'+(JS%bid)
    f=OUT/f'khoi-{num}-{names[num]}.html'; f.write_text(block,encoding='utf-8')
    man.append(f'{f.name}\t{len(block)}\t{title}')
(OUT/'manifest.txt').write_text('\n'.join(man)+'\n',encoding='utf-8')
print('\n'.join(man)); print('css',len(scss))
