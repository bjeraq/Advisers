"""Episode 22 (Salesforce) graphics: line 3 full-screen infographic, built step by step.
Arabic and numbers placed segment by segment (RTL). Run: python3 gfx.py"""
import os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(R,'../../../../..'))
F=ROOT+'/tools/studio/fonts/PlexArabic-Bold.ttf'; FM=ROOT+'/tools/studio/fonts/PlexArabic-Medium.ttf'
G=os.path.join(R,'..','graphics'); os.makedirs(G,exist_ok=True)
def f(sz,p=F): return ImageFont.truetype(p,sz,layout_engine=ImageFont.Layout.RAQM)
W,H=1080,1920; BG=(14,40,52); TEAL=(46,196,182); GOLD=(245,190,60); WHITE=(245,245,240); GREY=(150,165,175); TILE=(28,62,78)
def is_ar(s): return any('؀'<=c<='ۿ' for c in s)
def txt(d,xy,s,font,fill,anchor='mm'):
    kw=dict(direction='rtl',language='ar') if is_ar(s) else {}
    d.text(xy,s,font=font,fill=fill,anchor=anchor,**kw)

def icon_sales(d,cx,cy,c):   # person + rising bars
    d.ellipse((cx-95,cy-70,cx-35,cy-10),fill=c); d.rounded_rectangle((cx-115,cy,cx-15,cy+80),30,fill=c)
    for i,h in enumerate((40,70,100)): d.rectangle((cx+10+i*35,cy+80-h,cx+35+i*35,cy+80),fill=c)
def icon_service(d,cx,cy,c): # headset
    d.arc((cx-75,cy-75,cx+75,cy+75),200,340,fill=c,width=18)
    d.rounded_rectangle((cx-90,cy-10,cx-50,cy+60),14,fill=c); d.rounded_rectangle((cx+50,cy-10,cx+90,cy+60),14,fill=c)
    d.line((cx+70,cy+60,cx+70,cy+85,cx+20,cy+85),fill=c,width=12)
def icon_marketing(d,cx,cy,c): # megaphone
    d.polygon([(cx-80,cy-25),(cx+60,cy-80),(cx+60,cy+80),(cx-80,cy+25)],fill=c)
    d.rectangle((cx-100,cy-25,cx-80,cy+25),fill=c); d.rectangle((cx-70,cy+25,cx-40,cy+80),fill=c)
def icon_chat(d,cx,cy,c):    # chat bubbles (generic, no logo)
    d.rounded_rectangle((cx-110,cy-80,cx+40,cy+20),30,fill=c); d.polygon([(cx-80,cy+15),(cx-100,cy+55),(cx-50,cy+18)],fill=c)
    d.rounded_rectangle((cx-20,cy-20,cx+110,cy+70),30,fill=GOLD); d.polygon([(cx+80,cy+65),(cx+100,cy+100),(cx+55,cy+68)],fill=GOLD)
def icon_person(d,cx,cy,c,s=1.0):
    d.ellipse((cx-28*s,cy-90*s,cx+28*s,cy-34*s),fill=c); d.rounded_rectangle((cx-45*s,cy-25*s,cx+45*s,cy+50*s),int(25*s),fill=c)

def base(title=True):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    if title:
        txt(d,(540,250),'سيلزفورس تبيع برامج للشركات',f(62),WHITE)
        txt(d,(540,345),'تنظّم شغلها ويا عملاءها',f(50,FM),TEAL)
    return im,d
TILES=[('المبيعات','يتابعون كل عميل وكل صفقة',icon_sales),
       ('خدمة العملاء','يردون على الشكاوي',icon_service),
       ('التسويق','يرسلون العروض',icon_marketing)]
def tile(d,i,label,sub,ic,on=True):
    y0=470+i*300; c=WHITE if on else GREY
    d.rounded_rectangle((110,y0,970,y0+250),40,fill=TILE if on else (20,48,60))
    ic(d,820,y0+120,TEAL if on else GREY)
    txt(d,(640,y0+95),label,f(64),c,anchor='rm'); txt(d,(640,y0+175),sub,f(42,FM),GREY if not on else (200,215,220),anchor='rm')
def steps():
    for n in range(1,4):
        im,d=base()
        for i,(a,b,ic) in enumerate(TILES[:n]): tile(d,i,a,b,ic)
        if n==3: txt(d,(540,1440),'كله على الإنترنت بمكان واحد',f(54),GOLD)
        im.save(f'{G}/l03_step{n}.png')
    im,d=base(title=False)
    txt(d,(540,330),'وعندها بعد',f(60,FM),WHITE)
    icon_chat(d,540,700,TEAL)
    txt(d,(540,1000),'سلاك',f(110),WHITE); d.text((540,1130),'Slack',font=f(70,FM),fill=GOLD,anchor='mm')
    txt(d,(540,1270),'برنامج المحادثات اللي تستخدمه شركات وايد',f(46,FM),(200,215,220))
    im.save(f'{G}/l03_step4_slack.png')
    im,d=base(title=False)
    txt(d,(540,330),'شلون تربح؟',f(66),WHITE)
    for k in range(5): icon_person(d,220+k*160,760,TEAL,1.1)
    for k in range(5): txt(d,(220+k*160,880),'اشتراك',f(34,FM),GOLD)
    txt(d,(540,1080),'كل موظف يستخدم البرنامج',f(56),WHITE)
    txt(d,(540,1170),'شركته تدفع عنه اشتراك',f(56),GOLD)
    im.save(f'{G}/l03_step5_subscription.png')
if __name__=='__main__': steps(); print('ok',sorted(os.listdir(G)))
