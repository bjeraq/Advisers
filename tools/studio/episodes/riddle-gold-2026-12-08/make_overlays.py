#!/usr/bin/env python3
"""Ep29 riddle: local overlays (0 credits) — top label, scene captions, disclaimer strip, options+countdown frames."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(D,'../../fonts/PlexArabic-')
W,H=720,1280; G=(212,167,71,255); WH=(255,255,255,255)
f=lambda s,b=True: ImageFont.truetype(F+('Bold' if b else 'Medium')+'.ttf',s)
def T(d,xy,t,ft,fill=WH,anchor='mm'): d.text(xy,t,font=ft,fill=fill,anchor=anchor,direction='rtl',language='ar')
def pill(d,cy,t,ft,pad=22,fill=(10,22,26,215),out=G):
    w=d.textlength(t,font=ft,direction='rtl',language='ar'); h=ft.size+24
    d.rounded_rectangle((W/2-w/2-pad,cy-h/2,W/2+w/2+pad,cy+h/2),18,fill=fill,outline=out,width=3); T(d,(W/2,cy),t,ft)
def disc(d): pill(d,950,'تحليل لا توصية • معلومات بتاريخ 18 ديسمبر 2026',f(22,False),pad=16,fill=(0,0,0,170),out=None)
def label(d): pill(d,190,'لغز الاستثمار',f(30),fill=(10,22,26,200))
B=os.path.join(D,'build'); os.makedirs(B,exist_ok=True)
# scene A overlay (question)
im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); label(d)
pill(d,840,'سبيكة 100 غرام  و  سوار 100 غرام',f(32)); pill(d,900-4+0,'',f(1)) if False else None
pill(d,905,'الاثنين عيار 21',f(30)); disc(d); im.save(f'{B}/ov_question.png')
# scene D overlay (closing)
im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); label(d)
pill(d,820,'جاوب بالتعليقات: أ ، ب ، ولا ج؟',f(32)); pill(d,890,'الجواب باجر بالستوري',f(30)); disc(d); im.save(f'{B}/ov_closing.png')
# options frame (+disclaimer) and countdown frames
opt=Image.open(os.path.join(D,'stills/options.png')).convert('RGBA')
im=opt.copy(); d=ImageDraw.Draw(im); disc(d); im.save(f'{B}/options_full.png')
for k in range(5,0,-1):
    im=Image.open(os.path.join(D,'stills/options_nocta.png')).convert('RGBA'); d=ImageDraw.Draw(im)
    # cover «جاوب بالتعليقات» with the countdown circle
    cy,R=835,62; d.ellipse((W/2-R,cy-R,W/2+R,cy+R),fill=(10,22,26,240),outline=G,width=6)
    T(d,(W/2,cy-4),str(k),f(84)); disc(d); im.save(f'{B}/cd_{k}.png')
print('ok')
