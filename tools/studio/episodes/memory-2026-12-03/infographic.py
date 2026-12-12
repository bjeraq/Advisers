# Ep23 full-screen boards (rules.infographic_fullscreen). 720x1280, RTL via raqm.
# line 05: reasons board (base + 3 transparent overlays, one per reason, cue-timed in episode.json)
# line 07: November drop board (base + reason overlay).
import sys, os
from PIL import Image, ImageDraw, ImageFont
F='/home/user/Advisers/tools/studio/fonts/'
W,H=720,1280
B=lambda s:ImageFont.truetype(F+'PlexArabic-Bold.ttf',s)
M=lambda s:ImageFont.truetype(F+'PlexArabic-Medium.ttf',s)
NAVY=(14,30,44); GOLD=(255,214,64); RED=(226,72,72); GREEN=(52,178,110); SLATE=(36,58,78); WHITE=(255,255,255); SUB=(170,205,215)
def base():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(14+10*t),int(30+12*t),int(44+18*t)))
    return im,d
def layer():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); return im,ImageDraw.Draw(im)
def ct(d,x,y,txt,f,fill=WHITE):
    d.text((x,y),txt,font=f,fill=fill,anchor='mm',direction='rtl',language='ar')
def row(d,y,num,title,sub,col):
    d.rounded_rectangle([60,y,600,y+132],radius=24,fill=SLATE,outline=col,width=4)
    d.ellipse([532,y+38,588,y+94],fill=col); ct(d,560,y+66,num,B(34),NAVY)
    ct(d,300,y+44,title,B(30)); ct(d,300,y+94,sub,M(24),SUB)
def reasons(out):
    im,d=base()
    ct(d,330,232,'ليش صعدت أسهم الذاكرة',B(42)); ct(d,330,288,'الأسبوع اللي طاف؟',B(42),GOLD)
    im.save(out+'/r05_base.png')
    items=[('1','غولدمان ساكس رفع تقييمه','لسهم مايكرون (3 ديسمبر)',GOLD),
           ('2','رئيس سانديسك:','طلب مراكز البيانات قوي',GOLD),
           ('3','نزل وايد بنوفمبر','ناس شرت ← صعد السعر',GREEN)]
    for i,(n,t,s,c) in enumerate(items):
        L,dd=layer(); row(dd,360+i*156,n,t,s,c); L.save(out+f'/r05_{i+1}.png')
def november(out):
    im,d=base()
    ct(d,330,232,'نوفمبر قبل الارتداد',B(44)); ct(d,330,288,'(30 أكتوبر ← 25 نوفمبر)',M(26),SUB)
    bars=[('مايكرون',32),('سانديسك',49)]
    for i,(name,p) in enumerate(bars):
        y=360+i*150
        ct(d,500,y+40,name,B(34))
        L=int(4.6*p); d.rounded_rectangle([600-L,y+78,600,y+126],radius=14,fill=RED)
        d.text((600-L-70,y+102),f'−{p}%',font=B(34),fill=RED,anchor='mm',direction='ltr')
    im.save(out+'/n07_base.png')
    L,dd=layer()
    dd.rounded_rectangle([60,690,600,800],radius=24,fill=GOLD)
    ct(dd,330,724,'السبب: سعر الذاكرة ما راح يزيد مثل قبل',B(25),NAVY)
    ct(dd,330,766,'← أرباح أقل من المتوقع',B(27),NAVY)
    L.save(out+'/n07_why.png')
o=sys.argv[1]; os.makedirs(o,exist_ok=True); reasons(o); november(o)
