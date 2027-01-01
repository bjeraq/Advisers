#!/usr/bin/env python3
"""Ep29 answer story 1080x1920 (local, 0 credits). Story safe zone: text between ~14% and ~80% height.
usage: make_story.py [price_date_label] [amount_label]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(D,'../../fonts/PlexArabic-')
date=sys.argv[1] if len(sys.argv)>1 else '8 ديسمبر 2026'
amt=sys.argv[2] if len(sys.argv)>2 else 'حوالي 3,300 دينار'
W,H=1080,1920; G=(212,167,71,255); WH=(255,255,255,255); GR=(85,207,160,255)
f=lambda s,b=True: ImageFont.truetype(F+('Bold' if b else 'Medium')+'.ttf',s)
bg=Image.open(f'{D}/stills/b.png').convert('RGB'); r=max(W/bg.width,H/bg.height)
bg=bg.resize((round(bg.width*r),round(bg.height*r))); bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H))
im=ImageEnhance.Brightness(bg).enhance(0.3).convert('RGBA'); d=ImageDraw.Draw(im)
def T(y,t,ft,fill=WH): d.text((W//2,y),t,font=ft,fill=fill,anchor='mm',direction='rtl',language='ar')
def box(y0,y1,out=G): d.rounded_rectangle((70,y0,W-70,y1),30,fill=(10,22,26,225),outline=out,width=5)
T(330,'جواب لغز الذهب',f(84),G)
T(420,'سبيكة 100 غرام وسوار 100 غرام، الاثنين عيار 21',f(36,False))
box(490,650,GR); T(570,'الجواب: ج) نفس الشي',f(76),GR)
box(700,1250)
lines=[('المحل يشتري الذهب بالوزن',f(48)),('على سعر العيار',f(48)),('ما يحسب لك شغل السوار',f(44,False)),
       ('',None),(f'100 غرام عيار 21 = {amt}',f(46)),(f'(بأسعار {date})',f(36,False)),('',None),
       ('الفرق كان وقت الشرا:',f(44,False)),('المصنعية اللي دفعتها على السوار',f(46)),('ما ترجع لك لما تبيع',f(46))]
y=770
for t,ft in lines:
    if ft: T(y,t,ft, G if t.startswith('100') else WH); y+=58
    else: y+=22
T(1340,'تابعنا عشان اللغز الياي',f(44),G)
T(1430,f'تحليل لا توصية • معلومات بتاريخ {date}',f(32,False))
im.convert('RGB').save(f'{D}/story_answer.png'); print(f'{D}/story_answer.png')
