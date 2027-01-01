import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
F='../../fonts/PlexArabic-'
W,H=720,1280
bg=Image.open('stills/b.png').convert('RGB'); r=max(W/bg.width,H/bg.height)
bg=bg.resize((round(bg.width*r),round(bg.height*r))); bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H))
bg=ImageEnhance.Brightness(bg).enhance(0.35).convert('RGBA'); d=ImageDraw.Draw(bg)
G=(212,167,71,255); f=lambda s,b=True: ImageFont.truetype(F+('Bold' if b else 'Medium')+'.ttf',s)
c=lambda y,t,ft,fill=(255,255,255,255): d.text((W//2,y),t,font=ft,fill=fill,anchor='mm',direction='rtl',language='ar')
c(195,'لغز الذهب',f(64),G)
c(285,'لما تبيعهم بنفس اليوم',f(38)); c(338,'المحل يعطيك أكثر على أي واحد؟',f(36))
for i,(k,t) in enumerate([('أ','السوار، لأن شغله أحلى'),('ب','السبيكة'),('ج','نفس الشي')]):
    y=430+i*120; d.rounded_rectangle((70,y-46,W-70,y+46),22,fill=(10,22,26,215),outline=G,width=4)
    d.text((W-110,y),k+')',font=f(40),fill=G,anchor='rm',direction='rtl',language='ar')
    d.text((W-170,y),t,font=f(34,False),fill=(255,255,255,255),anchor='rm',direction='rtl',language='ar')
bg.convert('RGB').save('stills/options_nocta.png')
c(840,'جاوب بالتعليقات',f(34),G)
bg.convert('RGB').save('stills/options.png')
a=Image.open('stills/b.png').convert('RGB').resize((W,H)); o=Image.open('stills/options.png')
B=Image.new('RGB',(W*2+30,H+90),'white'); B.paste(a,(0,90)); B.paste(o,(W+30,90)); dd=ImageDraw.Draw(B)
dd.text((W//2,45),'1 — الثعلب: الهوك والسؤال والختام',font=f(30),fill='black',anchor='mm',direction='rtl',language='ar')
dd.text((W+30+W//2,45),'2 — شاشة الخيارات + العداد فوقها',font=f(30),fill='black',anchor='mm',direction='rtl',language='ar')
B.save('stills_board.jpg',quality=88)
