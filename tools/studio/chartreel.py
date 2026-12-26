"""ريل «الشارت يحكي»: خط السعر يترسم قدامك ويا محطات مكتوبة، 15–20 ثانية، بدون فيديو أو صوت مولّد.

    python3 tools/studio/chartreel.py SPEC.json OUT.mp4

SPEC.json:
{
  "hook": "سطر الهوك", "name": "اسم السهم",
  "dates": ["2025-02-10", ...], "values": [4.58, ...],
  "marks": [{"i": 7, "text": "أبريل 2025: 3.8$", "color": "neg"}],
  "lesson": ["سطر", "سطر"],
  "end": {"title": "ميزان الاستثمار ⚖️", "line": "معلومة مو توصية", "cta": "تابعنا"},
  "draw_seconds": 9
}
البيانات لازم تكون حقيقية (من تريدنق فيو). الصوت صامت: بدر يحط صوت ترند من إنستغرام.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
FPS = 30
W, H = 1080, 1920

RENDER_JS = r"""
const {chromium}=require('playwright');
(async()=>{const [htmlPath,outDir,frames,fps]=process.argv.slice(2);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await pg.goto('file://'+htmlPath);await pg.waitForTimeout(500);
for(let i=0;i<+frames;i++){await pg.evaluate(t=>window.setT(t),i/+fps);
 await pg.screenshot({path:outDir+'/f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def html(spec: dict, T: dict) -> str:
    data = json.dumps({"v": spec["values"], "d": spec["dates"], "marks": spec.get("marks", []), "T": T}, ensure_ascii=False)
    end = spec.get("end", {})
    lesson = "".join(f"<p>{esc(x)}</p>" for x in spec.get("lesson", []))
    return f"""<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Medium.ttf');font-weight:500}}
@font-face{{font-family:Plex;src:url('file://{FONTS}/PlexArabic-Bold.ttf');font-weight:700}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#0f1a1c;font-family:Plex,'Noto Color Emoji',sans-serif;color:#e9efed}}
#hook{{position:absolute;top:110px;left:60px;right:60px;text-align:center;font-weight:700;font-size:78px;line-height:1.3;text-wrap:balance}}
#name{{position:absolute;top:420px;left:0;right:0;text-align:center;font-size:44px;color:#d8b25e;font-weight:700}}
canvas{{position:absolute;left:0;top:500px}}
#price{{position:absolute;font-weight:700;font-size:54px;padding:6px 22px;border-radius:20px;background:#3cc2b0;color:#0f1a1c;transform:translate(-50%,-140%);white-space:nowrap;direction:ltr}}
.mk{{position:absolute;font-weight:700;font-size:42px;padding:12px 24px;border-radius:22px;white-space:nowrap;opacity:0;background:#182a2c;border:3px solid currentColor}}
#lesson{{position:absolute;left:60px;right:60px;top:1400px;background:#d8b25e;color:#0f1a1c;border-radius:36px;padding:34px 40px;text-align:center;opacity:0}}
#lesson p{{font-weight:700;font-size:52px;line-height:1.4}} #lesson p+p{{font-size:42px;font-weight:500;margin-top:10px}}
#end{{position:absolute;inset:0;background:#0f1a1c;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;opacity:0;text-align:center;padding:0 80px}}
#end .t{{font-weight:700;font-size:92px;color:#d8b25e}} #end .l{{font-size:46px;color:#9fb0ad}} #end .c{{font-weight:700;font-size:56px;background:#3cc2b0;color:#0f1a1c;border-radius:30px;padding:22px 44px}}
</style></head><body>
<div id="hook">{esc(spec['hook'])}</div><div id="name">{esc(spec.get('name',''))}</div>
<canvas id="cv" width="{W}" height="900"></canvas><div id="price"></div>
<div id="lesson">{lesson}</div>
<div id="end"><div class="t">{esc(end.get('title','ميزان الاستثمار ⚖️'))}</div><div class="l">{esc(end.get('line','معلومة مو توصية'))}</div><div class="c">{esc(end.get('cta','تابعنا'))}</div></div>
<script>
const D={data};const v=D.v,n=v.length,T=D.T;
const cv=document.getElementById('cv'),cx=cv.getContext('2d');const L=80,R=1000,TOP=120,BOT=820,TOPY=500;
const mx=Math.max(...v),mn=Math.min(...v);
const X=i=>L+(R-L)*i/(n-1),Y=x=>BOT-(BOT-TOP)*(x-mn)/(mx-mn);
const COL={{pos:'#3cc2b0',neg:'#e06a45',mid:'#d8b25e'}};
const mks=D.marks.map(m=>{{const e=document.createElement('div');e.className='mk';e.textContent=m.text;e.style.color=COL[m.color]||COL.mid;document.body.appendChild(e);return e}});
const price=document.getElementById('price');
const ease=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
window.setT=function(t){{
 const p=Math.max(0,Math.min(1,(t-T.draw_start)/T.draw_len));const k=ease(p)*(n-1);const last=Math.floor(k),fr=k-last;
 cx.clearRect(0,0,{W},900);
 cx.strokeStyle='#21393c';cx.lineWidth=2;for(let g=0;g<5;g++){{const y=TOP+(BOT-TOP)*g/4;cx.beginPath();cx.moveTo(L,y);cx.lineTo(R,y);cx.stroke()}}
 if(p>0){{cx.beginPath();cx.moveTo(X(0),Y(v[0]));for(let i=1;i<=last;i++)cx.lineTo(X(i),Y(v[i]));
  let tx=X(last),ty=Y(v[last]);if(last<n-1){{tx=X(last+fr);ty=Y(v[last]+(v[last+1]-v[last])*fr)}};cx.lineTo(tx,ty);
  const up=(last<n-1?v[last]+(v[last+1]-v[last])*fr:v[n-1]);
  cx.lineTo(tx,BOT);cx.lineTo(X(0),BOT);cx.closePath();const gr=cx.createLinearGradient(0,TOP,0,BOT);gr.addColorStop(0,'rgba(60,194,176,.28)');gr.addColorStop(1,'rgba(60,194,176,0)');cx.fillStyle=gr;cx.fill();
  const pk=v.indexOf(mx);cx.lineWidth=9;cx.lineJoin='round';
  cx.beginPath();cx.moveTo(X(0),Y(v[0]));for(let i=1;i<=Math.min(last,pk);i++)cx.lineTo(X(i),Y(v[i]));if(last<pk)cx.lineTo(tx,ty);cx.strokeStyle='#3cc2b0';cx.stroke();
  if(last>=pk){{cx.beginPath();cx.moveTo(X(pk),Y(v[pk]));for(let i=pk+1;i<=last;i++)cx.lineTo(X(i),Y(v[i]));cx.lineTo(tx,ty);cx.strokeStyle='#e06a45';cx.stroke()}}
  cx.fillStyle='#e9efed';cx.beginPath();cx.arc(tx,ty,14,0,7);cx.fill();
  price.style.left=tx+'px';price.style.top=(TOPY+ty)+'px';price.textContent='$'+(up<10?up.toFixed(1):Math.round(up));price.style.opacity=t<T.lesson_at?1:Math.max(0,1-(t-T.lesson_at)/0.3)}}
 else price.style.opacity=0;
 cx.fillStyle='#9fb0ad';cx.font='500 34px Plex';cx.textAlign='left';cx.fillText(D.d[0].slice(0,4),L,BOT+60);cx.textAlign='right';if(p>0.98)cx.fillText(D.d[n-1].slice(0,4),R,BOT+60);
 D.marks.forEach((m,j)=>{{const e=mks[j];const shown=k>=m.i;const a=shown?Math.min(1,(t-(T.draw_start+T.draw_len*m.i/(n-1)))/0.3):0;
  e.style.opacity=Math.max(0,a);
  const px=X(m.i),py=TOPY+Y(v[m.i]);e.style.left=Math.max(30,Math.min({W}-30-e.offsetWidth,px-e.offsetWidth/2))+'px';
  e.style.top=(m.below?py+40:py-150)+'px'}});
 const ls=document.getElementById('lesson');ls.style.opacity=Math.max(0,Math.min(1,(t-T.lesson_at)/0.4));ls.style.transform='translateY('+(30*(1-Math.min(1,Math.max(0,(t-T.lesson_at)/0.4))))+'px)';
 document.getElementById('end').style.opacity=Math.max(0,Math.min(1,(t-T.end_at)/0.4));
}};
</script></body></html>"""


def main(argv: list[str]) -> int:
    spec = json.load(open(argv[1], encoding="utf-8"))
    out = argv[2]
    draw = float(spec.get("draw_seconds", 9))
    T = {"draw_start": 1.6, "draw_len": draw}
    T["lesson_at"] = T["draw_start"] + draw + 1.2
    T["end_at"] = T["lesson_at"] + 3.6
    total = T["end_at"] + 2.6
    work = tempfile.mkdtemp(prefix="chartreel-")
    try:
        hp = os.path.join(work, "reel.html")
        open(hp, "w", encoding="utf-8").write(html(spec, T))
        js = os.path.join(work, "render.js")
        open(js, "w").write(RENDER_JS)
        frames = os.path.join(work, "frames")
        os.makedirs(frames)
        n = int(total * FPS)
        subprocess.run(["node", js, hp, frames, str(n), str(FPS)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"),
                        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-crf", "20", "-preset", "medium", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], check=True)
        cover = os.path.splitext(out)[0] + "_cover.jpg"
        shutil.copy(os.path.join(frames, "f%05d.jpg" % int((T["lesson_at"] - 0.3) * FPS)), cover)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps({"out": out, "seconds": round(total, 1)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
