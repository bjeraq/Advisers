"""ريل «لو حطيت 1000 دينار»: عداد فلوس يركض من سنة الشراء لين القمة، وبعدين الطيحة لين اليوم.
كل شي بموسيقى ومؤثرات صوتية (ممنوع ريل صامت).

    python3 tools/studio/moneyreel.py SPEC.json SOUNDS_DIR OUT.mp4

SOUNDS_DIR فيه ملفات المؤثرات والموسيقى بهالأسماء:
  musicA.mp3 (حماسية للصعود) musicB.mp3 (هادية للدرس)
  pop swipe rewind boom darkboom tick kaching coins riser cheer scratch whistle bell whoosh (.mp3)
المؤثرات من مكتبة إبدميك ساوند عن طريق هيغزفيلد (تحميل جديد لكل فيديو)، والموسيقى مولّدة.
البيانات لازم تكون حقيقية من تريدنق فيو (انظر spec.json في مجلد الحلقة).
"""

from __future__ import annotations

import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from soundmix import mix  # noqa: E402

FONTS = os.path.join(HERE, "fonts")
FPS = 30
W, H = 1080, 1920

# التوقيت (ثواني)
T = {
    "hook": [0.0, 0.55, 1.15], "rewind": 2.2, "slam": 2.9, "run0": 3.3, "run1": 11.8,
    "scratch": 13.1, "pause": 13.35, "drop0": 13.8, "drop1": 15.7, "res": [16.1, 16.8],
    "musicB": 16.3, "lesson": [17.8, 18.9, 20.1], "question": 21.9, "end": 24.1, "total": 26.6,
}

RENDER_JS = r"""
const {chromium}=require('playwright');
(async()=>{const [htmlPath,outDir,frames,fps]=process.argv.slice(2);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await pg.goto('file://'+htmlPath);await pg.waitForTimeout(700);
for(let i=0;i<+frames;i++){await pg.evaluate(t=>window.setT(t),i/+fps);
 await pg.screenshot({path:outDir+'/f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def gold(s: str) -> str:
    return esc(s).replace("[[", '<b class="g">').replace("]]", "</b>")


def days(d: str) -> int:
    return datetime.date.fromisoformat(d).toordinal()


def html(spec: dict) -> str:
    amt = spec["amount"]
    buy = spec["buy"][1]
    rise = [[days(d), amt * p / buy, int(d[:4])] for d, p in spec["rise"]]
    drop = [[days(d), amt * p / buy, int(d[:4])] for d, p in spec["drop"]]
    ms = [{"d": days(m["date"]), "text": m["text"], "tone": m.get("tone", "pos")} for m in spec["milestones"]]
    y0, yp, y1 = int(spec["rise"][0][0][:4]), int(spec["rise"][-1][0][:4]), int(spec["drop"][-1][0][:4])
    data = json.dumps({"rise": rise, "drop": drop, "ms": ms, "T": T, "peak_text": spec["peak_text"],
                       "today": spec["today_label"], "zoom": spec["zoom_label"], "y0": y0, "yp": yp, "y1": y1,
                       "pw": spec.get("time_pow", 1), "rain": spec.get("rain", ["💵", "💰", "💰"])},
                      ensure_ascii=False)
    hook = "".join(f'<p class="h h{i}">{gold(x)}</p>' for i, x in enumerate(spec["hook"]))
    res = "".join(f'<div class="chip neg r{i}">{esc(x)}</div>' for i, x in enumerate(spec["result"]))
    lesson = "".join(f'<p class="l{i}">{esc(x)}</p>' for i, x in enumerate(spec["lesson"]))
    q = spec["question"]
    end = spec["end"]
    return f"""<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Medium.ttf');font-weight:500}}
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0f1a1c;font-family:Plex,'Noto Color Emoji',sans-serif;color:#e9efed}}
#stage{{position:absolute;inset:0;overflow:hidden}}
#bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 35%,#1b3134 0%,#0f1a1c 62%)}}
#brand{{position:absolute;top:70px;left:0;right:0;text-align:center;font-size:36px;color:#9fb0ad;font-weight:500}}
#hook{{position:absolute;left:50px;right:50px;top:560px;text-align:center}}
#hook .h{{font-weight:700;line-height:1.35;opacity:0}} .h0{{font-size:96px}} .h1{{font-size:84px;margin-top:20px}} .h2{{font-size:100px;color:#3cc2b0;margin-top:34px}}
.g{{color:#d8b25e;font-size:118px}}
#rw{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0}}
#rw .yr{{font-weight:700;font-size:260px;color:#d8b25e;filter:blur(3px)}}
#rw svg{{position:absolute;inset:0}}
#main{{position:absolute;inset:0;opacity:0}}
#year{{position:absolute;top:170px;left:0;right:0;text-align:center}}
#year span{{display:inline-block;font-weight:700;font-size:96px;color:#d8b25e;background:#182a2c;border-radius:40px;padding:4px 56px}}
#money{{position:absolute;top:350px;left:0;right:0;text-align:center;font-weight:700;white-space:nowrap}}
#money .n{{font-size:190px;display:inline-block;direction:ltr}} #money .c{{font-size:72px;margin-right:18px;color:#9fb0ad}}
#mult{{position:absolute;top:610px;left:0;right:0;text-align:center;font-size:58px;font-weight:700;color:#3cc2b0;direction:ltr}}
canvas{{position:absolute;left:0;top:700px}}
#zoom{{position:absolute;top:730px;font-size:32px;color:#9fb0ad;opacity:0;white-space:nowrap}}
.chip{{position:absolute;left:50%;transform:translateX(-50%);font-weight:700;font-size:52px;padding:16px 40px;border-radius:30px;background:#182a2c;border:4px solid #3cc2b0;white-space:nowrap;opacity:0}}
.chip.neg{{border-color:#e06a45;color:#ffd9cf}}
#ms{{top:1480px}} .r0{{top:1470px}} .r1{{top:1580px}}
#pause{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:190px;opacity:0;text-shadow:0 10px 50px #000}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}}
.coin{{position:absolute;font-size:90px;opacity:0}}
#lesson{{position:absolute;left:50px;right:50px;top:760px;background:#d8b25e;color:#0f1a1c;border-radius:40px;padding:50px 40px;text-align:center;opacity:0}}
#lesson p{{font-weight:700;font-size:58px;line-height:1.45;opacity:0}} #lesson .l2{{font-size:70px;margin-top:24px}}
#q{{position:absolute;left:50px;right:50px;top:1360px;text-align:center;opacity:0}}
#q .a{{font-weight:700;font-size:56px;line-height:1.4}} #q .b{{display:inline-block;margin-top:24px;font-weight:700;font-size:52px;background:#3cc2b0;color:#0f1a1c;border-radius:30px;padding:14px 44px}}
#end{{position:absolute;inset:0;background:#0f1a1c;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;opacity:0;text-align:center;padding:0 80px}}
#end .t{{font-weight:700;font-size:96px;color:#d8b25e}} #end .l{{font-size:50px;color:#e9efed;font-weight:700}} #end .n{{font-size:34px;color:#9fb0ad;line-height:1.5}} #end .c{{font-weight:700;font-size:58px;background:#3cc2b0;color:#0f1a1c;border-radius:30px;padding:22px 48px}}
</style></head><body><div id="stage">
<div id="bg"></div><div id="brand">ميزان الاستثمار ⚖️</div>
<div id="hook">{hook}</div>
<div id="rw"><svg width="{W}" height="{H}"></svg><div class="yr">{y1}</div></div>
<div id="main">
 <div id="year"><span>{y0}</span></div>
 <div id="money"><span class="n">1,000</span><span class="c">{esc(spec['currency'])}</span></div>
 <div id="mult">×1.0</div>
 <canvas id="cv" width="{W}" height="760"></canvas><div id="zoom"></div>
 <div class="chip" id="ms"></div>{res}
</div>
<div id="pause">{esc(spec['pause_text'])}</div>
<div id="lesson">{lesson}</div>
<div id="q"><div class="a">{esc(q[0])}</div><div class="b">{esc(q[1])}</div></div>
<div id="flash"></div>
<div id="end"><div class="t">{esc(end['title'])}</div><div class="l">{esc(end['line'])}</div><div class="n">{esc(end.get('note',''))}</div><div class="c">{esc(end['cta'])}</div></div>
</div>
<script>
const D={data};const T=D.T;const R=D.rise,P=D.drop;
const d0=R[0][0],dPk=R[R.length-1][0],dEnd=P[P.length-1][0];
const vPk=R[R.length-1][1];const VMAX=vPk*1.08;
const cv=document.getElementById('cv'),cx=cv.getContext('2d');
const L=70,XS=860,XR=1010,TOP=60,BOT=700;
const X=d=>d<=dPk?L+(XS-L)*(d-d0)/(dPk-d0):XS+(XR-XS)*(d-dPk)/(dEnd-dPk);
const Y=v=>BOT-(BOT-TOP)*v/VMAX;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
function interp(S,d){{for(let i=1;i<S.length;i++)if(S[i][0]>=d){{const a=S[i-1],b=S[i];const f=(d-a[0])/(b[0]-a[0]||1);return [a[1]+(b[1]-a[1])*f,a[2]]}}return [S[S.length-1][1],S[S.length-1][2]]}}
function pop(el,t,at,dur=0.28){{const p=lin(t,at,at+dur);if(t<at){{el.style.opacity=0;return}}
 const s=p<0.6?0.6+0.55*(p/0.6):1.15-0.15*((p-0.6)/0.4);el.style.opacity=clamp(p*2.5);el.style.scale=s}}
const fmt=v=>Math.round(v).toLocaleString('en-US');
const hk=[...document.querySelectorAll('#hook .h')];
const ms=document.getElementById('ms'),money=document.querySelector('#money .n'),mult=document.getElementById('mult');
const yr=document.querySelector('#year span'),main=document.getElementById('main');
const rs=[...document.querySelectorAll('.r0,.r1')],ls=[...document.querySelectorAll('#lesson p')];
const tOf=d=>T.run0+(T.run1-T.run0)*Math.pow((d-d0)/(dPk-d0),D.pw);
const yearT=[];for(let y=D.y0+1;y<=D.yp;y++)yearT.push([y,tOf(Math.floor(new Date(y,0,1)/864e5)+719163)]);
// coins
const coins=[];let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
for(let i=0;i<18;i++){{const e=document.createElement('div');e.className='coin';e.textContent=D.rain[i%D.rain.length];document.getElementById('stage').appendChild(e);
 coins.push({{e,x:40+rnd()*940,sp:900+rnd()*700,dl:rnd()*0.5,rot:(rnd()-.5)*80}})}}
// rewind rays
const svg=document.querySelector('#rw svg');let rays='';for(let i=0;i<36;i++){{const a=i*10*Math.PI/180;rays+=`<line x1="540" y1="960" x2="${{540+1400*Math.cos(a)}}" y2="${{960+1400*Math.sin(a)}}" stroke="#3cc2b0" stroke-opacity="${{i%2?0.10:0.22}}" stroke-width="${{i%2?6:14}}"/>`}}
svg.innerHTML='<g id="rg">'+rays+'</g>';const rg=document.getElementById('rg');
function shake(t){{let a=0;[[T.slam,0.3,22],[T.run1,0.35,18],[T.drop1,0.45,30]].forEach(([s,d,m])=>{{if(t>=s&&t<s+d)a=Math.max(a,m*(1-(t-s)/d))}});
 if(t>T.drop0&&t<T.drop1)a=Math.max(a,6*lin(t,T.drop0,T.drop1));
 return a?`translate(${{Math.sin(t*93)*a}}px,${{Math.cos(t*71)*a}}px)`:''}}
function draw(dTip,red){{cx.clearRect(0,0,{W},760);
 cx.strokeStyle='#21393c';cx.lineWidth=2;for(let g=0;g<5;g++){{const y=TOP+(BOT-TOP)*g/4;cx.beginPath();cx.moveTo(L,y);cx.lineTo(XR,y);cx.stroke()}}
 const pts=[];for(const p of R){{if(p[0]>dTip)break;pts.push([X(p[0]),Y(p[1])])}}
 if(dTip>dPk)for(const p of P){{if(p[0]>dTip)break;pts.push([X(p[0]),Y(p[1])])}}
 const S=dTip<=dPk?R:P;const iv=dTip<=dPk?interp(R,dTip)[0]:interp([R[R.length-1],...P],dTip)[0];pts.push([X(dTip),Y(iv)]);
 cx.beginPath();cx.moveTo(pts[0][0],pts[0][1]);pts.forEach(p=>cx.lineTo(p[0],p[1]));cx.lineTo(pts[pts.length-1][0],BOT);cx.lineTo(L,BOT);cx.closePath();
 const gr=cx.createLinearGradient(0,TOP,0,BOT);gr.addColorStop(0,'rgba(60,194,176,.30)');gr.addColorStop(1,'rgba(60,194,176,0)');cx.fillStyle=gr;cx.fill();
 cx.lineWidth=9;cx.lineJoin='round';cx.lineCap='round';cx.beginPath();let first=true;
 for(const p of pts){{if(p[0]>X(dPk)+0.5)break;first?cx.moveTo(p[0],p[1]):cx.lineTo(p[0],p[1]);first=false}}cx.strokeStyle='#3cc2b0';cx.stroke();
 if(dTip>dPk){{cx.beginPath();cx.moveTo(X(dPk),Y(vPk));pts.filter(p=>p[0]>X(dPk)).forEach(p=>cx.lineTo(p[0],p[1]));cx.strokeStyle='#e06a45';cx.stroke();
  cx.setLineDash([10,12]);cx.lineWidth=3;cx.strokeStyle='#9fb0ad';cx.beginPath();cx.moveTo(XS,TOP-20);cx.lineTo(XS,BOT);cx.stroke();cx.setLineDash([])}}
 const tp=pts[pts.length-1];cx.shadowColor=red?'#e06a45':'#3cc2b0';cx.shadowBlur=30;cx.fillStyle='#fff';cx.beginPath();cx.arc(tp[0],tp[1],16,0,7);cx.fill();cx.shadowBlur=0;
 cx.fillStyle='#9fb0ad';cx.font='500 34px Plex';cx.textAlign='left';cx.fillText(String(D.y0),L,BOT+52);
 return iv}}
window.setT=function(t){{
 // hook
 hk.forEach((e,i)=>pop(e,t,T.hook[i]));
 const hx=lin(t,T.rewind,T.rewind+0.5);document.getElementById('hook').style.cssText=`display:${{hx>=1?'none':'block'}};opacity:${{1-hx}};transform:scale(${{1+hx*0.8}}) rotate(${{-hx*25}}deg);filter:blur(${{hx*14}}px)`;
 // rewind years 2026→2019
 const rw=document.getElementById('rw');const rp=lin(t,T.rewind,T.slam);rw.style.opacity=t>=T.rewind&&t<T.slam+0.05?1:0;
 rw.querySelector('.yr').textContent=D.y1-Math.min(D.y1-D.y0,Math.floor(rp*(D.y1-D.y0+1)));rg.setAttribute('transform',`rotate(${{-rp*540}} 540 960)`);
 // main
 main.style.opacity=t>=T.slam?1:0;
 let v=1000,red=false,dTip=d0;
 if(t>=T.slam){{
  if(t<T.drop0){{dTip=d0+(dPk-d0)*Math.pow(lin(t,T.run0,T.run1),1/D.pw);[v]=interp(R,dTip)}}
  else{{const p=Math.pow(lin(t,T.drop0,T.drop1),1.5);dTip=dPk+(dEnd-dPk)*p;v=interp([R[R.length-1],...P],dTip)[0];red=true}}
  draw(dTip,red);
  money.textContent=fmt(v);mult.textContent='×'+(v<10000?(v/1000).toFixed(1):Math.round(v/1000));
  const pk=t>=T.run1&&t<T.scratch;money.style.color=red?'#e06a45':(pk?'#d8b25e':'#e9efed');money.style.textShadow=pk?'0 0 60px rgba(216,178,94,.8)':(red&&t>T.drop1?'0 0 50px rgba(224,106,69,.6)':'none');
  mult.style.color=red?'#e06a45':'#3cc2b0';
  // year chip
  let ylab=String(new Date((dTip-719163)*864e5).getFullYear());let yb=0;yearT.forEach(([y,yt])=>{{if(t>=yt&&t<yt+0.2&&t<T.run1)yb=1-(t-yt)/0.2}});
  if(t>=T.drop1)ylab=D.today;yr.textContent=ylab;yr.style.scale=t<T.slam+0.25?2.2-1.2*lin(t,T.slam,T.slam+0.25):1+0.18*yb;
  yr.style.color=red?'#e06a45':'#d8b25e';
  // milestone chip
  let cur=null;D.ms.forEach(m=>{{const mt=tOf(m.d);if(t>=mt&&t<T.run1)cur={{...m,mt}}}});
  if(t>=T.run1&&t<T.scratch)cur={{text:D.peak_text,tone:'pos',mt:T.run1}};
  if(cur){{ms.textContent=cur.text;ms.className='chip'+(cur.tone=='neg'?' neg':'');pop(ms,t,cur.mt,0.25);ms.style.borderColor=cur.tone=='neg'?'#e06a45':(t>=T.run1?'#d8b25e':'#3cc2b0')}}else ms.style.opacity=0;
  rs.forEach((e,i)=>{{pop(e,t,T.res[i]);if(t>=T.lesson[0]-0.3)e.style.opacity=Math.max(0,1-(t-T.lesson[0]+0.3)/0.3)}});
  const z=document.getElementById('zoom');z.textContent=D.zoom;z.style.opacity=lin(t,T.drop0,T.drop0+0.3)*(1-lin(t,T.lesson[0]-0.3,T.lesson[0]));z.style.left=(XS-z.offsetWidth+40)+'px';
 }}
 // scratch freeze
 const fr=t>=T.scratch&&t<T.drop0;main.style.filter=fr?'grayscale(1) brightness(.55)':'none';
 const pz=document.getElementById('pause');pop(pz,t,T.pause,0.22);if(t>=T.drop0)pz.style.opacity=Math.max(0,1-(t-T.drop0)/0.2);
 // flashes
 const fl=document.getElementById('flash');let fo=0;
 if(t>=T.run1&&t<T.run1+0.3){{fo=0.55*(1-(t-T.run1)/0.3);fl.style.background='#fff'}}
 if(t>=T.drop1&&t<T.drop1+0.35){{fo=0.45*(1-(t-T.drop1)/0.35);fl.style.background='#e06a45'}}
 if(t>=T.slam&&t<T.slam+0.2){{fo=0.35*(1-(t-T.slam)/0.2);fl.style.background='#d8b25e'}}
 fl.style.opacity=fo;
 // coins at peak
 coins.forEach(c=>{{const ct=t-T.run1-c.dl;if(ct<0||t>T.scratch){{c.e.style.opacity=0;return}}c.e.style.opacity=1;c.e.style.left=c.x+'px';c.e.style.top=(-120+ct*c.sp)+'px';c.e.style.rotate=(c.rot*ct*3)+'deg'}});
 // lesson + question
 const lp=lin(t,T.lesson[0]-0.25,T.lesson[0]+0.15);const le=document.getElementById('lesson');le.style.opacity=lp;le.style.translate=`0 ${{(1-lp)*120}}px`;
 ls.forEach((e,i)=>pop(e,t,T.lesson[i]));
 const cvs=document.getElementById('cv');cvs.style.opacity=1-0.85*lp;
 const q=document.getElementById('q');pop(q,t,T.question,0.3);
 // end
 document.getElementById('end').style.opacity=lin(t,T.end,T.end+0.35);
 document.getElementById('stage').style.transform=shake(t);
}};
</script></body></html>"""


def cues(spec: dict) -> list[dict]:
    d0 = days(spec["rise"][0][0])
    dpk = days(spec["rise"][-1][0])
    pw = spec.get("time_pow", 1)
    tof = lambda d: T["run0"] + (T["run1"] - T["run0"]) * ((d - d0) / (dpk - d0)) ** pw  # noqa: E731
    c = [
        {"f": "musicA.mp3", "at": 0.0, "until": T["scratch"] + 0.03, "db": -6, "fade_in": 0.05, "fade_out": 0.05},
        {"f": "musicB.mp3", "at": T["musicB"], "until": T["total"], "db": -5, "fade_in": 0.8, "fade_out": 1.6},
        {"f": "boom.mp3", "at": 0.0, "db": -12},
        {"f": "rewind.mp3", "at": T["rewind"] - 0.05, "db": -2},
        {"f": "boom.mp3", "at": T["slam"], "db": -2},
        {"f": "tick.mp3", "at": T["run0"], "until": T["run1"], "loop": True, "db": -22, "db_end": -12, "fade_out": 0.05},
        {"f": "riser.mp3", "at": T["run1"] - 2.75, "db": -6, "fade_out": 0.05},
        {"f": "kaching.mp3", "at": T["run1"], "db": -1},
        {"f": "boom.mp3", "at": T["run1"], "db": -6},
        {"f": "cheer.mp3", "at": T["run1"] + 0.05, "db": -8},
        {"f": "coins.mp3", "at": T["run1"] + 0.15, "db": -8},
        {"f": "scratch.mp3", "at": T["scratch"], "dur": 1.0, "db": -2, "fade_out": 0.25},
        {"f": "pop.mp3", "at": T["pause"], "db": -6},
        {"f": "whistle.mp3", "at": T["drop0"], "dur": T["drop1"] - T["drop0"] + 0.1, "db": -4, "fade_out": 0.3},
        {"f": "darkboom.mp3", "at": T["drop1"], "db": -1},
        {"f": "swipe.mp3", "at": T["lesson"][0] - 0.25, "db": -4},
        {"f": "bell.mp3", "at": T["lesson"][2] + 0.3, "db": -3},
        {"f": "whoosh.mp3", "at": T["end"] - 0.15, "db": -4},
        {"f": "boom.mp3", "at": T["end"] + 0.15, "db": -10},
    ]
    for t in T["hook"] + T["res"] + T["lesson"] + [T["question"]]:
        c.append({"f": "pop.mp3", "at": t, "db": -4})
    y0, yp = int(spec["rise"][0][0][:4]), int(spec["rise"][-1][0][:4])
    step = 1 if yp - y0 <= 10 else 5
    for y in range(y0 + step, yp + 1, step):
        c.append({"f": "swipe.mp3", "at": tof(datetime.date(y, 1, 1).toordinal()), "db": -13})
    for m in spec["milestones"]:
        t = tof(days(m["date"]))
        c.append({"f": "pop.mp3", "at": t, "db": -5})
        if m.get("tone") == "neg":
            c.append({"f": "darkboom.mp3", "at": t, "dur": 1.0, "db": -12, "fade_out": 0.4})
        else:
            c.append({"f": "coins.mp3", "at": t + 0.05, "db": -11})
    return c


def main(argv: list[str]) -> int:
    spec = json.load(open(argv[1], encoding="utf-8"))
    sounds, out = argv[2], argv[3]
    work = tempfile.mkdtemp(prefix="moneyreel-")
    try:
        hp = os.path.join(work, "reel.html")
        open(hp, "w", encoding="utf-8").write(html(spec))
        js = os.path.join(work, "render.js")
        open(js, "w").write(RENDER_JS)
        frames = os.path.join(work, "frames")
        os.makedirs(frames)
        n = int(T["total"] * FPS)
        wav = os.path.join(work, "mix.wav")
        mix(cues(spec), T["total"], wav, sounds)
        subprocess.run(["node", js, hp, frames, str(n), str(FPS)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"),
                        "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
        cover = os.path.splitext(out)[0] + "_cover.jpg"
        shutil.copy(os.path.join(frames, "f%05d.jpg" % int((T["run1"] + 0.6) * FPS)), cover)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"out": out, "seconds": T["total"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
