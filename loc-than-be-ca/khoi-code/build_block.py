import re,pathlib,io,base64,sys
from PIL import Image
root=pathlib.Path('/mnt/project-files/loc-than-be-ca')
tpl=(root/'nguon/template.html').read_text(encoding='utf-8')
css=re.search(r'<style>(.*?)</style>',tpl,re.S).group(1)
# cut order/dock/prompt parts
css=css.split('/* ===== Khoi dat hang chuan MONNA')[0]
asm=(root/'nguon/assemble.py').read_text(encoding='utf-8')
extra=re.search(r"extra='''\n(.*?)</style>'''",asm,re.S).group(1)
css+=extra+(root/'nguon/can-chinh.css').read_text(encoding='utf-8')
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
P='#mnlt'
def scope_sel(s):
    s=s.strip()
    if s in(':root','html','body','.page'): return P
    if s=='*': return P+' *,'+P
    return P+' '+s
out=[]
i=0
# rename keyframes
names=re.findall(r'@keyframes\s+([\w-]+)',css)
for n in names:
    css=re.sub(r'@keyframes\s+'+n+r'\b','@keyframes mn-'+n,css)
    css=re.sub(r'(animation[^;{}]*?)\b'+n+r'\b',r'\1mn-'+n,css)
def walk(c):
    res=[];pos=0
    while True:
        m=re.search(r'([^{}]+)\{',c[pos:])
        if not m: break
        sel=m.group(1).strip(); start=pos+m.end()
        depth=1;j=start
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
scss=P+'{position:relative;width:100%;margin:0 auto;max-width:none;font-size:16px}\n'+P+' h1,'+P+' h2,'+P+' h3,'+P+' h4,'+P+' b,'+P+' strong,'+P+' th{font-weight:700}\n'+P+' i,'+P+' em{font-style:normal}\n'+scss+'\n'+P+' img{height:auto}\n'+P+' a{text-decoration:none}\n'
body=(root/'ladipage-code/body-ms.html').read_text(encoding='utf-8')
body=re.sub(r'<!--.*?-->','',body)
cache={}
def rep(m):
    k=m.group(1)
    if k not in cache:
        im=Image.open(root/f'anh-moi/{k}.jpg').convert('RGB'); im.thumbnail((720,900),Image.LANCZOS)
        b=io.BytesIO(); im.save(b,format='WEBP',quality=70,method=6)
        cache[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    return cache[k]
mode=sys.argv[1] if len(sys.argv)>1 else 'embed'
if mode=='embed': body=re.sub(r'\{\{IMG:(\d+)\}\}',rep,body)
js='''<script>(function(){var r=document.getElementById("mnlt");if(!r)return;r.addEventListener("click",function(e){var a=e.target.closest("[data-mn-go]");if(!a)return;e.preventDefault();var t=document.getElementById("SECTION9")||document.getElementById("FORM2");if(t)t.scrollIntoView({behavior:"smooth",block:"start"});});function fit(){var h=r.offsetHeight;if(!h)return;var el=r.closest(".ladi-element"),sec=r.closest(".ladi-section");if(el){el.style.height=h+"px";}if(sec){sec.style.height=(h+(el?el.offsetTop:0))+"px";}}fit();window.addEventListener("load",fit);window.addEventListener("resize",fit);[].forEach.call(r.querySelectorAll("img"),function(i){if(!i.complete)i.addEventListener("load",fit);});setTimeout(fit,800);setTimeout(fit,2500);})();</script>'''
block='<style>\n'+scss+'</style>\n<div id="mnlt" class="page">\n'+body.strip()+'\n</div>\n'+js
(root/'ladipage-code/content-block.html').write_text(block,encoding='utf-8')
print(len(block), len(scss), len(cache))
