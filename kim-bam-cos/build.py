import re,base64,html as H
src=open('/home/claude/out/tpj-02style.html',encoding='utf-8').read()
css=src[src.index('<style>'):src.index('</style>')]
for a,b in [('#ff8a00','#e63a1f'),('#ffa22e','#ff5b40'),('#ff7a00','#d42d14'),('#b85600','#8f1f10')]: css=css.replace(a,b)
css+='''
.rib,.btn,.ic i,.dock a,.janji i,form button{color:#fff!important}
.offer{background:#e63a1f;color:#fff}.offer .h{color:#fff}
.btn2{background:#141414!important;color:#fff!important;box-shadow:0 6px 0 #000!important}
.pk b{color:#e63a1f}.pk{grid-template-columns:1fr 1fr 1fr;gap:8px}.pk div{padding:14px 6px}.pk b{font-size:28px}
.pk div{color:#141414}.pk .hot{color:#fff}
.todo{color:#ffd23f!important;font-weight:800}
.pk .todo{color:#e63a1f!important}
form .r label{margin:0;font-weight:600}
.grid2{margin-top:10px}
.ph{border:3px dashed #e63a1f;border-radius:14px;background:repeating-linear-gradient(45deg,#1b1b1b 0 14px,#202020 14px 28px);padding:14px;color:#fff}
.ph-tag{display:inline-block;background:#e63a1f;color:#fff;font-size:11px;font-weight:800;padding:4px 10px;border-radius:20px}
.ph-t{font-family:Oswald,sans-serif;font-size:19px;margin:8px 0 4px}
.ph-d{font-size:13px;line-height:1.45;color:#ccc;margin-bottom:8px}
.ph-p{white-space:pre-wrap;word-break:break-word;font-family:ui-monospace,Menlo,monospace;font-size:11.5px;line-height:1.5;background:#0b0b0b;color:#ffd29a;border:1px solid #333;border-radius:8px;padding:10px}
.ph-copy{margin-top:8px;background:#e63a1f;color:#fff;border:0;border-radius:20px;padding:7px 14px;font-weight:800;font-size:12px;cursor:pointer}
'''
W='/home/claude/kim/web/'
def img(k,alt): return f'<div class="card"><img src="data:image/jpeg;base64,{base64.b64encode(open(W+k+".jpg","rb").read()).decode()}" alt="{alt}"></div>'
PH={'dung':('Dùng cho mọi việc đấu nối điện','4:3',
 'Khối mới, chưa có ảnh. Ghép 4 cảnh nhỏ: tủ điện/cầu đấu, dây điện ô tô, xe máy, sửa đồ điện tại bàn – đều thấy đầu cos đã bấm.',
 'A 2x2 grid collage of four realistic close-up photos showing neatly crimped insulated wire ferrules in use: top-left, colorful ferrule-terminated wires screwed into a DIN rail terminal block in an electrical panel; top-right, ferrule-terminated wires connected inside a car fuse box area; bottom-left, motorcycle wiring with crimped ferrules; bottom-right, a person at a workbench crimping a blue ferrule onto a wire with red-and-blue handled square ferrule crimping pliers. Consistent clean lighting, thin white gaps between photos, no text, no logo, no brand names, 4:3')}
def ph(k):
    t,r,d,p=PH[k]
    return f'<div class="ph"><div class="ph-tag">ẢNH CẦN TẠO · {r}</div><div class="ph-t">{t}</div><div class="ph-d">{d}</div><pre class="ph-p">{H.escape(p)}</pre><button type="button" class="ph-copy" onclick="cp(this)">Sao chép prompt</button></div>'
def blk(m):
    p=m.group(1).split('|'); t,o,r,kk=p[:4]; extra=p[4] if len(p)>4 else ''
    k,alt=kk.split(':',1)
    return f'<section>\n  <div class="flag"></div>\n  <h2 class="h">{t}<br><span class="o">{o}</span></h2>\n  <div class="rib">{r}</div>\n  {img(k,alt)}\n  {extra}\n</section>\n'
b=open('/home/claude/kim/body_tpl.html',encoding='utf-8').read()
b=re.sub(r'\[\[(.+?)\]\]',blk,b)
b=re.sub(r'\{\{img:(\w+):([^}]+)\}\}',lambda m:img(m.group(1),m.group(2)),b)
b=re.sub(r'\{\{ph:(\w+)\}\}',lambda m:'<section>\n  <div class="flag"></div>\n  <h2 class="h">Tủ điện, ô tô, xe máy,<br><span class="o">dùng được hết!</span></h2>\n  <div class="rib">Đấu nối gọn cho mọi công việc điện</div>\n  '+ph(m.group(1))+'\n</section>\n',b)
foot=src[src.index('<!-- FOOTER -->'):]
foot=foot.replace('<p>PROMO<br><b>2 SET RM65</b> · Pos percuma</p>','<p>KHUYẾN MÃI<br><b class="todo">[ưu đãi]</b></p>').replace('>TEMPAH</a>','>ĐẶT HÀNG</a>')
foot=foot.replace('</body>','''<script>function cp(b){var t=b.previousElementSibling.textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='Đã sao chép ✓'},function(){b.textContent='Bôi đen và nhấn Ctrl+C'});setTimeout(function(){b.textContent='Sao chép prompt'},2500)}</script>
</body>''')
head='<!DOCTYPE html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="ladipage-rules" content="v2">\n<title>Kìm bấm cos HSC8 6-4A + 1200 đầu cos - bản tiếng Việt</title>\n<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Montserrat:wght@400;600;700;800&display=swap" rel="stylesheet">\n'+css+'</style>\n</head>\n<body>\n'
open('/home/claude/kim/kim-bam-cos-vi.html','w',encoding='utf-8').write(head+b+foot)
