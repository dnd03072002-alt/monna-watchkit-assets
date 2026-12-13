from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/fonts/BeVietnamPro-ExtraBold.ttf'
import cv2, numpy as np
def inpaint(im,box):
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
    x0,y0,x1,y1=box; roi=a[y0:y1,x0:x1]
    hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV)
    m=((hsv[...,1]<90)&(hsv[...,2]>170)).astype('uint8')*255
    # only inside the blue cloth: require blue neighbours -> dilate mask
    m=cv2.dilate(m,np.ones((5,5),np.uint8),2)
    blue=((hsv[...,0]>90)&(hsv[...,0]<120)&(hsv[...,1]>90)).astype('uint8')
    near=cv2.dilate(blue,np.ones((25,25),np.uint8))
    m=m*(near>0)
    full=np.zeros(a.shape[:2],np.uint8); full[y0:y1,x0:x1]=m
    a=cv2.inpaint(a,full,7,cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
def font(s): return ImageFont.truetype(F,s)
def isi(labels,out):
    im=Image.open('a3.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    W=(255,255,255)
    # erase english labels (panels are white)
    for b in [(60,70,640,125),(1180,85,1460,170),(55,715,340,770),(400,715,840,770),(400,1090,700,1145),(740,1090,1125,1145)]:
        d.rectangle(b,fill=W)
    # cloth logo -> fill with cloth blue sampled
    im=inpaint(im,(410,1140,690,1330)); d=ImageDraw.Draw(im)
    # manual: replace whole cover with plain orange card + white
    d.rectangle((822,1155,1032,1438),fill=(255,250,242),outline=(240,138,0),width=4)
    d.rectangle((826,1280,1028,1330),fill=(240,138,0))
    ft=font(30); t=labels[6]; w=d.textlength(t,font=ft); d.text((927-w/2,1288),t,font=ft,fill=(255,255,255))
    f=font(40)
    pos=[(70,78),(1188,95),(64,722),(410,722),(410,1097),(750,1097)]
    maxw=[560,250,270,690,300,360]
    for (x,y),t,mw in zip(pos,labels,maxw):
        lines=t.split('\n'); sz=40
        while max(d.textlength(l,font=font(sz)) for l in lines)>mw: sz-=1
        for k,l in enumerate(lines): d.text((x,y+k*46+(40-sz)//2),l,font=font(sz),fill=(27,29,33))
    im=im.resize((1000,1000),Image.LANCZOS); im.save(out,quality=86)
isi(['DỤNG CỤ THÁO CHỐT DÂY','BÚA 2\nĐẦU','ĐỘT CHỐT ×3','KIM ĐẨY THAY ×9','KHĂN LAU','SÁCH HƯỚNG DẪN','HƯỚNG DẪN'],'out/isi_kotak_vi.jpg')
isi(['ALAT TANGGAL PIN','TUKUL 2\nKEPALA','PENUMBUK ×3','JARUM GANTI ×9','KAIN LAP','BUKU PANDUAN','PANDUAN'],'out/isi_kotak_ms.jpg')
# hero: remove JOREST logo on cloth
h=inpaint(Image.open('a1.jpg').convert('RGB'),(580,1220,900,1420))
h=h.resize((1000,int(1500*1000/1403)),Image.LANCZOS); h.save('out/hero_kit.jpg',quality=86)
def blur(fn,boxes,r=10):
    im=Image.open('out/'+fn).convert('RGB')
    for b in boxes: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(r)),b[:2])
    im.save('out/'+fn,quality=86)
blur('no2.jpg',[(0,250,230,413)],8)
blur('no1.jpg',[(200,140,330,215)],6)
blur('step1.jpg',[(170,0,360,60)],6)
