#!/usr/bin/env python3
"""Ep38 answer story: 3 slides 1080x1920 (local, 0 credits). Text between ~14% and ~80% height.
usage: make_story.py [date_label]   (date = day the answer is posted)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(D,'../../fonts/PlexArabic-')
date=sys.argv[1] if len(sys.argv)>1 else '20 ديسمبر 2026'
W,H=1080,1920; G=(212,167,71,255); WH=(255,255,255,255); GR=(85,207,160,255)
f=lambda s,b=True: ImageFont.truetype(F+('Bold' if b else 'Medium')+'.ttf',s)
def base():
    bg=Image.open(f'{D}/stills/a.png').convert('RGB'); r=max(W/bg.width,H/bg.height)
    bg=bg.resize((round(bg.width*r),round(bg.height*r))); bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H))
    im=ImageEnhance.Brightness(bg).enhance(0.28).convert('RGBA'); return im, ImageDraw.Draw(im)
def T(d,y,t,ft,fill=WH): d.text((W//2,y),t,font=ft,fill=fill,anchor='mm',direction='rtl',language='ar')
def box(d,y0,y1,out=G): d.rounded_rectangle((70,y0,W-70,y1),30,fill=(10,22,26,225),outline=out,width=5)
def foot(d,y=1480): T(d,y,'عادةً، مو دايماً • تحليل لا توصية',f(32,False)); T(d,y+50,f'معلومات بتاريخ {date}',f(32,False))
out=[]
im,d=base(); T(d,360,'جواب لغز أمس 🧩'.replace(' 🧩',''),f(84),G)
T(d,470,'وديعة 1,000 دينار بفايدة 4%',f(46)); T(d,540,'كم تربح بالسنة؟',f(46))
box(d,640,820,GR); T(d,730,'ب) 40 دينار',f(96),GR)
T(d,920,'لأن 4% من ألف = 40',f(50)); foot(d); out.append(im)
im,d=base(); T(d,360,'الحسبة',f(84),G); box(d,460,1020)
T(d,560,'كل 100 دينار تربح 4',f(60)); T(d,660,'والألف فيها 10 مرات 100: يعني 40 دينار',f(44),GR)
T(d,790,'يعني حوالي 3.3 دينار بالشهر',f(46)); T(d,900,'فايدة 4% باللغز مثال، كل بنك له سعره',f(44,False)); foot(d); out.append(im)
im,d=base(); T(d,330,'ليش يهمك رفع المركزي؟',f(70),G)
T(d,420,'سعر الخصم صار 4% بدل 3.5% (من 10 ديسمبر)',f(36,False))
rows=[('الودايع','عادةً تعطي أكثر لما المركزي يرفع'),('الذهب','عادةً يتضغط: ما يعطي عائد،'),('','والوديعة صارت تعطي أكثر'),('الأسهم','عادةً تتضغط: القروض تغلى على الشركات'),('','وبعض الفلوس تروح للودايع')]
box(d,490,1080); y=570
for k,t in rows:
    if k: T(d,y,k,f(52),G); y+=66
    T(d,y,t,f(40,False)); y+=62
foot(d,1180); out.append(im)
for i,im in enumerate(out,1): im.convert('RGB').save(f'{D}/build/story_{i}.png')
print('ok')
