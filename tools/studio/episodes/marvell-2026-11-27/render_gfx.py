import sys
from PIL import Image, ImageDraw, ImageFont
F='/home/user/Advisers/tools/studio/fonts/'
LG=(sys.argv[2] if len(sys.argv)>2 else 'logos')+'/'  # PNGs from npm @iconify-json/logos (nvidia, microsoft) + @iconify-json/fa6-brands (amazon)
OUT=sys.argv[1]
W,H=720,1280
BG=(0,0,0); PANEL=(12,22,27); TEAL=(47,211,192); GOLD=(217,169,64); WHITE=(240,240,240); GREY=(150,165,180)
GREEN=(70,200,110); RED=(230,80,80)
def font(sz,b=True): return ImageFont.truetype(F+('PlexArabic-Bold.ttf' if b else 'PlexArabic-Medium.ttf'),sz)
def txt(d,xy,s,sz,fill=WHITE,b=True,anchor='mm'):
    d.text(xy,s,font=font(sz,b),fill=fill,anchor=anchor,direction='rtl',language='ar')
def panel(y0,y1):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.rounded_rectangle((32,y0,596,y1),radius=28,fill=PANEL,outline=TEAL,width=4)
    return im,d
def pill(d,cx,cy,s,sz=34,fill=GOLD,tc=(20,20,20),w=None):
    f=font(sz); tw=d.textlength(s,font=f,direction='rtl',language='ar'); w=w or tw+60
    d.rounded_rectangle((cx-w/2,cy-sz*0.85,cx+w/2,cy+sz*0.85),radius=18,fill=fill)
    txt(d,(cx,cy),s,sz,fill=tc)
def chip(d,cx,cy,s=46,col=GREY):
    d.rounded_rectangle((cx-s/2,cy-s/2,cx+s/2,cy+s/2),radius=6,fill=col)
    for i in range(4):
        o=-s/2+s*(i+0.5)/4
        for (a,b2) in [((cx+o-3,cy-s/2-9),(cx+o+3,cy-s/2)),((cx+o-3,cy+s/2),(cx+o+3,cy+s/2+9)),((cx-s/2-9,cy+o-3),(cx-s/2,cy+o+3)),((cx+s/2,cy+o-3),(cx+s/2+9,cy+o+3))]:
            d.rectangle((a,b2),fill=col)
def logo(im,name,cx,cy,h):
    L=Image.open(LG+name).convert('RGBA'); r=h/L.height; L=L.resize((int(L.width*r),h))
    im.paste(L,(int(cx-L.width/2),int(cy-h/2)),L)
def white_box(d,x0,y0,x1,y1): d.rounded_rectangle((x0,y0,x1,y1),radius=16,fill=(250,250,250))

# G1: Nvidia vs Marvell (line 03)
im,d=panel(176,880)
txt(d,(314,236),'مثل إنفيديا؟ لا',44)
white_box(d,72,290,556,370); logo(im,'nvidia.png',314,330,56)
txt(d,(314,410),'شريحة جاهزة للكل',36)
for i,x in enumerate([214,314,414]): chip(d,x,478,46,GREY)
d.line((92,540,536,540),fill=(40,60,70),width=2)
white_box(d,72,568,556,648); txt(d,(314,608),'MARVELL',48,fill=(200,16,46))
txt(d,(314,690),'شريحة مفصّلة لشركة وحدة',36)
white_box(d,92,736,300,816); logo(im,'amazon.png',150,776,56); d.text((240,776),'amazon',font=ImageFont.truetype(F+'PlexArabic-Bold.ttf',34),fill=(20,20,20),anchor='mm')
white_box(d,328,736,536,816); logo(im,'microsoft.png',432,776,40)
txt(d,(314,852),'يصممون وياها شرائحهم',30,fill=GOLD)
im.save(OUT+'/g1_chips.png')

# G2: question 1 (line 07)
im,d=panel(176,800)
pill(d,314,236,'السؤال 1')
txt(d,(314,330),'ليش شريته؟',58)
d.rounded_rectangle((72,410,556,540),radius=20,outline=TEAL,width=3)
txt(d,(314,455),'تخليه كم سنة',40); txt(d,(314,505),'يهمك وين رايحة الشركة',28,fill=GREY,b=False)
txt(d,(314,580),'ولا',34,fill=GOLD)
d.rounded_rectangle((72,620,556,750),radius=20,outline=RED,width=3)
txt(d,(314,665),'تبي ربح سريع',40); txt(d,(314,715),'مخاطرة ثانية',28,fill=GREY,b=False)
im.save(OUT+'/g2_q1.png')

# G3: question 2 (line 08)
im,d=panel(176,800)
pill(d,314,236,'السؤال 2')
txt(d,(314,320),'هل تتحمل حركة كبيرة',44); txt(d,(314,378),'بليلة وحدة؟',44)
d.rounded_rectangle((72,440,556,590),radius=20,fill=(25,38,45))
txt(d,(314,480),'أغسطس: أرقام زينة',34)
txt(d,(314,545),'السهم نزل 10% ثاني يوم',40,fill=RED)
d.rounded_rectangle((72,620,556,750),radius=20,fill=(25,38,45))
txt(d,(314,660),'من القمة (يونيو)',32,fill=GREY,b=False)
txt(d,(314,712),'نزل 56%',46,fill=RED)
im.save(OUT+'/g3_q2.png')

# G4: question 3 (line 09)
im,d=panel(176,880)
pill(d,314,236,'السؤال 3')
txt(d,(314,315),'هل تعرف شنو تطالع؟',46)
txt(d,(314,385),'أرقام هالربع معروفة: حوالي 3.15 مليار $',28,fill=GREY,b=False)
d.rounded_rectangle((72,425,556,600),radius=20,outline=GOLD,width=3)
txt(d,(314,465),'توقعات الربع الياي',38,fill=GOLD)
txt(d,(314,510),'(نوفمبر–يناير)',26,fill=GREY,b=False)
txt(d,(314,560),'السوق ينطر حوالي 3.74 مليار $',38)
d.rounded_rectangle((72,630,556,740),radius=20,fill=(20,60,35))
txt(d,(314,685),'أعلى منه = إشارة زينة',36,fill=GREEN)
d.rounded_rectangle((72,760,556,860),radius=20,fill=(70,22,22))
txt(d,(314,810),'أقل منه = ضغط على السهم',36,fill=RED)
im.save(OUT+'/g4_q3.png')
print('done')

# fit each panel inside the IG safe band (y 198-806, right edge <= 596), Bader-approved layout scaled down
spans={'g1_chips':(176,884),'g2_q1':(176,804),'g3_q2':(176,804),'g4_q3':(176,884)}
for n,(y0,y1) in spans.items():
    im=Image.open(OUT+'/'+n+'.png').convert('RGB')
    crop=im.crop((28,y0-4,600,y1)); top,bot=198,806; s=min(1.0,(bot-top)/crop.height)
    c2=crop.resize((int(crop.width*s),int(crop.height*s)),Image.LANCZOS)
    out=Image.new('RGB',(720,1280),(0,0,0)); out.paste(c2,(int(314-c2.width/2),top)); out.save(OUT+'/'+n+'.png')
