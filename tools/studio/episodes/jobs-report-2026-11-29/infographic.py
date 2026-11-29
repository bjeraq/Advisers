# Line 07 full-screen infographic (rules.infographic_fullscreen). 720x1280, RTL via raqm.
import sys
from PIL import Image, ImageDraw, ImageFont
F='/home/user/Advisers/tools/studio/fonts/'
S=int(sys.argv[2]) if len(sys.argv)>2 else 1
W,H=720*S,1280*S
im=Image.new('RGB',(W,H),(14,30,44)); d=ImageDraw.Draw(im)
for y in range(H):  # soft vertical gradient
    t=y/H; d.line([(0,y),(W,y)],fill=(int(14+10*t),int(30+12*t),int(44+18*t)))
B=lambda s:ImageFont.truetype(F+'PlexArabic-Bold.ttf',s*S)
M=lambda s:ImageFont.truetype(F+'PlexArabic-Medium.ttf',s*S)
def ct(x,y,txt,f,fill=(255,255,255)):
    d.text((x*S,y*S),txt,font=f,fill=fill,anchor='mm',direction='rtl',language='ar')
ct(360,215,'ليش السوق يخاف',B(46))
ct(360,272,'من تقرير الوظايف؟',B(46),(255,214,64))
cols=[(540,(214,64,64),['وظايف وايد','فايدة أعلى','ضغط على الأسهم'],'▼'),
      (180,(52,168,96),['وظايف أقل','الفيدرالي يهدّي','الأسهم ترتاح'],'▼')]
for cx,col,steps,arr in cols:
    y=360
    for i,s in enumerate(steps):
        d.rounded_rectangle([(cx-150)*S,y*S,(cx+150)*S,(y+96)*S],radius=22*S,fill=col if i in(0,2) else (36,58,78),outline=col,width=4*S)
        ct(cx,y+48,s,B(34))
        y+=96
        if i<2:
            d.polygon([((cx-20)*S,(y+14)*S),((cx+20)*S,(y+14)*S),(cx*S,(y+44)*S)],fill=col); y+=58
d.rounded_rectangle([90*S,770*S,630*S,840*S],radius=20*S,fill=(255,214,64))
ct(360,805,'اجتماع الفيدرالي: 8 و9 ديسمبر',B(32),(14,30,44))
im.save(sys.argv[1])
