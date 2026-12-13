import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
B='/home/claude/v2/ban/'; OUT='/home/claude/v2/gen/'
FX='/home/claude/fonts/BeVietnamPro-ExtraBold.ttf'; FB='/home/claude/fonts/BeVietnamPro-Bold.ttf'
def font(s,b=True): return ImageFont.truetype(FX if b else FB,s)
def erase(im,boxes):
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)
    full=np.zeros(a.shape[:2],np.uint8)
    for x0,y0,x1,y1 in boxes:
        h=hsv[y0:y1,x0:x1]
        m=(((h[...,1]<80)&(h[...,2]>150))|((h[...,0]<28)&(h[...,1]>120)&(h[...,2]>140))).astype(np.uint8)*255
        m=cv2.dilate(m,np.ones((3,3),np.uint8),3)
        full[y0:y1,x0:x1]=np.maximum(full[y0:y1,x0:x1],m)
    a=cv2.inpaint(a,full,9,cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
def text(d,xy,t,sz,fill=(255,255,255),anchor='la',lh=1.25,b=True):
    x,y=xy
    for i,l in enumerate(t.split('\n')):
        d.text((x,y+i*sz*lh),l,font=font(sz,b),fill=fill,anchor=anchor)
def fit(d,t,sz,maxw,b=True):
    while max(d.textlength(l,font=font(sz,b)) for l in t.split('\n'))>maxw: sz-=1
    return sz
OR=(255,140,0)
def features(L,tag):
    im=erase(Image.open(B+'f21ce858.jpg').convert('RGB'),[(36,195,175,290),(190,322,420,408),(470,60,710,155),(1080,255,1270,350),(1088,512,1380,595)])
    d=ImageDraw.Draw(im)
    s=fit(d,L[0],34,200); text(d,(42,200),L[0],s)
    s=fit(d,L[1],32,330); text(d,(413,330),L[1],s,anchor='ra')
    s=fit(d,L[2],46,420); text(d,(478,58),L[2],s)
    s=fit(d,L[3],34,330); text(d,(1086,262),L[3],s)
    s=fit(d,L[4],30,340); text(d,(1094,508),L[4],s)
    for n,b in [('p1',(18,15,432,298)),('p2',(18,312,432,596)),('p3',(447,15,1040,596)),('p4',(1059,15,1448,367)),('p5',(1059,382,1448,596))]:
        im.crop(b).save(OUT+'tn_'+n+'_'+tag+'.jpg',quality=88)
def springbar(L,tag):
    im=erase(Image.open(B+'75978977.jpg').convert('RGB'),[(130,30,990,110),(150,515,520,560),(560,515,945,560)])
    d=ImageDraw.Draw(im)
    s=fit(d,L[0],62,840); text(d,(140,40),L[0],s)
    for (x,(a,b)) in zip([336,756],[(L[1],L[2]),(L[3],L[4])]):
        sz=fit(d,a+b,28,400,False); w1=d.textlength(a,font=font(sz,False)); w=d.textlength(a+b,font=font(sz,False))
        d.text((x-w/2,522),a,font=font(sz,False),fill=OR); d.text((x-w/2+w1,522),b,font=font(sz,False),fill=(255,255,255))
    im.crop((120,130,975,572)).save(OUT+'springbar_'+tag+'.jpg',quality=88)
def strap(L,tag):
    im=erase(Image.open(B+'20848b28.jpg').convert('RGB'),[(675,50,1285,135),(740,512,935,555),(1080,512,1275,555)])
    d=ImageDraw.Draw(im)
    s=fit(d,L[0],58,700); text(d,(1008,85),L[0],s,anchor='mm')
    s=fit(d,L[1],26,320,False); text(d,(833,533),L[1],s,anchor='mm',b=False)
    s=fit(d,L[2],26,320,False); text(d,(1182,533),L[2],s,anchor='mm',b=False)
    im.crop((650,150,1370,565)).save(OUT+'haicach_'+tag+'.jpg',quality=88)
def portable(L,tag):
    im=Image.open(B+'779e7544.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    bg=im.getpixel((1300,430)); d.rounded_rectangle((762,115,1448,460),radius=28,fill=bg)
    d.rectangle((830,152,1122,167),fill=OR)
    s=fit(d,L[0],76,600); text(d,(830,215),L[0],s,fill=(50,50,50),lh=1.15)
    im.crop((330,40,1464,560)).save(OUT+'gonnhe_'+tag+'.jpg',quality=88)
import os; os.makedirs(OUT,exist_ok=True)
features(['Tay cầm\nchống trượt','Chỉnh độ dài\nchính xác','Bàn kẹp\nnâng hạ được','Kim thay\ndễ dàng','Kim thay\n2 độ dài'],'vi')
features(['Pemegang\ntak licin','Laras panjang\ndengan tepat','Tapak boleh\nnaik turun','Jarum mudah\nditukar','Jarum ganti\n2 panjang'],'ms')
springbar(['Dụng cụ tháo chốt lò xo','Đầu chữ V',': thay dây','Đầu chữ O',': tháo mắt dây'],'vi')
springbar(['Alat tanggal spring bar','Hujung V',': tukar tali','Hujung O',': buka mata rantai'],'ms')
strap(['Chỉnh dây đồng hồ','Dụng cụ tháo chốt','Đột chốt bằng búa'],'vi')
strap(['Laras tali jam','Alat tanggal pin','Tolak pin dengan tukul'],'ms')
portable(['Gọn nhẹ,\ndễ mang theo','Món đồ cần có cho người mê đồng hồ'],'vi')
portable(['Kecil &\nmudah dibawa','Wajib ada untuk peminat jam'],'ms')
