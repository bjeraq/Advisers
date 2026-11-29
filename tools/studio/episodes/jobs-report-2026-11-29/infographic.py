# Full-screen boards (rules.infographic_fullscreen): line 05 numbers, line 07 jobs->rates flow.
# 720x1280, RTL via raqm, content inside x 60..660 so still_vo zoom (1.12) never crops it.
import sys
from PIL import Image, ImageDraw, ImageFont
F='/home/user/Advisers/tools/studio/fonts/'
W,H=720,1280
B=lambda s:ImageFont.truetype(F+'PlexArabic-Bold.ttf',s)
M=lambda s:ImageFont.truetype(F+'PlexArabic-Medium.ttf',s)
NAVY=(14,30,44); GOLD=(255,214,64); RED=(214,64,64); GREEN=(52,168,96); SLATE=(36,58,78)
def base():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(14+10*t),int(30+12*t),int(44+18*t)))
    return im,d
def ct(d,x,y,txt,f,fill=(255,255,255)):
    d.text((x,y),txt,font=f,fill=fill,anchor='mm',direction='rtl',language='ar')

def board07(out):
    im,d=base()
    ct(d,360,230,'ليش السوق يخاف',B(44)); ct(d,360,286,'من تقرير الوظايف؟',B(44),GOLD)
    for cx,col,steps in [(522,RED,['وظايف وايد','فايدة أعلى','ضغط على الأسهم']),
                         (198,GREEN,['وظايف أقل','الفيدرالي يهدّي','الأسهم ترتاح'])]:
        y=370
        for i,s in enumerate(steps):
            d.rounded_rectangle([cx-136,y,cx+136,y+84],radius=22,fill=col if i!=1 else SLATE,outline=col,width=4)
            ct(d,cx,y+42,s,B(30)); y+=84
            if i<2:
                d.polygon([(cx-18,y+10),(cx+18,y+10),(cx,y+36)],fill=col); y+=46
    d.rounded_rectangle([100,726,620,790],radius=20,fill=GOLD)
    ct(d,360,758,'اجتماع الفيدرالي: 8 و9 ديسمبر',B(30),NAVY)
    im.save(out)

def board05(out):
    im,d=base()
    ct(d,360,230,'تقرير الوظايف الأمريكي',B(42)); ct(d,360,284,'الجمعة 4 ديسمبر • 4:30 العصر',M(30),GOLD)
    rows=[('المتوقع','90 ألف وظيفة',GOLD,NAVY),('الشهر اللي طاف','165 ألف (مفاجأة)',SLATE,(255,255,255)),('البطالة','4.1%',SLATE,(255,255,255))]
    y=360
    for lab,val,bg,fg in rows:
        d.rounded_rectangle([80,y,640,y+120],radius=24,fill=bg)
        ct(d,360,y+36,lab,M(28),fg if bg==GOLD else (170,205,215)); ct(d,360,y+84,val,B(42),fg)
        y+=144
    im.save(out)
board05(sys.argv[1]+'/board_05.png'); board07(sys.argv[1]+'/infographic_07.png')
