"""Episode 16 graphics: mixed Arabic/number text placed segment by segment (right to left),
so numbers never flip sides. Run: ~/studio-venv/bin/python gfx.py <stills_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(R,'../../../../..'))
F=ROOT+'/tools/studio/fonts/PlexArabic-Bold.ttf'; FM=ROOT+'/tools/studio/fonts/PlexArabic-Medium.ttf'
G=os.path.join(R,'..','graphics'); os.makedirs(G,exist_ok=True)
def f(sz,p=F): return ImageFont.truetype(p,sz,layout_engine=ImageFont.Layout.RAQM)
W,H=1080,1920; BG=(14,40,52); TEAL=(46,196,182); GOLD=(245,190,60); WHITE=(245,245,240); GREY=(150,165,175)
def is_ar(s): return any('؀'<=c<='ۿ' for c in s)
def seg_w(d,s,font):
    kw=dict(direction='rtl',language='ar') if is_ar(s) else dict(direction='ltr')
    return d.textlength(s,font=font,**kw),kw
def line(d,cx,cy,segs,font,fill,gap=None,anchor='center'):
    """segs in READING order (first = rightmost). Each seg str or (str,color)."""
    segs=[s if isinstance(s,tuple) else (s,fill) for s in segs]
    gap=font.size*0.28 if gap is None else gap
    ws=[seg_w(d,s,font) for s,_ in segs]; total=sum(w for w,_ in ws)+gap*(len(segs)-1)
    x=cx+total/2 if anchor=='center' else cx
    for (s,c),(w,kw) in zip(segs,ws):
        d.text((x,cy),s,font=font,fill=c,anchor='rm',**kw); x-=w+gap
    return total
def canvas(): im=Image.new('RGB',(W,H),BG); return im,ImageDraw.Draw(im)
def card(im,rows,y=250,bg=(14,40,52,215),sz=60):
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov); h=110*len(rows)+60
    d.rounded_rectangle((90,y,990,y+h),36,fill=bg)
    for i,segs in enumerate(rows): line(d,540,y+85+i*110,segs,f(sz),WHITE)
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
def pill(im):
    d=ImageDraw.Draw(im); d.rounded_rectangle((150,1380,930,1450),35,fill=(0,0,0))
    line(d,540,1415,['معلومة عامة مو توصية • الأرباح مو مضمونة'],f(34,FM),(235,235,235)); return im

def calculator():
    im,d=canvas()
    line(d,540,300,['شلون تحسبها بالآلة الحاسبة؟'],f(64),WHITE)
    cx0,cy0,cx1,cy1=240,420,840,1420
    d.rounded_rectangle((cx0,cy0,cx1,cy1),48,fill=(32,36,44),outline=(70,78,92),width=6)
    d.rounded_rectangle((cx0+40,cy0+50,cx1-40,cy0+250),24,fill=(200,226,200))
    d.text((cx1-70,cy0+105),'72 ÷ 8 =',font=f(54,FM),fill=(60,80,60),anchor='rm')
    d.text((cx1-70,cy0+195),'9',font=f(110),fill=(20,40,20),anchor='rm')
    keys=[['7','8','9','÷'],['4','5','6','×'],['1','2','3','−'],['0','.','=','+']]
    hi={'7':GOLD,'2':GOLD,'8':GOLD,'÷':TEAL,'=':TEAL}; kw=(cx1-cx0-80-72)//4; kh=150
    for r,row in enumerate(keys):
        for c,k in enumerate(row):
            x0=cx0+40+c*(kw+24); y0=cy0+300+r*(kh+24)
            d.rounded_rectangle((x0,y0,x0+kw,y0+kh),26,fill=hi.get(k,(60,66,78)))
            d.text((x0+kw//2,y0+kh//2),k,font=f(66),fill=(20,20,20) if k in hi else WHITE,anchor='mm')
    line(d,540,1500,['اضغط بالترتيب:'],f(46,FM),WHITE)
    d.text((540,1585),'72  ÷  8  =  9',font=f(72),fill=GOLD,anchor='mm')
    line(d,540,1690,['نسبة الربح بالسنة',('8%',GOLD)],f(46,FM),WHITE,gap=40)
    line(d,540,1770,['سنين لين فلوسك تصير ضعفها',('9',GOLD)],f(46,FM),WHITE,gap=40)
    line(d,540,1860,['نقسم على النسبة، مو على المبلغ'],f(44),TEAL)
    im.save(G+'/calculator_72.png')

def doubling():
    steps=[('1,000',None),('2,000',['بعد','9','سنين']),('4,000',['بعد','18','سنة']),('8,000',['بعد','27','سنة'])]
    for n in range(1,5):
        im,d=canvas(); line(d,540,300,['ربح','8%','بالسنة'],f(64),WHITE); y=440
        for i,(amt,lab) in enumerate(steps[:n]):
            w=380+i*110; h=135; x0=540-w//2; cur=i==n-1
            d.rounded_rectangle((x0,y,x0+w,y+h),36,fill=GOLD if cur else (60,90,104))
            line(d,540,y+h//2,[(amt,(20,20,20) if cur else WHITE),('د.ك',(20,20,20) if cur else GREY)],f(70),WHITE,gap=24)
            if lab: line(d,540,y-40,lab,f(38,FM),TEAL)
            y+=h+80
        line(d,540,1800,['مثال بربح','8%','بالسنة — الأرباح مو مضمونة'],f(36,FM),GREY)
        im.save(G+f'/doubling_{n}.png')

def compare(stage=4):
    im,d=canvas(); line(d,540,330,['كم سنة لين تتضاعف؟'],f(64),WHITE)
    def bar(y,pct,yrs,unit,col):
        w=int(700*yrs/18); x1=960; x0=x1-w
        d.rounded_rectangle((x0,y-55,x1,y+55),28,fill=col)
        line(d,x1-25,y,[str(yrs),unit],f(48),(20,20,20),anchor='right')
        d.text((x0-30,y),pct,font=f(70),fill=col,anchor='rm')
    bar(700,'4%',18,'سنة',GREY)
    if stage>=2: bar(980,'8%',9,'سنين',TEAL)
    if stage>=3: line(d,540,1260,['ضاعفت الربح = نص المدة'],f(62),GOLD)
    if stage>=4: line(d,540,1420,['السر: تبدأ مبكّر'],f(80),WHITE)
    im.save(G+('/compare_4_8.png' if stage==4 else f'/compare_{stage}.png'))

def inflation_card():
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rounded_rectangle((90,300,990,720),40,fill=(120,20,20,225))
    line(d,540,390,['فلوس بدون ربح + غلاء','3%'],f(56),WHITE)
    line(d,540,500,['نص القيمة'],f(86),(255,210,210))
    line(d,540,620,['بحوالي','24','سنة'],f(64),WHITE)
    ov.save(G+'/inflation_card.png')

def board(S):
    def load(p): return Image.open(p).convert('RGB').resize((W,H))
    p=[]
    p.append((pill(card(load(S+'/s1.png'),[['تضخم','3%','= نص القيمة بـ','24','سنة']])),'1 • سطر 01 الغزالة (شفاه) — الهوك'))
    p.append((pill(load(S+'/s2.png')),'2 • سطر 02 الجمل (شفاه)'))
    p.append((pill(card(load(S+'/s3.png'),[['72','÷ نسبة الربح بالسنة'],['=','سنين المضاعفة']])),'3 • سطر 03 الجمل (صوت فوق الدفتر)'))
    p.append((pill(load(S+'/s4.png')),'4 • سطر 04 الغزالة (شفاه)'))
    p.append((load(G+'/calculator_72.png'),'5أ • سطر 05: الآلة الحاسبة (شاشة كاملة)'))
    p.append((load(G+'/doubling_4.png'),'5ب • سطر 05: السلسلة تكبر خطوة خطوة'))
    p.append((pill(load(S+'/s4.png')),'6 • سطر 06 الغزالة تنصدم (شفاه، نفس كادر 4)'))
    p.append((load(G+'/compare_4_8.png'),'7 • سطر 07: 4% ضد 8% (شاشة كاملة)'))
    p.append((pill(Image.alpha_composite(load(S+'/s5.png').convert('RGBA'),Image.open(G+'/inflation_card.png')).convert('RGB')),'8 • سطر 08 الجمل (صوت فوق الحصالة)'))
    p.append((pill(card(load(S+'/s6.png'),[['سؤال: ربح','6%','بالسنة'],['بعد كم سنة تتضاعف؟']])),'9 • سطر 09 الغزالة للكاميرا (شفاه) — الختام'))
    pw,ph=360,640; cols=5; capH=70
    b=Image.new('RGB',(cols*(pw+16)+16,2*(ph+capH+16)+106),(30,30,34)); d=ImageDraw.Draw(b)
    line(d,b.width//2,50,['الحلقة 16 • قاعدة','72','— لوحة الصور (شاليه الخيران)'],f(40),GOLD)
    for i,(im,c) in enumerate(p):
        r,cl=divmod(i,cols); cl=cols-1-cl; x=16+cl*(pw+16); y=106+r*(ph+capH+16)
        b.paste(im.resize((pw,ph)),(x,y))
        d.text((x+pw-6,y+ph+34),c,font=f(19,FM),fill=(240,240,240),anchor='rm',direction='rtl',language='ar')
    b.save(os.path.join(R,'..','stills_board.jpg'),quality=88)

def overlays():
    """Transparent full-frame cards for build.py extra_cards (ov/<name>.png), both sizes."""
    def ov_card(rows,y=230,sz=56,bg=(14,40,52,215)):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); h=100*len(rows)+50
        d.rounded_rectangle((90,y,990,y+h),36,fill=bg)
        for i,segs in enumerate(rows): line(d,540,y+75+i*100,segs,f(sz),WHITE)
        return im
    def slim(segs,y=232,sz=50):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.rounded_rectangle((120,y,960,y+104),30,fill=(14,40,52,225)); line(d,540,y+52,segs,f(sz),WHITE); return im
    out={'g_hook':slim(['تضخم','3%','= نص القيمة بـ','24','سنة']),
         'g_rule':ov_card([['72','÷ نسبة الربح بالسنة'],['=','سنين المضاعفة']]),
         'g_infl':Image.open(G+'/inflation_card.png'),
         'g_q':ov_card([['سؤال: ربح','6%','بالسنة'],['بعد كم سنة تتضاعف؟']],y=1090)}
    for n in (1,2,3,4): out[f'g_dbl{n}']=Image.open(G+f'/doubling_{n}.png').convert('RGBA')
    for n in (2,3,4): out[f'g_cmp{n}']=Image.open(G+(f'/compare_{n}.png' if n<4 else '/compare_4_8.png')).convert('RGBA')
    for res,(w,h) in {'1080':(1080,1920),'720':(720,1280)}.items():
        dd=os.path.join(G,'ov'+res); os.makedirs(dd,exist_ok=True)
        for k,im in out.items(): im.resize((w,h),Image.LANCZOS).save(os.path.join(dd,k+'.png'))

if __name__=='__main__':
    calculator(); doubling(); [compare(i) for i in (1,2,3,4)]; inflation_card(); overlays()
    if len(sys.argv)>1: board(sys.argv[1])
